from dataclasses import replace
from fractions import Fraction as F
from itertools import permutations
from math import log, exp, isclose
import json
from pathlib import Path
import pytest
from e2_reference.model import DOMAIN, THREAT, FLAT, INDICATOR, PATH_COUNT, Context
from e2_reference.kernels import Kernel, assignment, uniform
from e2_reference.fixtures import cases, compatible, mismatch, event_kernel, Q_VALUES
from e2_reference.engine import run_sequence, assessment, information, scale_raw
from e2_reference.run import execute
from e2_reference.negative_controls import wrong_reinflated_update
from e1_reference.inference import contract, normalize, bounds, choquet_pair
from e2_oracle import stage_reference, field_from_records

TOL=1e-12
ALL_CASES=cases()
BY_NAME={name:(kernels,context) for name,kernels,context in ALL_CASES}
STAGES=[(name,stage) for name,kernels,_ in ALL_CASES for stage in range(len(kernels)+1)]


def close(actual,expected):
    assert actual==pytest.approx(expected,abs=TOL,rel=0)


def final(name):
    return run_sequence(*BY_NAME[name])[-1]

@pytest.mark.parametrize('name,stage',STAGES)
def test_every_stage_against_independent_rational_oracle(name,stage):
    kernels,context=BY_NAME[name]
    row=run_sequence(kernels,context)[stage]
    reference=stage_reference({'context':context.__dict__,'evidence':[k.record() for k in kernels]},stage)
    if reference['raw'] is None:
        assert row['raw'] is None and row['event'] is None
        return
    close(row['raw_peak'],float(reference['peak']))
    close(row['raw'],list(map(float,reference['raw'])))
    if reference['field'] is None:
        assert row['normalized'] is None and row['event'] is None and row['choquet'] is None
        return
    close(row['normalized'],list(map(float,reference['field'])))
    if reference['event'] is None:
        assert row['event'] is None
        return
    p,n,w=(row['event'][key] for key in ('possibility','necessity','width'))
    assert 0<=n<=p<=1 and 0<=w<=1
    assert n==0 or p==1
    for key,value in reference['event'].items():close(row['event'][key],float(value))
    for name,pair in reference['choquet'].items():
        close(row['choquet'][name]['lower'],float(pair[0]));close(row['choquet'][name]['upper'],float(pair[1]))
    close(row['choquet']['indicator']['lower'],n);close(row['choquet']['indicator']['upper'],p)
    assert row['choquet']['pathway_count']['lower']<=row['choquet']['pathway_count']['upper']

@pytest.mark.parametrize('name,stage,expected',[
 ('sequence_A',0,(1,0,1)),('sequence_A',1,(1,0,1)),('sequence_A',2,(1,0,1)),('sequence_A',3,(1,.8,.2)),
 ('sequence_B',3,(1,0,1)),('sequence_B',4,(1,0,1)),('sequence_B',5,(.2,0,.2)),
 ('sequence_C',3,(.2,0,.2)),('sequence_D',2,(1,0,1))])
def test_approved_sequence_numbers(name,stage,expected):
    row=run_sequence(*BY_NAME[name])[stage]
    close(tuple(row['event'][k] for k in ('possibility','necessity','width')),expected)
    if name=='sequence_B':close(tuple(row['flat_event'][k] for k in ('possibility','necessity','width')),(1,.8,.2))

@pytest.mark.parametrize('name,pair', [('B0',(0,2)),('sequence_A',(.8,2)),('sequence_B',(0,.4)),('sequence_C',(0,.4)),('sequence_D',(0,2))])
def test_pathway_count_approved_pairs(name,pair):
    result=final(name)['choquet']['pathway_count']
    close((result['lower'],result['upper']),pair)
    assert result['thresholds'][0]['state_ids']==[i for i,h in enumerate(DOMAIN) if h in THREAT]
    assert result['thresholds'][1]['state_ids']==[31]
    # Gap has units of pathway count and need not equal event width.
    close(result['gap'],pair[1]-pair[0])

@pytest.mark.parametrize('name,expected',[
 ('B0',(1,1,0,1)),('B1',(.2,1,0,1)),('B2',(.2,1,0,1)),('B4',(1,0,0,0)),
 ('B5',(1,1,1,0)),('B6',(.5,1,.6,.4)),('B7',(.2,1,0,1)),('B8',(1,1,0,1))])
def test_boundaries(name,expected):
    row=final(name)
    close((row['raw_peak'],*(row['event'][key] for key in ('possibility','necessity','width'))),expected)


def test_total_contradiction_withheld_and_hard_exclusions_auditable():
    row=final('B3')
    assert row['status']=='total_contradiction' and row['raw_peak']==0
    assert row['normalized'] is row['event'] is row['choquet'] is None
    assert row['withheld_reasons']
    assert len(row['exclusion_ledger'])==2
    assert set(row['exclusion_ledger'][0]['excluded_ids']) | set(row['exclusion_ledger'][1]['excluded_ids'])==set(range(32))
    assert all(r['authorization'].startswith('Stipulated synthetic') for r in row['exclusion_ledger'])
    post=run_sequence(BY_NAME['B3'][0]+[uniform('after-conflict',.5)])[-1]
    assert post['information']['aggregate_surprisal'] is None


def test_information_and_threat_resolution_are_distinct():
    A=run_sequence(compatible())
    for row,delta in zip(A[1:],(0,0,.8)):
        close(row['information']['aggregate_surprisal'],log(5));close(row['information']['information_content'],.8)
        close(row['signed_width_reduction'],delta)
    C=final('sequence_C')
    close(C['information']['aggregate_surprisal'],log(5));close(C['information']['information_content'],.8)
    close(C['signed_width_reduction'],.8)
    assert A[-1]['event']['possibility']!=C['event']['possibility']


def test_nonbinding_and_width_increase_analytical_values():
    rows=run_sequence(*BY_NAME['nonbinding'])
    before,after=rows[-2:]
    assert before['raw']==after['raw'] and set(after['incremental_deformation'])=={0}
    close(after['information']['aggregate_surprisal'],.2*log(2))
    close(after['information']['information_content'],1-2**(-.2))
    close(after['signed_width_reduction'],0)
    expanded=final('uniform_after_A')
    close(expanded['signed_width_reduction'],-.8)
    close(expanded['information']['aggregate_surprisal'],log(5))
    close(expanded['information']['information_content'],.8)
    assert set(expanded['normalized'])=={1} and expanded['raw_peak']==.2


def test_prior_capacity_and_log_max_deformation_identity():
    rows=run_sequence(compatible()+[assignment('weak','O_A',True,.5)])
    for prior,current in zip(rows,rows[1:]):
        for old,psi,phi,increment in zip(prior['raw_impossibility'],current['local_surprisal'],current['raw_impossibility'],current['incremental_deformation']):
            close(phi,max(old,psi));close(increment,max(0,psi-old))
    k1,k2=event_kernel('one',.5,.25),event_kernel('two',.4,1.)
    rows=run_sequence([k1,k2])
    # Incoming k1 on a vacuous prior has upper surprisal ln4, while weighting
    # that same surprisal by its posterior would give a different value.
    close(rows[1]['information']['aggregate_surprisal'],log(4))
    posterior=dict(zip(DOMAIN,rows[1]['normalized']))
    psi={h:-log(k1.compatibility(h)) for h in DOMAIN}
    assert not isclose(choquet_pair(posterior,psi)[1],log(4),abs_tol=TOL)


def test_evidence_order_changes_information_but_not_terminal_raw_state():
    strong=assignment('strong','O_A',True,.2);weak=assignment('weak','O_A',True,.5)
    forward,reverse=run_sequence([strong,weak]),run_sequence([weak,strong])
    assert forward[-1]['raw']==reverse[-1]['raw']
    close(forward[-1]['information']['aggregate_surprisal'],.2*log(2))
    close(reverse[-1]['information']['aggregate_surprisal'],.5*log(5))
    # No cumulative information quantity is computed by the evaluator.
    assert 'cumulative_information' not in forward[-1]


def test_terminal_raw_permutations_associativity_idempotence_batch_incremental():
    kernels=mismatch()
    exact=list(map(float,field_from_records([k.record() for k in kernels])))
    for order in permutations(kernels):
        raw=contract(DOMAIN,order)
        assert [raw[h] for h in DOMAIN]==exact
    a,b,c=compatible()
    left=contract(DOMAIN,[b,c],contract(DOMAIN,[a]))
    right=contract(DOMAIN,[c],contract(DOMAIN,[a,b]))
    assert left==right==contract(DOMAIN,[a,b,c])
    assert contract(DOMAIN,[a,a])==contract(DOMAIN,[a])
    distinct=run_sequence([a,assignment('distinct','O_A',True,.2)])
    assert distinct[1]['raw']==distinct[2]['raw']
    assert len(distinct[2]['accepted_evidence_ids'])==2
    with pytest.raises(ValueError,match='already accepted'):run_sequence([a,a])
    with pytest.raises(ValueError,match='different content'):run_sequence([a,replace(a,values=(.5,)*32)])

@pytest.mark.parametrize('alpha',[0,.01,.1,.2,.5,.8,1])
def test_alpha_cut_intersection_positive_support_and_raw_monotonicity(alpha):
    kernels=mismatch(0)
    rows=run_sequence(kernels)
    for stage,row in enumerate(rows):
        intersection=set(range(32))
        for k in kernels[:stage]:intersection &= {i for i,v in enumerate(k.values) if v>=alpha}
        assert {i for i,v in enumerate(row['raw']) if v>=alpha}==intersection
        if stage:
            assert all(v<=p for v,p in zip(row['raw'],rows[stage-1]['raw']))
            assert all(v==0 for v,p in zip(row['raw'],rows[stage-1]['raw']) if p==0)
    if alpha==0:
        assert intersection==set(range(32))
        assert len([v for v in rows[-1]['raw'] if v>0])==1

@pytest.mark.parametrize('order',[False,True])
def test_raw_equivalent_normalization_regression_and_negative_control(order):
    kernels=[event_kernel('k1',.5,.25),event_kernel('k2',.4,1.)]
    if order:kernels.reverse()
    final_row=run_sequence(kernels)[-1]
    close(tuple(final_row['event'][k] for k in ('possibility','necessity','width')),(1,.375,.625))
    assert final_row['raw_peak']==.4
    state=dict.fromkeys(DOMAIN,1.)
    peak=1.
    for k in kernels:
        raw=contract(DOMAIN,[k],{h:peak*state[h] for h in DOMAIN})
        peak,state=normalize(raw)
    close(bounds(state,THREAT),(1,.375,.625))
    expected=(1,.375,.625) if order else (.8,0,.8)
    close(wrong_reinflated_update(kernels),expected)
    if not order:
        assert tuple(final_row['event'][k] for k in ('possibility','necessity','width'))!=wrong_reinflated_update(kernels)

@pytest.mark.parametrize('q',Q_VALUES)
def test_channel_sensitivity(q):
    A=run_sequence(compatible(q))[-1]['event'];B=run_sequence(mismatch(q))[-1]['event']
    close(tuple(A[k] for k in ('possibility','necessity','width')),(1,1-q,q))
    close(tuple(B[k] for k in ('possibility','necessity','width')),(q,0,q))
    if q==0:assert all(k.kind=='hard' for k in compatible(q))

@pytest.mark.parametrize('factor',[.01,.1,.5,1.,1e-300])
def test_uniform_raw_scaling_is_not_uniform_cap(factor):
    row=final('sequence_A');raw=dict(zip(DOMAIN,row['raw']))
    scaled=assessment(scale_raw(raw,factor),Context())
    close(scaled['normalized'],row['normalized'])
    close(scaled['event']['width'],.2)
    if factor<=.2:
        capped=run_sequence(compatible()+[uniform('cap',factor)])[-1]
        close(capped['event']['width'],1.)


def test_near_zero_positive_grades_no_truncation_and_underflow_guard():
    small=final('near_zero')
    assert min(small['raw'])==1e-300 and all(v>0 for v in small['raw'])
    tiny=final('smallest_positive')
    assert tiny['raw_peak']>0 and tiny['status']=='partial_conflict'
    assert set(tiny['normalized'])=={1}
    assert tiny['information']['aggregate_surprisal']>700
    with pytest.raises(ValueError,match='underflows'):
        scale_raw(dict.fromkeys(DOMAIN,.2),float.fromhex('0x0.0000000000001p-1022'))


def test_choquet_constants_zero_ties_and_monotone_functions():
    field=dict(zip(DOMAIN,final('sequence_A')['normalized']))
    for v in (0,.5,2):close(choquet_pair(field,dict.fromkeys(DOMAIN,v)),(v,v))
    low=choquet_pair(field,INDICATOR);high=choquet_pair(field,PATH_COUNT)
    assert all(a<=b for a,b in zip(low,high))
    close(bounds(field,set()),(0,0,0));close(bounds(field,set(DOMAIN)),(1,1,0))


def test_distinct_statuses_and_fixed_frame():
    unavailable=final('calibration_unavailable')
    assert unavailable['status']=='calibration_unavailable'
    assert unavailable['raw'] is unavailable['raw_peak'] is unavailable['normalized'] is None
    assert unavailable['accepted_evidence_ids']==[] and len(unavailable['retained_evidence_ids'])==3
    incomplete=final('incomplete_coverage')
    assert incomplete['status']=='incomplete_pathway_coverage' and incomplete['event'] is not None
    assert incomplete['mechanism_wide_conclusion'] is None
    unknown=final('inconclusive_compatibility')
    assert unknown['status']=='compatibility_inconclusive' and unknown['raw_peak']==1
    assert unknown['event'] is unknown['choquet'] is None
    assert len({unavailable['status'],incomplete['status'],unknown['status'],final('B3')['status'],final('B2')['status']})==5
    with pytest.raises(ValueError):Context(frame_version='changed-horizon')
    with pytest.raises(ValueError):run_sequence([replace(compatible()[0],frame_version='new')])

@pytest.mark.parametrize('values,kind', [((0.,)*32,'graded'),((.2,)*32,'hard'),((float('nan'),)*32,'graded'),((1.1,)*32,'graded')])
def test_invalid_grade_or_mask_rejected(values,kind):
    with pytest.raises(ValueError):Kernel('bad',values,kind)


def test_deterministic_exports(tmp_path):
    first,second=tmp_path/'first',tmp_path/'second'
    assert execute(first)==execute(second)
    for p in first.iterdir():assert p.read_bytes()==(second/p.name).read_bytes()
    manifest=json.loads((first/'manifest.json').read_text())
    assert manifest['stage_count']==len(STAGES) and manifest['randomness']=='none'


def test_recalibrating_a_channel_changes_width_and_information():
    a,b=run_sequence(compatible(.2))[-1],run_sequence(compatible(.5))[-1]
    close(a['event']['width'],.2);close(b['event']['width'],.5)
    close(a['information']['information_content'],.8);close(b['information']['information_content'],.5)
    close(a['information']['aggregate_surprisal'],log(5));close(b['information']['aggregate_surprisal'],log(2))


def test_raw_peak_is_not_a_generic_error_status():
    partial=final('B2')
    assert partial['raw_peak']==.2 and partial['status']=='partial_conflict'
    assert set(partial['raw'])=={.2} and set(partial['normalized'])=={1}
    assert partial['event'] is not None and partial['withheld_reasons']==[]
    unknown=final('inconclusive_compatibility')
    assert unknown['raw_peak']==1 and unknown['event'] is None


def test_all_positive_deformation_values_match_direct_log_change():
    for name in ('sequence_A','sequence_B','sequence_C','sequence_D','nonbinding','uniform_after_A','normalization_forward'):
        rows=run_sequence(*BY_NAME[name])
        for before,after in zip(rows,rows[1:]):
            expected=[-log(new)+log(old) for old,new in zip(before['raw'],after['raw'])]
            close(after['incremental_deformation'],expected)


def test_finite_information_rounding_is_labeled_and_complement_retained():
    for name in ('near_zero','smallest_positive'):
        info=final(name)['information']
        assert info['aggregate_surprisal']<float('inf')
        assert info['information_content']==1.0
        assert info['information_content_complement']>0
        assert info['information_rounding']=='rounded_to_one_finite_surprisal'
