import json
from copy import deepcopy
import pytest
from e5_reference.assessment import event,eligible,configs,run_assessment,qualify,VARIABLES
from e5_reference.run import execute
from reference import STATES,predicate,expected_configurations,source_status,row_reference
from verify_exports import audit,check_row

IDS=[c['configuration_id'] for c in expected_configurations(__import__('verify_exports').load())]
@pytest.mark.parametrize('identifier',IDS)
def test_independent_every_configuration(identifier,data,rows):
 c=next(c for c in expected_configurations(data) if c['configuration_id']==identifier);check_row(rows[identifier],c,data)

@pytest.mark.parametrize('model',['flat','label','joint'])
@pytest.mark.parametrize('coverage',[['A','B'],['A']])
def test_all_modal_event_completions(model,coverage):
 for state in STATES:
  # A-only flat is not shipped; verify its generic semantics independently too.
  target=list(state)
  if coverage==['A']:target[1]=False
  assert event(state,model,coverage)==predicate(target,model,coverage)

@pytest.mark.parametrize('case',['H1','H2'])
def test_primary_case_keeps_both_threat_and_complement(case,rows):
 selected=[r for r in rows.values() if r['case_id']==case and r['execution_status']=='executed']
 assert selected
 for r in selected:
  assert r['logical']['threat_survives'] and r['logical']['non_threat_survives']
  assert r['numerical']['raw_peak'] is None and r['numerical']['possibility'] is None

def test_no_hindsight_paper_or_archive(data,rows):
 near=rows['H1_near__integrated'];assert 'S11' not in near['eligible_source_ids'];assert 'P06' not in near['retained_proposition_ids']
 post=rows['H1_postdock__integrated'];assert 'P06' in post['retained_proposition_ids'];assert 'P08' not in post['retained_proposition_ids']
 april=rows['H1_april__integrated'];assert 'P08' in april['retained_proposition_ids']
 assert all('S07' not in r['eligible_source_ids'] for r in rows.values())

def test_source_purpose_and_plan_semantics(data):
 p={p['proposition_id']:p for p in data['propositions']}
 assert p['P03']['activity_status']==p['P05']['activity_status']=='planned'
 assert p['P10']['mechanism_scope']=='information_acquisition_allegation'
 assert all(not p['historical_IOC_constraint_authorized'] for p in p.values())

def test_reporting_dependency_retained(data,rows):
 s={s['source_id']:s for s in data['sources']}
 assert s['S08']['reporting_root_id']==s['S09']['reporting_root_id']==s['S07']['reporting_root_id']
 assert rows['H2_post__integrated']['retained_root_ids'].count('root:ParlySpeech20180907')==1
 assert 'P10' not in rows['H2_post__remove_root']['retained_proposition_ids']
 assert 'P11' not in rows['H2_post__remove_root']['retained_proposition_ids']

def test_empty_historical_packet_not_vacuous_empirical_field(rows):
 for i in ('H2_2017__integrated','H2_pre__integrated'):
  r=rows[i];assert r['execution_status']=='not_executed_missing_snapshot';assert r['logical']['survivor_ids'] is None
  assert r['numerical']['raw_field'] is None;assert r['metrics']['PC'] is None

def test_full_completeness_is_not_truth(rows):
 r=rows['H1_near__integrated'];assert r['metrics']['PC']==1
 assert r['metrics']['UIR'] is None and r['metrics']['precision'] is None and r['metrics']['recall'] is None
 assert r['scientific_review_status']=='pending'

def test_nonexclusive_actual_purposes():
 values=dict(O_A=True,C_A=True,I_contact=True,K_A=True,actor_link=True,servicing_purpose=True,collection_purpose=True,uncharacterized_purpose=True)
 s=[values.get(k,False) for k in VARIABLES];assert event(s,'joint')
 s[VARIABLES.index('I_contact')]=False;assert not event(s,'joint')

def test_cross_pathway_false_under_same_configuration():
 s=[k in ('O_A','C_B','I_contact','K_A','K_B','actor_link') for k in VARIABLES]
 assert event(s,'flat') and not event(s,'joint') and not event(s,'label')

def test_declared_conditions_are_not_historical_evidence(rows):
 a=rows['H1_near__integrated'];b=rows['H1_near__actor_link_conditional']
 assert a['authorized_constraint_ids']==b['authorized_constraint_ids']==[]
 assert a['logical']['survivor_count']==2048 and b['logical']['survivor_count']==1024
 assert b['comparison_class']=='C'

def test_temporal_eligibility_boundary(data):
 s=next(s for s in data['sources'] if s['source_id']=='S01');cut={'case_id':'H1','cutoff':s['historical_available_by']}
 assert eligible(s,cut)=='eligible'
 cut['cutoff']='2019-06-21T23:59:00Z';assert eligible(s,cut)=='excluded_post_cutoff'

def test_versioned_correction_full_replay_is_analysis_only(data):
 # Synthetic correction to an availability claim, not an invented historic act.
 data2=deepcopy(data);s=next(s for s in data2['sources'] if s['source_id']=='S03');s['historical_available_by']='2021-01-01T00:00:00Z'
 c=next(c for c in configs(data) if c['configuration_id']=='H1_near__integrated');q=[qualify(p,data) for p in data['propositions']]
 before=run_assessment(c,data,q);after=run_assessment(c,data2,q)
 assert 'P04' in before['retained_proposition_ids'] and 'P04' not in after['retained_proposition_ids']
 assert before['numerical']==after['numerical'];assert data['sources']!=data2['sources']

def test_no_overwrite_preserved_records(bundle):
 with pytest.raises(ValueError):execute(bundle)

def test_independent_full_report_audit(bundle):assert audit(bundle)['status']=='passed_computational_and_reporting_contracts'
