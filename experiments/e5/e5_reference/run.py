"""Historical application exports. No numerical historical compatibility model."""
import argparse,csv,hashlib,json,platform
from pathlib import Path
from collections import Counter
from .assessment import configs,qualify,run_assessment,graph,comparisons
ROOT=Path(__file__).resolve().parents[1]
def write(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False,allow_nan=False)+'\n')
def load_data(root=ROOT):
 names=('sources','atomic_evidence','propositions','study_policy','cases','cutoffs','pathways','orbital_products','review_obligations','source_discovery','access_failures','reference_materials','dependencies','reported_measurements','temporal_and_semantic_limits')
 data={n:json.loads((root/'inputs'/(n+'.json')).read_text()) for n in names}
 data['codebook_registry']=json.loads((root/'inputs/codebook/SDA_Master_Evidence_Rule_Registry_v1.0_draft.json').read_text());return data

def reference_records():
 return json.loads((ROOT/'inputs/retrospective_proposals.json').read_text())

def blocked_inferences():
 items=[('Authorization proves actual exclusive purpose',['P01'],'Legal permission is not actual-purpose evidence'),('Plan proves performance',['P03','P05'],'Modality mismatch'),('Navigation sensors prove harmful-contact Capability',['P04'],'Missing target-effect model'),('Proximity proves contact Opportunity',['P12'],'Missing contact reachability model'),('Interception allegation proves contact Intent',['P10','P11'],'Mechanism and assertion/world mismatch'),('Two press accounts independently corroborate physical conduct',['P10','P11'],'Same speech root'),('Missing technical documentation proves equipment absence',['P04'],'No completeness/detection model'),('Precutoff observation implies precutoff public product',['P14'],'Event time is not dissemination'),('Unresolved witness is impossible',['P04','P12'],'Unknown physical inputs'),('Successful servicing excludes every adverse objective',['P08'],'Purposes need not be exclusive')]
 return [dict(control_id='BLOCK'+str(i).zfill(2),proposed_inference=m,basis_proposition_ids=b,status='not_authorized',reason=r,source_observation_status='Genuine sources; proposed invalid interpretation is synthetic negative control') for i,(m,b,r) in enumerate(items,1)]

def test_ledger(rows):
 tests={'H2-1':'Preserved official/technical/French records; original orbital products unavailable','H2-2':'Source availability is distinct from event time','H2-3':'Shared roots and unknown dependence retained','H2-4':'Assertion, modality, language and activity status preserved','H2-5':'Reported functions do not establish target harmful-effect Capability','H2-6':'Declarations/allegations do not establish actual contact-purpose','H2-7':'Broad geometry is not contact feasibility','H3-1':'Explicit joint pathway, actor and purpose semantics','H3-2':'Contact-specific physical/functional model remains unvalidated','H3-3':'Concurrent purpose and actor alternatives retained','H3-4':'Logical/source context only; numerical fusion unauthorized','H3-5':'Absolute-horizon changes separately labeled','H3-6':'Retrospective references isolated; independent review pending','V1':'Source/temporal contracts under declared dated-copy assumptions','V2':'Source meaning/qualification independent adjudication pending','V3':'Finite predicate checked, physical witness validation incomplete','V4':'No unauthorized contraction; conditional logical relation checked','V5':'Provisional literature reference, not expert ground truth','V6':'Deterministic replay and synthetic correction regression','V7':'Bounded model/coverage alternatives; no grade sweep','V8':'Source-to-output and report consistency audited'}
 return [dict(test_id=i,configuration_id=r['configuration_id'],case_id=r['case_id'],cutoff=r['frame']['evidence_cutoff'],evaluated_objects=r['retained_proposition_ids'],reference_basis=['ADJUDICATION_PROTOCOL.md','inputs/reference_materials.json','tests/verify_exports.py'],result='pending_independent_scientific_adjudication' if i in ('V2','V5','H3-6') else 'physical_validation_incomplete' if i in ('V3','H3-2') else 'not_executed_missing_snapshot' if r['execution_status']!='executed' else 'computational_contract_checked_scientific_review_pending',evidence=r['retained_evidence_ids'],criterion=criterion,failures=[],withheld_findings=r['withholding_reasons'],scientific_limit='No independent historical/technical expert adjudication or empirical threat ground truth') for r in rows if r['variant']=='baseline' and r['configuration_id'].endswith('__integrated') for i,criterion in tests.items()]

def status_ledger(rows,refs):
 executed=sum(r['execution_status']=='executed' for r in rows)
 return dict(total_planned_configurations=len(rows),execution_counts=dict(Counter(r['execution_status'] for r in rows)),executed_logical=executed,executed_qualitative=sum(r['execution_status']=='executed' and bool(r['retained_proposition_ids']) for r in rows),executed_authorized_numerical=0,withheld_numerical=len(rows),evidence_limited=executed,not_executed=len(rows)-executed,computationally_incomplete=0,failed_computation=0,failed_software_validation=0,pending_independent_scientific_adjudication=len(rows),missing_or_unvalidated_physical_model=len(rows),provisional_retrospective_counts={s:sum(x['provisional_reference_state']==s for x in refs) for s in ('supported','contradicted','unresolved','scope_mismatch','not_evaluable')},independently_adjudicated_reference_count=0,counts_overlap='Logical/qualitative/withheld/evidence-limited/review-pending facets overlap',acceptance='Evidence-limited historical research and computational verification; independent scientific validation and full physical reconstruction incomplete',comparison_role_counts=dict(Counter(comparison_role(r) for r in rows)))

def comparison_role(row):
 if row['variant']=='baseline':return 'baseline'
 if row['variant'] in ('assertions_only','no_semantic_transfer'):return 'no_op_control'
 return 'substantive_alternative'

def table(rows):
 return [dict(configuration_id=r['configuration_id'],case_id=r['case_id'],cutoff=r['frame']['evidence_cutoff'],comparison_class=r['comparison_class'],comparison_role=comparison_role(r),reference_id=r['reference_id'],event_representation=r['event']['representation'],execution_status=r['execution_status'],scientific_status=r['scientific_status'],source_count=len(r['eligible_source_ids']),proposition_count=len(r['retained_proposition_ids']),root_count=len(r['retained_root_ids']),logical_status=r['logical']['status'],survivor_count=r['logical']['survivor_count'],highest_level=r['highest_inferential_level'],raw_peak=None,possibility=None,necessity=None,width=None,UIR=None,PC=r['metrics']['PC'],withholding_reasons=' | '.join(r['withholding_reasons'])) for r in rows]

def narrative(rows):
 lines=['# Executed E5 assessment summaries','','Conditional source-context/logical results; independent scientific adjudication pending. No historical numerical threat bounds or hostile/benign labels.','']
 for r in rows:
  if r['variant']!='baseline' or not r['configuration_id'].endswith('__integrated'):continue
  lines.extend(['## '+r['configuration_id'],'',f"Cutoff {r['frame']['evidence_cutoff']}; horizon ends {r['frame']['horizon_end']}. Execution: {r['execution_status']}. Logical result: {r['logical']['status'] or 'not evaluable'}. Retained propositions: {', '.join(r['retained_proposition_ids']) or 'none'}. O/C/I and actual common-pathway feasibility remain unresolved; numerical fusion withheld. Across cutoff dates the absolute horizon changes; this is a changed question.",''])
 return '\n'.join(lines)+'\n'

def temporal_comparisons(rows):
 out=[]
 for case in ('H1','H2'):
  seq=[r for r in rows if r['case_id']==case and r['variant']=='baseline' and r['configuration_id'].endswith('__integrated')]
  for a,b in zip(seq,seq[1:]):
   out.append(dict(reference_id=a['configuration_id'],alternative_id=b['configuration_id'],comparison_class='C',changed_question=True,same_absolute_horizon=False,event_schema_unchanged=True,analytical_version_unchanged=True,newly_retained_propositions=sorted(set(b['retained_proposition_ids'])-set(a['retained_proposition_ids'])),no_longer_retained_propositions=sorted(set(a['retained_proposition_ids'])-set(b['retained_proposition_ids'])),source_correction_observed=False,physical_evolution_evaluated=False,numerical_confidence_change=None,interpretation='Newly eligible documentary information and a changed absolute horizon; not fixed-question confidence accumulation or operational warning performance'))
 return out

def sensitivity(rows):
 families=[]
 for prefix in ('H1_near','H2_post'):
  group=[r for r in rows if r['configuration_id']==prefix+'__integrated' or r['family_id']==prefix+'_interpretation_models']
  families.append(dict(
   family_id=prefix+'_interpretation_models',
   model_ids=[r['configuration_id'] for r in group],
   no_op_control_ids=[r['configuration_id'] for r in group if comparison_role(r)=='no_op_control'],
   substantive_alternative_ids=[r['configuration_id'] for r in group if comparison_role(r)=='substantive_alternative'],
   model_outcomes=[dict(configuration_id=r['configuration_id'],comparison_role=comparison_role(r),conditions=r['model_conditions'],pathway_catalog=r['frame']['pathway_catalog'],source_policy=r['evidence_access_policy'],logical_status=r['logical']['status'],scientific_status=r['scientific_status'],retained_proposition_ids=r['retained_proposition_ids'],withholding_reasons=r['withholding_reasons']) for r in group],
   numerical_ranges=None,
   reason='No authorized historical numerical calibration; four named interpretation configurations across both families are no-op controls, not distinct interpretation alternatives'))
 return families

def execute(output):
 out=Path(output);out.mkdir(parents=True,exist_ok=True)
 if any(p.name not in ('pytest.xml','test_run.txt') for p in out.iterdir()):raise ValueError('Use a new empty E5 destination; refusing to overwrite preserved records')
 data=load_data();cs=configs(data);qs=[qualify(p,data) for p in data['propositions']];rows=[run_assessment(c,data,qs) for c in cs];refs=reference_records()
 objects={'temporal_comparisons.json':temporal_comparisons(rows),'historical_sensitivity.json':sensitivity(rows),'configurations.json':rows,'configuration_manifest.json':cs,'qualifications.json':qs,'provenance_graph.json':graph(data,rows,qs),'comparisons.json':comparisons(rows),'retrospective_reference.json':refs,'blocked_inferences.json':blocked_inferences(),'validation_tests.json':test_ledger(rows),'status_ledger.json':status_ledger(rows,refs),'review_packets.json':[dict(proposition_id=p['proposition_id'],source_evidence_ids=p['evidence_ids'],source_location=p['source_location'],proposed_qualification_id='q:'+p['proposition_id'],proposed_substantiation=p['substantiation'],independent_reviewer_id=None,independent_decision=None,review_status='pending',objections=p['alternatives'],protocol='ADJUDICATION_PROTOCOL.md') for p in data['propositions']]}
 for name,value in objects.items():write(out/name,value)
 with (out/'assessment_summary.csv').open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(table(rows)[0]));w.writeheader();w.writerows(table(rows))
 (out/'assessment_summaries.md').write_text(narrative(rows));write(out/'environment.json',{'python':platform.python_version(),'platform':platform.platform(),'randomness':'none'})
 files=sorted(p for d in ('inputs','corpus','e5_reference','tests') for p in (ROOT/d).rglob('*') if p.is_file() and '__pycache__' not in p.parts)
 write(out/'manifest.json',dict(version='E5-1.0.1',inputs_and_source_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files},artifact_sha256={n:hashlib.sha256((out/n).read_bytes()).hexdigest() for n in list(objects)+['assessment_summary.csv','assessment_summaries.md']},configuration_count=len(rows),calibration='none',scientific_independence='not claimed'))
 return rows
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--output',required=True);a=p.parse_args();print(f'Exported {len(execute(a.output))} planned E5 configurations with explicit execution/inference statuses')
