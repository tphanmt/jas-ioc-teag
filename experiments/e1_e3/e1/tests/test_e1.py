from dataclasses import replace
from itertools import permutations
import hashlib
import json
import pytest
from oracle import FLAT, LABEL, B_ONLY, reference
from e1_reference.hypotheses import enumerate_hypotheses, Hypothesis
from e1_reference.events import membership, MODELS
from e1_reference.witnesses import fixtures, evaluate, candidate_checks, Candidate
from e1_reference.inference import Evidence, contract, normalize, bounds, choquet_pair, surprisal
from e1_reference.run import evaluate_models, scenario, execute
TOL = 1e-12


def integer(h):
    return sum(int(v)*w for v,w in zip((h.O_A,h.O_B,h.C_A,h.C_B,h.I),(16,8,4,2,1)))

@pytest.mark.parametrize('number',range(32))
@pytest.mark.parametrize('fixture',['K1','K2','K3','K4','K6'])
def test_all_truth_table_entries(number,fixture):
    h = Hypothesis(*(c == '1' for c in f'{number:05b}'))
    expected = {'flat':FLAT,'pathway_label':LABEL,'full_joint':LABEL if fixture == 'K1' else B_ONLY}
    for model in MODELS:
        assert membership(h,model,fixtures(fixture)) == (number in expected[model])

@pytest.mark.parametrize('fixture,counts',[('K1',(9,7,7)),('K2',(9,7,4)),('K5',(18,14,11))])
def test_counts_and_structural_preservation(fixture,counts):
    domain = enumerate_hypotheses(fixture == 'K5')
    assert len(domain) == (64 if fixture == 'K5' else 32)
    assert tuple(sum(membership(h,m,fixtures(fixture)) for h in domain) for m in MODELS) == counts

@pytest.mark.parametrize('s',['S0','S1','S2','S3'])
@pytest.mark.parametrize('q',[0,.2,.5,1])
@pytest.mark.parametrize('fixture',['K1','K2','K3','K4','K5','K6'])
def test_exact_rational_oracle_and_invariants(s,q,fixture):
    results = evaluate_models(s,q,fixture)
    domain,evidence,raw,peak,field,specs = scenario(s,q,fixture)
    assert peak == 1
    events = [{h for h in domain if membership(h,m,specs)} for m in MODELS]
    assert events[2] <= events[1] <= events[0]
    for result in results:
        got = tuple(result[key] for key in ('possibility','necessity','width'))
        expected = tuple(float(v) for v in reference(s,result['model'],str(q),fixture))
        assert got == pytest.approx(expected,abs=TOL,rel=0)
        assert 0 <= got[1] <= got[0] <= 1
        assert result['choquet_lower'] == pytest.approx(got[1],abs=TOL,rel=0)
        assert result['choquet_upper'] == pytest.approx(got[0],abs=TOL,rel=0)
        assert got[1] == 0 or got[0] == 1
    for key in ('possibility','necessity'):
        assert results[2][key] <= results[1][key] <= results[0][key]

@pytest.mark.parametrize('s,flat,label',[
 ('S0',(1,0,1),(1,0,1)),('S1',(1,.8,.2),(.2,0,.2)),
 ('S2',(1,.8,.2),(1,.8,.2)),('S3',(1,0,1),(1,0,1))])
def test_approved_reference_numbers(s,flat,label):
    for r,expected in zip(evaluate_models(s),(flat,label,label)):
        assert tuple(r[k] for k in ('possibility','necessity','width')) == pytest.approx(expected,abs=TOL,rel=0)

@pytest.mark.parametrize('q',[0,.2,.5,1])
def test_s1_formula(q):
    f,label,joint = evaluate_models('S1',q)
    assert (f['possibility'],f['necessity']) == pytest.approx((1,1-q),abs=TOL,rel=0)
    for r in (label,joint):
        assert (r['possibility'],r['necessity']) == pytest.approx((q,0),abs=TOL,rel=0)

@pytest.mark.parametrize('k,status',[('K1','exists'),('K2','absent'),('K3','absent'),('K4','absent'),('K5','unresolved'),('K6','absent')])
def test_witness_status(k,status):
    h = Hypothesis(True,True,True,True,True)
    a,b = fixtures(k)
    result = evaluate(a,h)
    assert result['status'] == status
    assert result['exhaustive'] and result['candidates_per_completion'] == 50
    assert evaluate(b,h)['status'] == 'exists'
    if status == 'exists':
        assert len(result['alternatives'][0]['witnesses']) == 3
    elif status == 'absent':
        assert result['alternatives'][0]['witnesses'] == []


def test_unresolved_preserves_both_alternatives():
    domain,_,raw,_,_,specs = scenario('S2',witness_id='K5')
    favored = [h for h in domain if integer(h) == 21]
    assert len(favored) == 2
    assert {raw[h] for h in favored} == {1}
    assert {membership(h,'full_joint',specs) for h in favored} == {False,True}
    h = Hypothesis(True,False,True,False,True)
    with pytest.raises(ValueError,match='Refine'):
        membership(h,'full_joint',specs)
    assert evaluate(specs[0],h)['status'] == 'unresolved'


def test_one_candidate_must_satisfy_all_requirements():
    h = Hypothesis(True,True,True,True,True)
    a,_ = fixtures('K2')
    physical = candidate_checks(Candidate('A',9,'body'),a,h)
    functional = candidate_checks(Candidate('A',14,'body'),a,h)
    assert physical['physical'] and not physical['functional']
    assert functional['functional'] and not functional['physical']
    assert evaluate(a,h)['status'] == 'absent'

@pytest.mark.parametrize('change',[{'physical_pathway':'B'},{'functional_pathway':'B'},{'functional_control_support':'unsupported'}])
def test_coupling_consistency(change):
    h = Hypothesis(True,True,True,True,True)
    a,_ = fixtures()
    assert evaluate(replace(a,**change),h)['status'] == 'absent'


def test_closed_endpoint_and_domain_validation():
    a,_ = fixtures()
    h = Hypothesis(True,True,True,True,True)
    result = evaluate(replace(a,availability=(10,12)),h)
    assert [w['hour'] for w in result['alternatives'][0]['witnesses']] == [10]
    with pytest.raises(ValueError):
        replace(a,access=(-1,25))
    with pytest.raises(ValueError):
        replace(a,access=(8.5,10))


def test_min_contraction_permutation_duplicates_and_replay():
    domain = enumerate_hypotheses()
    evidence = (Evidence('a','O_A',True,.2),Evidence('b','C_A',False,.5),Evidence('c','I',True,.3))
    expected = {h:min(1 if h.O_A else .2,.5 if h.C_A else 1,1 if h.I else .3) for h in domain}
    for order in permutations(evidence):
        assert contract(domain,order) == expected
    assert contract(domain,evidence+evidence) == expected
    assert contract(domain,evidence[1:],contract(domain,evidence[:1])) == expected
    assert contract(domain,evidence[:1]) != expected
    for h in domain:
        assert expected[h] <= contract(domain,evidence[:1])[h]


def test_conflict_normalization_and_raw_equivalent_update():
    domain = enumerate_hypotheses()
    a,b = Evidence('yes','I',True,.2),Evidence('no','I',False,.2)
    raw = contract(domain,(a,b))
    peak,field = normalize(raw)
    assert peak == .2 and set(field.values()) == {1}
    assert bounds(field,set()) == (0,0,0)
    assert bounds(field,set(domain)) == (1,1,0)
    c = Evidence('third','O_A',True,.5)
    continued = contract(domain,(c,),{h:peak*field[h] for h in domain})
    assert continued == contract(domain,(a,b,c))
    assert contract(domain,(c,),field) != continued
    hard = contract(domain,(Evidence('yes','I',True,0),Evidence('no','I',False,0)))
    assert normalize(hard) == (0,None)
    with pytest.raises(ValueError):
        bounds(None,set())
    assert surprisal(0) == float('inf') and surprisal(1) == 0


def test_choquet_nonindicator_constant_ties_zero_and_ordering():
    field = {'a':1,'b':.5,'c':.2}
    assert choquet_pair(field,{'a':0,'b':1,'c':3}) == pytest.approx((0,.9),abs=TOL,rel=0)
    assert choquet_pair(field,dict.fromkeys(field,2)) == (2,2)
    assert choquet_pair(field,dict.fromkeys(field,0)) == (0,0)
    low = choquet_pair(field,{'a':0,'b':1,'c':1})
    high = choquet_pair(field,{'a':1,'b':2,'c':2})
    assert low[0] <= low[1] and high[0] <= high[1]
    assert low[0] <= high[0] and low[1] <= high[1]


def test_reproducibility_and_manifest(tmp_path):
    first,second = tmp_path/'first',tmp_path/'second'
    assert execute(first) == execute(second)
    for path in first.iterdir():
        assert path.read_bytes() == (second/path.name).read_bytes()
    manifest = json.loads((first/'manifest.json').read_text())
    for name,digest in manifest['artifact_sha256'].items():
        assert hashlib.sha256((first/name).read_bytes()).hexdigest() == digest

@pytest.mark.parametrize('bad',[-.1,1.1,float('nan'),float('inf')])
def test_invalid_grades_rejected(bad):
    with pytest.raises(ValueError):
        Evidence('bad','I',True,bad)
    with pytest.raises(ValueError):
        normalize({'a':bad})

@pytest.mark.parametrize('number',range(32))
@pytest.mark.parametrize('interface',[False,True])
def test_refined_truth_table_entries(number,interface):
    h = Hypothesis(*(c == '1' for c in f'{number:05b}'),interface)
    expected = number in B_ONLY or (interface and number in (21,23,29,31))
    assert membership(h,'full_joint',fixtures('K5')) == expected


def test_complement_is_not_cooperation_and_intent_is_required():
    a,b = fixtures()
    # Harmful intent without any opportunity is a valid non-threat configuration.
    h = Hypothesis(False,False,True,True,True)
    assert h in enumerate_hypotheses()
    assert not membership(h,'full_joint',(a,b))
    assert not membership(Hypothesis(True,True,True,True,False),'full_joint',(a,b))
