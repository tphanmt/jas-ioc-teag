from copy import deepcopy
from dataclasses import FrozenInstanceError
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import pytest
from e3_reference.fixtures import cases,FRAME
from e3_reference.replay import replay,AssessmentRecord,classify_comparison
from e3_reference.authorization import qualify
from e3_reference.graph import build_graph,ProvenanceGraph,Node,Edge
from e3_reference.run import execute
from oracle import case_reference,values
from reference_checks import TRIPLES,protocol_checks
from verify_exports import verify

CASES=cases();BY_ID={c['id']:c for c in CASES}
ALL_STEPS=[(c['id'],i) for c in CASES for i in range(len(c['steps']))]
TOL=1e-12

@pytest.mark.parametrize('identifier,index',ALL_STEPS)
def test_each_declared_assessment_matches_independent_provenance_and_math(identifier,index):
    c=BY_ID[identifier];actual=replay(c)[index].record();expected=case_reference(json.dumps(c,sort_keys=True))[index]
    assert actual['active_constraint_ids']==expected['active_constraint_ids']
    assert actual['constraint_decisions']==expected['constraint_decisions']
    assert actual['provenance_graph']==expected['provenance_graph']
    assert actual['lineage']==expected['lineage']
    assert actual['eligibility']==expected['eligibility']
    assert actual['revision']==expected['revision']
    a,b=actual['mathematics'],expected['mathematics']
    if b['raw'] is None:assert a['raw'] is a['event'] is a['raw_peak'] is None
    else:
        assert a['raw']==pytest.approx(list(map(float,b['raw'])),abs=TOL,rel=0)
        assert a['normalized']==pytest.approx(list(map(float,b['normalized'])),abs=TOL,rel=0)
        assert a['raw_peak']==pytest.approx(float(b['raw_peak']),abs=TOL,rel=0)
        for key in ('possibility','necessity','width'):assert a['event'][key]==pytest.approx(float(b['event'][key]),abs=TOL,rel=0)
        assert a['certificates']['threat']['state_ids']==b['certificates']['threat']['state_ids']
        assert a['certificates']['non_threat']['state_ids']==b['certificates']['non_threat']['state_ids']

@pytest.mark.parametrize('state',range(32))
def test_all_reference_configuration_fields_independently(state):
    for c in CASES:
        actual=[x.record() for x in replay(c)];expected=case_reference(json.dumps(c,sort_keys=True))
        for a,e in zip(actual,expected):
            if e['mathematics']['raw'] is not None:
                assert a['mathematics']['raw'][state]==pytest.approx(float(e['mathematics']['raw'][state]),abs=TOL,rel=0)


def test_protocol_anchors_independently_cover_all_required_fixtures():
    reference=[r for c in CASES for r in case_reference(json.dumps(c,sort_keys=True))]
    assert protocol_checks(CASES,reference)==[]
    assert len(CASES)==25 and len(ALL_STEPS)==45


def row(name,index=-1):return replay(BY_ID[name])[index].record()

@pytest.mark.parametrize('name,documents,roots,atoms',[('P1',1,1,1),('P2',3,1,3),('P3',1,2,2),('D3',2,2,2)])
def test_source_root_and_observation_identity(name,documents,roots,atoms):
    c=BY_ID[name]
    assert (len(c['sources']),len(c['roots']),len(c['evidence']))==(documents,roots,atoms)
    if name=='P3':
        r=row(name)
        assert r['lineage']['constraint:observation_one']['roots']==['root:observation_one']
        assert r['lineage']['constraint:observation_two']['roots']==['root:observation_two']


def test_duplicate_ingestions_recorded_but_not_new_information_updates():
    a,b=row('D1',0),row('D1',1)
    assert a['mathematics']==b['mathematics']
    assert len(b['eligibility']['ingestion_ledger'])==3
    assert [r['new_atomic_record'] for r in b['eligibility']['ingestion_ledger']]==[True,False,False]
    assert b['revision']['new_numerical_constraints']==[]
    assert len(b['mathematics']['information_diagnostics'])==1
    assert row('D2')['numerical_constraint_ids']==['constraint:O']


def test_distinct_observations_kept_without_artificial_numerical_strengthening():
    a,b=row('D3',0),row('D3',1)
    assert a['mathematics']['raw']==b['mathematics']['raw']
    assert len(b['numerical_constraint_ids'])==2
    assert b['lineage']['constraint:O1']['roots']==['root:O1']
    assert b['lineage']['constraint:O2']['roots']==['root:O2']
    assert b['dependencies'][0]['status']=='distinct_generation_stipulated'
    assert len(b['mathematics']['information_diagnostics'])==2
    assert b['mathematics']['information_diagnostics'][1]['aggregate_surprisal']>0

@pytest.mark.parametrize('name',['P4','D4'])
def test_shared_source_multiple_legitimate_routes_preserve_limited_capability(name):
    r=row(name)
    assert r['active_constraint_ids']==['constraint:O','constraint:limited_C']
    assert r['numerical_constraint_ids']==['constraint:O']
    assert r['lineage']['constraint:O']['roots']==r['lineage']['constraint:limited_C']['roots']==['root:maneuver']
    assert r['mathematics']['event']['necessity']==0


def test_assertion_is_distinct_from_exclusive_actual_intent():
    r=row('ASSERT');d={x['constraint_id']:x for x in r['constraint_decisions']}
    assert d['constraint:declared_cooperation']['active'] and not d['constraint:declared_cooperation']['numerical']
    assert d['constraint:actual_nonharmful_intent']['status']=='withheld'
    assert r['mathematics']['event']['width']==1


def test_shared_product_and_model_dependencies_are_preserved_and_propagated():
    c=deepcopy(BY_ID['P5']);base=row('P5')
    for cid in ('constraint:O_one','constraint:O_two'):
        assert 'product:state_solution' in base['lineage'][cid]['ancestors']
        assert 'model:v1' in base['lineage'][cid]['ancestors']
    c['steps'][0]['withdraw_roots']=['root:O_two']
    changed=replay(c)[0].record()
    assert changed['numerical_constraint_ids']==[]
    assert any('required_product_inactive' in r['reasons'] for d in changed['constraint_decisions'] for r in d['routes'])
    c=deepcopy(BY_ID['P5']);c['steps'][0]['revoke_models']=['model:v1']
    assert replay(c)[0].record()['numerical_constraint_ids']==[]

@pytest.mark.parametrize('name',['P6','D7'])
def test_unresolved_dependencies_are_not_assumed_independent(name):
    r=row(name)
    assert r['dependencies'][0]['status']=='unresolved'
    assert r['mathematics']['status']=='withheld_dependency'
    assert r['mathematics']['raw'] is r['mathematics']['event'] is r['mathematics']['raw_peak'] is None
    assert r['mathematics']['withholding_reasons']


def test_unsupported_capability_changes_necessity_only_in_explicit_negative_control():
    good,bad=row('D5',1),row('D5',2)
    assert good['mathematics']['event']['necessity']==0
    assert bad['mathematics']['event']['necessity']==pytest.approx(.8)
    assert next(d for d in good['constraint_decisions'] if d['constraint_id']=='constraint:unsupported_C')['status']=='withheld'
    assert bad['record_kind']=='defective_negative_control'
    c=deepcopy(BY_ID['D5']);c['steps'][2]['record_kind']='controlled_assessment'
    with pytest.raises(ValueError):replay(c)


def test_joint_constraint_lost_by_marginal_reconstruction():
    r=row('D8');d=r['joint_factor_diagnostic']
    assert d['marginals']=={'O_A':[1,1],'C_A':[1,1]}
    assert set(d['reconstructed_min_envelope'])=={1}
    assert len(d['lost_restriction_state_ids'])==8
    assert all(r['mathematics']['raw'][i]==.2 for i in d['lost_restriction_state_ids'])

@pytest.mark.parametrize('name',['R1','R2','R2_ALT','R4','R5','R8'])
def test_revisions_full_replay_restores_admissibility_without_erasing_history(name):
    records=replay(BY_ID[name]);original=records[0].payload_json
    a,b=records[0].record(),records[-1].record()
    assert records[0].payload_json==original
    assert b['revision']['increased_raw_state_ids']
    assert b['revision']['recomputation']=='full_replay_from_vacuous_initial_field'
    assert any(new>old for old,new in zip(a['mathematics']['raw'],b['mathematics']['raw']))
    # Fresh final-step-only evaluation reproduces the same field (no inverse update).
    fresh=deepcopy(BY_ID[name]);fresh['steps']=[fresh['steps'][-1]]
    assert replay(fresh)[0].record()['mathematics']==b['mathematics']


def test_shared_root_withdrawal_reconsiders_both_branches_and_alternative_support():
    r=row('R2')
    assert r['numerical_constraint_ids']==['constraint:I']
    assert set(r['revision']['removed_numerical_constraints'])=={'constraint:O','constraint:C'}
    assert 'constraint:O' in r['revision']['potentially_affected_descendants'] and 'constraint:C' in r['revision']['potentially_affected_descendants']
    alt=row('R2_ALT')
    assert alt['numerical_constraint_ids']==['constraint:I','constraint:O']
    assert alt['lineage']['constraint:O']['active_roots']==['root:O_alternative']


def test_source_correction_is_not_automatic_latest_wins_or_concurrent_conflict():
    original,corrected,invalid=[r.record() for r in replay(BY_ID['R3'])]
    assert corrected['mathematics']['event']['possibility']==.2
    assert corrected['mathematics']['raw_peak']==1
    assert invalid['mathematics']['raw_peak']==.2
    assert 'source:I:v1' not in corrected['eligibility']['active_source_ids']
    c=deepcopy(BY_ID['R3']);c['sources'][-1]['supersedes']=[]
    result=replay(c)[1].record()
    assert result['mathematics']['raw_peak']==.2  # Without explicit relation, keep both.


def test_hard_restriction_withdrawal_restores_every_excluded_configuration():
    a,b=[r.record() for r in replay(BY_ID['R4'])]
    excluded=a['mathematics']['exclusion_ledger'][0]['excluded_ids']
    assert len(excluded)==16 and b['mathematics']['exclusion_ledger']==[]
    assert all(b['mathematics']['raw'][i]==1 for i in excluded)
    assert b['revision']['reason'] and a['mathematics']['exclusion_ledger'][0]['authorization']


def test_historical_cutoffs_and_absolute_scope():
    rows={r.assessment_id:r.record() for r in replay(BY_ID['R6'])}
    assert rows['R6:public15']['mathematics']['event']['necessity']==.8
    assert rows['R6:acquired15']['mathematics']['event']['necessity']==0
    assert rows['R6:acquired17']['mathematics']['event']['necessity']==.8
    assert rows['R6:processed16']['mathematics']['event']['necessity']==0
    assert all(r['frame']['absolute_interval_hours']==[0,24] for r in rows.values())
    c=deepcopy(BY_ID['R6']);c['sources'][-1]['published']=10
    assert replay(c)[0].record()['mathematics']['event']['necessity']==0  # atomic availability still 14
    retro=[r.record() for r in replay(BY_ID['R6_RETRO'])]
    assert retro[0]['mathematics']['event']['necessity']==.8 and retro[1]['mathematics']['event']['necessity']==0


def test_reanalysis_keeps_same_evidence_snapshot_and_old_version():
    a,b=[r.record() for r in replay(BY_ID['R7'])]
    assert a['eligibility']['eligible_evidence_ids']==b['eligibility']['eligible_evidence_ids']
    assert (a['analytical_version'],b['analytical_version'])==('v1','v2')
    assert a['mathematics']['event']['necessity']==.8 and b['mathematics']['event']['necessity']==0
    assert b['record_kind']=='retrospective_model_reanalysis' and b['generated_at']>a['generated_at']
    changed=deepcopy(FRAME);changed['absolute_interval_hours']=[0,48]
    assert classify_comparison(FRAME,changed,'model:v1','model:v2')=='changed_question'
    c=deepcopy(BY_ID['R7']);c['frame']=changed
    with pytest.raises(ValueError):replay(c)


def test_conflict_resolution_changes_consistency_without_changing_event_pair():
    a,b=[r.record() for r in replay(BY_ID['R8'])]
    assert a['mathematics']['event']==b['mathematics']['event']
    assert a['mathematics']['raw_peak']==.2 and b['mathematics']['raw_peak']==1
    assert a['mathematics']['conflict_ledger']['retained_constraint_ids']!=b['mathematics']['conflict_ledger']['retained_constraint_ids']
    assert not a['mathematics']['conflict_ledger']['automatic_source_deletion']


def test_graph_queries_acyclicity_and_immutable_records():
    c=BY_ID['P5'];s=c['steps'][0];q=qualify(c,s);g=build_graph(c,s,q['constraints'])
    assert g.descendants('product:state_solution')==sorted(g.descendants('product:state_solution'))
    assert {'constraint:O_one','constraint:O_two'}<=set(g.descendants('product:state_solution'))
    with pytest.raises(ValueError):ProvenanceGraph('bad',(Node('a','test','{}'),),(Edge('a','a','derivation'),))
    with pytest.raises(ValueError):ProvenanceGraph('bad',(Node('a','test','{}'),),(Edge('missing','a','derivation'),))
    r=replay(c)[0]
    with pytest.raises(FrozenInstanceError):r.payload_json='changed'
    copy=r.record();copy['mathematics']['raw'][0]=999
    assert r.record()['mathematics']['raw'][0]!=999

@pytest.mark.parametrize('status',['proposed','withheld','superseded','revoked'])
def test_non_authorized_status_never_enters_numerical_engine(status):
    c=deepcopy(BY_ID['P1']);c['constraints'][0]['qualification']=status
    r=replay(c)[0].record();assert r['numerical_constraint_ids']==[]
    assert r['constraint_decisions'][0]['status']==status


def test_deterministic_outputs_and_independent_semantic_audit(tmp_path):
    a,b=tmp_path/'a',tmp_path/'b'
    assert execute(a)==execute(b)
    for p in a.iterdir():assert p.read_bytes()==(b/p.name).read_bytes()
    assert verify(a,quiet=True)


def test_rule_and_model_revision_traversal_and_history_digest():
    before,after=[r.record() for r in replay(BY_ID['R7'])]
    affected=after['revision']['potentially_affected_descendants']
    assert 'constraint:unsupported_C' in affected and 'constraint:O_A' in affected
    assert before['record_sha256']!=after['record_sha256']
    assert before['frame']==after['frame']
    assert 'rule:bad:v1' in before['lineage']['constraint:unsupported_C']['ancestors']
    assert 'rule:corrected:v2' in after['lineage']['constraint:unsupported_C']['ancestors']


def test_empty_and_total_contradiction_do_not_become_no_threat():
    from e3_reference.fixtures import new_case,observation,constraint,step
    c=new_case('support_test','Explicit synthetic total contradiction')
    e=observation(c,'one');constraint(c,'one',[e],'I',True,0,'hard')
    e=observation(c,'two');constraint(c,'two',[e],'I',False,0,'hard')
    step(c,'contradiction')
    r=replay(c)[0].record()['mathematics']
    assert r['raw_peak']==0 and r['event'] is r['normalized'] is r['choquet_indicator'] is None
    assert r['status']=='total_contradiction' and r['withholding_reasons']


def test_later_analytical_rule_is_not_embedded_in_original_v1_graph():
    original,later=[r.record() for r in replay(BY_ID['R7'])]
    old_ids={n['id'] for n in original['provenance_graph']['nodes']}
    new_ids={n['id'] for n in later['provenance_graph']['nodes']}
    assert 'rule:corrected:v2' not in old_ids and 'model:v2' not in old_ids
    assert 'rule:corrected:v2' in new_ids and 'model:v2' in new_ids
