"""Independent numerical/logical/semantic-contract audit of fixed E5 reports.

Does not certify source truth, translations, physical validity or expert review.
"""
import csv,json,hashlib,sys
from pathlib import Path
from collections import Counter
from datetime import datetime,timedelta
from reference import read,hash_json,VARS,ROUTE,STATES,expected_configurations,row_reference

ROOT=Path(__file__).resolve().parents[1]
INPUT_SEAL='a05c1b7054acb7879ee48fc20e7b88dee3e96ed2c0cd3d1e265845fac07d95f1'
MECHANISM='deliberate degradation of target attitude-pointing performance through mechanical contact'
MODEL='historical_modal_completion_v1'
NUMERIC_REASON='No authorized historical observation-to-compatibility or cross-channel calibration model; no empirical TEAG bounds or surrogate vacuous field reported'
PHYSICAL_REASON='No qualified historically eligible target-relative state/uncertainty, technical effect envelope and common-pathway physical model'
SCALAR_KEYS={'configuration_id','case_id','cutoff_id','reference_id','comparison_class','family_id','variant','frame','model_conditions','model_condition_status','assumption_note','evidence_access_policy','availability_ledger','eligible_source_ids','eligible_proposition_ids_before_view','retained_proposition_ids','retained_evidence_ids','retained_root_ids','qualification_ids','authorized_constraint_ids','numerical_kernels','logical_exclusion_ledger','event','logical','IOC','numerical','qualitative_finding_ids','qualitative_threat_ordering','highest_inferential_level','execution_status','scientific_status','physical_model_status','scientific_review_status','mechanism_wide_threat_conclusion','withholding_reasons','alternatives','metrics','verification_reference'}

def load():
 data={p.stem:read(p) for p in (ROOT/'inputs').glob('*.json')};data['codebook_registry']=read(ROOT/'inputs/codebook/SDA_Master_Evidence_Rule_Registry_v1.0_draft.json');return data

def seal(data):return hash_json({**data,'corpus':{p.name:p.read_text() for p in sorted((ROOT/'corpus').glob('*.txt'))}})

def check_row(r,c,data):
 x=row_reference(c,data);cut=next(x for x in data['cutoffs'] if x['cutoff_id']==c['cutoff_id']);case=next(x for x in data['cases'] if x['case_id']==c['case_id'])
 assert set(r)==SCALAR_KEYS,'Assessment schema differs'
 for key in ('configuration_id','case_id','cutoff_id','reference_id','comparison_class','family_id','variant','assumption_note'):assert r[key]==c[key],key
 for key in ('availability_ledger','eligible_source_ids','eligible_proposition_ids_before_view','retained_proposition_ids','retained_evidence_ids','retained_root_ids'):assert r[key]==x[key],key
 assert r['model_conditions']==c['conditions']
 assert r['model_condition_status']=='explicit conditional alternatives; not source-established historical constraints'
 assert r['evidence_access_policy']==('strict_independent_capture' if c['strict_archive'] else data['study_policy']['evidence_access_policy'])
 assert r['qualification_ids']==['q:'+i for i in x['retained_proposition_ids']]
 assert r['authorized_constraint_ids']==r['numerical_kernels']==r['logical_exclusion_ledger']==[]
 expectedframe=dict(frame_id=c['configuration_id']+':frame',assessed_spacecraft=case['assessed_spacecraft'],target=case['target'],candidate_actors=case['candidate_actors'],actor_attribution='candidate roles retained; no forced event-specific command attribution',mechanism=MECHANISM,effect='attitude-pointing degradation',horizon_start=cut['horizon_start'],horizon_end=cut['horizon_end'],horizon_hours=24,pathway_catalog=c['coverage'],pathway_catalog_exhaustive=False,model_version=MODEL,evidence_cutoff=cut['cutoff'])
 assert r['frame']==expectedframe,'frame'
 predicates={'joint':'actor_link AND I_contact AND ((O_A AND C_A AND K_A) OR (O_B AND C_B AND K_B))','flat':'actor_link AND I_contact AND (O_A OR O_B) AND (C_A OR C_B)','label':'actor_link AND I_contact AND ((O_A AND C_A) OR (O_B AND C_B))'}
 assert r['event']==dict(predicate=predicates[c['event_model']] if 'B' in c['coverage'] else 'actor_link AND I_contact AND O_A AND C_A AND K_A',representation=c['event_model'],variables=list(VARS),domain_size=2048,threat_completion_ids=x['event'],physical_witness_status='unresolved',witness_inputs=None,implementation='E1 flat/pathway-label Boolean operators on explicit joint compatibility flags; no fabricated physical witness')
 assert r['logical']==dict(status=x['relation'],survivor_ids=x['survivor'],survivor_count=None if x['survivor'] is None else len(x['survivor']),threat_survives=None if x['survivor'] is None else bool(set(x['survivor'])&set(x['event'])),non_threat_survives=None if x['survivor'] is None else bool(set(x['survivor'])-set(x['event'])),interpretation='Finite propositional completions under declared assumptions, not physically validated trajectories or historical truth')
 assert r['IOC']==dict(Opportunity={'status':'unresolved','basis_proposition_ids':[p for p in x['retained_proposition_ids'] if ROUTE[p]=='O'],'limitation':'Broad/reported geometry or past contact is not a qualified current-horizon reachability certificate'},Capability={'status':'unresolved_target_effect','basis_proposition_ids':[p for p in x['retained_proposition_ids'] if ROUTE[p]=='C'],'limitation':'Technical and servicing functions do not establish target-specific harmful-contact effect production'},Intent={'status':'unresolved_contact_specific_purpose','basis_proposition_ids':[p for p in x['retained_proposition_ids'] if ROUTE[p]=='I'],'limitation':'Declaration/allegation retained with source attribution; nonexclusive actual contact-purpose alternatives remain'})
 assert r['numerical']==dict(status='withheld_unauthorized_historical_calibration',raw_field=None,raw_peak=None,normalized_field=None,possibility=None,necessity=None,width=None,choquet=None,maximizing_witnesses=None,binding_constraints=None),'numerical withholding'
 assert r['qualitative_finding_ids']==x['retained_proposition_ids'] and r['qualitative_threat_ordering'] is None
 assert r['highest_inferential_level']==('qualitative_source_context_and_conditional_logical_nonresolution' if x['executed'] and x['retained_proposition_ids'] else 'conditional_logical_nonresolution' if x['executed'] else 'not_executed')
 assert r['execution_status']==('executed' if x['executed'] else 'not_executed_missing_snapshot')
 assert r['scientific_status']==('evidence_limited_pending_independent_adjudication' if x['executed'] else 'historical_reconstruction_not_evaluable')
 assert r['physical_model_status']=='missing_or_unvalidated' and r['scientific_review_status']=='pending' and r['mechanism_wide_threat_conclusion'] is None
 why=[NUMERIC_REASON,PHYSICAL_REASON,'Independent historical/multilingual and physical/technical adjudication pending']
 if not x['executed']:why.insert(0,'No eligible case-specific historical evidence snapshot under this cutoff/policy; assessment not executed')
 assert r['withholding_reasons']==why
 assert r['alternatives']==['compatible contact without harmful purpose','harmful purpose without physical Opportunity','harmful purpose and Opportunity without necessary Capability','Opportunity and Capability on incompatible pathways','unresolved controlling actor','concurrent servicing, collection and other purposes','unmodeled technical implementation']
 total=x['conclusions']
 assert r['metrics']==dict(reported_conclusion_count=total,source_conclusion_count=len(x['retained_proposition_ids']) if x['executed'] else 0,independently_adjudicated_conclusion_count=0,UIR=None,UIR_reason='No independent scientifically adjudicated supported-subset reference; not assigned zero',precision=None,recall=None,semantic_metric_reason='Independent proposition reference unavailable',provenance_outputs_requiring_lineage=total,complete_required_lineage_outputs=total,PC=1. if total else None,PC_scope='Source/evidence/proposition/qualification/rule/model/output contract completeness; not source truth or physical validity')
 assert r['verification_reference']==dict(file='independent_checks.json',configuration_id=c['configuration_id'])
 return x

def expected_graph(data,rows,qualifications):
 nodes={};edges=set()
 def node(i,k,a):nodes[i]={'id':i,'kind':k,'attributes':a}
 def edge(a,b,k):edges.add((a,b,k))
 node('model:'+MODEL,'analytical_model',{'version':MODEL,'calibration':'none'})
 rules={r['rule_id']:r for f in data['codebook_registry']['families'] for r in f['rules']}
 for s in data['sources']:node(s['source_id'],'source_version',s);node(s['reporting_root_id'],'observation_root',{'id':s['reporting_root_id']})
 for e in data['atomic_evidence']:node(e['id_k'],'atomic_evidence',e);edge(e['d_k'],e['id_k'],'source_record');edge(e['r_k'],e['id_k'],'observation_origin')
 for p,q in zip(data['propositions'],qualifications):
  pid=p['proposition_id'];node(pid,'scoped_proposition',p);node(q['qualification_id'],'qualification',q)
  for e in p['evidence_ids']:edge(e,pid,'source_grounded_interpretation')
  edge(pid,q['qualification_id'],'qualification_input');edge('model:'+MODEL,q['qualification_id'],'processing_model')
  for rid in p['codebook_rule_ids']:node(rid,'inference_rule',rules[rid]);edge(rid,q['qualification_id'],'design_rule_review')
 for r in rows:
  aid=r['configuration_id'];node(aid,'assessment_output',{'frame':r['frame'],'scientific_status':r['scientific_status']});edge('model:'+MODEL,aid,'assessment_model')
  for pid in r['retained_proposition_ids']:edge('q:'+pid,aid,'retained_context_not_constraint')
 graph=dict(analytical_version=MODEL,nodes=[nodes[i] for i in sorted(nodes)],edges=[dict(source=a,target=b,relation=k) for a,b,k in sorted(edges)])
 # E3 canonical convention uses ASCII escaping, independently reproduced here.
 graph['graph_id']=hashlib.sha256(json.dumps(graph,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
 return graph

def expected_comparisons(rows):
 out=[];lookup={r['configuration_id']:r for r in rows}
 for r in rows:
  ref=lookup[r['reference_id']];a=set(r['event']['threat_completion_ids']);b=set(ref['event']['threat_completion_ids'])
  out.append(dict(configuration_id=r['configuration_id'],reference_id=r['reference_id'],comparison_class=r['comparison_class'],same_event=a==b,same_frame=all(r['frame'][k]==ref['frame'][k] for k in r['frame'] if k!='frame_id'),extra_completion_ids=sorted(a-b),missing_completion_ids=sorted(b-a),event_symmetric_difference=len(a^b),removed_proposition_ids=sorted(set(ref['retained_proposition_ids'])-set(r['retained_proposition_ids'])),added_proposition_ids=sorted(set(r['retained_proposition_ids'])-set(ref['retained_proposition_ids'])),logical_relation_reference=ref['logical']['status'],logical_relation_alternative=r['logical']['status'],numerical_difference=None,numerical_comparison_status='not_authorized_no_historical_calibration',interpretation='Event-set discrepancy or conditional qualitative comparison only; not empirical accuracy or confidence gain'))
 return out

def check_qualifications(actual,data):
 assert len(actual)==16
 reason_map={
 'G1':('provisional_source_grounding_checked','Original-language excerpt, source locator and reporting root retained; whole-version capture and independent review remain limited'),
 'G2':('not_authorized_for_horizon_transfer','Assertion scope is documented; no automatic transfer from historical/planned activity to target-specific future harmful-contact state'),
 'G3':('not_met_no_scoped_contradiction','The qualified source assertion does not establish a contradiction of any contact-threat completion'),
 'G4':('alternatives_retained','Concurrent purposes, uncertain actor control, technical limits, broad geometry and unmodeled implementations retained'),
 'G5':('dependence_and_coverage_limited','Shared root is preserved; distinct documents do not establish independent physical corroboration; missing evidence is not absence'),
 'G6':('withheld_no_validated_mapping','Codebook design rule is not a calibrated historical mapping or validated physical-effect implication'),
 'G7':('computational_contract_checked','Typed I/O, traceability, versioning and abstention are deterministic; semantic/expert validation is separate')}
 for q,p in zip(actual,data['propositions']):
  dim=ROUTE[p['proposition_id']]
  expected=dict(qualification_id='q:'+p['proposition_id'],proposition_id=p['proposition_id'],substantiation=p['substantiation'],substantiation_scope=p['qualification_scope'],use_disposition=p['inference_use'],proposed_IOC_destination=dim,mechanism=MECHANISM,actor=p['actor'],target=p['target'],temporal_scope=p['event_time'],codebook_rule_ids=p['codebook_rule_ids'],gates=[dict(gate_id=k,result=v[0],justification=v[1],procedure='source_grounded_research_assistant_review_v1',supporting_evidence_ids=p['evidence_ids'],reviewer_id=None,independent_scientific_review='pending') for k,v in reason_map.items()],authorized_logical_constraint=False,authorized_numerical_mapping=False,contradicted_state_ids=[],compatibility_parameters=None,withholding_reason='Contextual/source-level claim retained; '+PHYSICAL_REASON if dim in ('O','C') else 'No source-to-actual-contact-purpose/actor inference or justified contradiction; retain attributed assertion',independent_adjudication='pending')
  assert q==expected,'qualification differs '+p['proposition_id']

def expected_table(rows):
 out=[]
 for r in rows:
  out.append(dict(configuration_id=r['configuration_id'],case_id=r['case_id'],cutoff=r['frame']['evidence_cutoff'],comparison_class=r['comparison_class'],comparison_role=expected_role(r),reference_id=r['reference_id'],event_representation=r['event']['representation'],execution_status=r['execution_status'],scientific_status=r['scientific_status'],source_count=len(r['eligible_source_ids']),proposition_count=len(r['retained_proposition_ids']),root_count=len(r['retained_root_ids']),logical_status=r['logical']['status'],survivor_count=r['logical']['survivor_count'],highest_level=r['highest_inferential_level'],raw_peak=None,possibility=None,necessity=None,width=None,UIR=None,PC=r['metrics']['PC'],withholding_reasons=' | '.join(r['withholding_reasons'])))
 return out

def expected_role(row):
 controls={'H1_near__assertions_only','H1_near__no_semantic_transfer','H2_post__assertions_only','H2_post__no_semantic_transfer'}
 if row['configuration_id'] in controls:return 'no_op_control'
 return 'baseline' if row['variant']=='baseline' else 'substantive_alternative'

def expected_narrative(rows):
 lines=['# Executed E5 assessment summaries','','Conditional source-context/logical results; independent scientific adjudication pending. No historical numerical threat bounds or hostile/benign labels.','']
 for r in rows:
  if r['variant']!='baseline' or not r['configuration_id'].endswith('__integrated'):continue
  lines.extend(['## '+r['configuration_id'],'',f"Cutoff {r['frame']['evidence_cutoff']}; horizon ends {r['frame']['horizon_end']}. Execution: {r['execution_status']}. Logical result: {r['logical']['status'] or 'not evaluable'}. Retained propositions: {', '.join(r['retained_proposition_ids']) or 'none'}. O/C/I and actual common-pathway feasibility remain unresolved; numerical fusion withheld. Across cutoff dates the absolute horizon changes; this is a changed question.",''])
 return '\n'.join(lines)+'\n'

def expected_status(rows,refs):
 e=sum(r['execution_status']=='executed' for r in rows)
 return dict(total_planned_configurations=len(rows),execution_counts=dict(Counter(r['execution_status'] for r in rows)),executed_logical=e,executed_qualitative=sum(r['execution_status']=='executed' and bool(r['retained_proposition_ids']) for r in rows),executed_authorized_numerical=0,withheld_numerical=len(rows),evidence_limited=e,not_executed=len(rows)-e,computationally_incomplete=0,failed_computation=0,failed_software_validation=0,pending_independent_scientific_adjudication=len(rows),missing_or_unvalidated_physical_model=len(rows),provisional_retrospective_counts={s:sum(r['provisional_reference_state']==s for r in refs) for s in ('supported','contradicted','unresolved','scope_mismatch','not_evaluable')},independently_adjudicated_reference_count=0,counts_overlap='Logical/qualitative/withheld/evidence-limited/review-pending facets overlap',acceptance='Evidence-limited historical research and computational verification; independent scientific validation and full physical reconstruction incomplete',comparison_role_counts=dict(Counter(expected_role(r) for r in rows)))

def audit(out,write=False):
 out=Path(out);data=load();assert seal(data)==INPUT_SEAL,'Historical input fixture seal differs'
 sources={s['source_id']:s for s in data['sources']}
 for s in sources.values():assert hashlib.sha256((ROOT/s['preserved_file']).read_bytes()).hexdigest()==s['preserved_sha256'],s['source_id']+': excerpt changed'
 # Manual semantic anchors check assertion/planning/purpose scope and shared roots.
 p={p['proposition_id']:p for p in data['propositions']}
 assert p['P03']['semantic_type']==p['P05']['semantic_type']=='planned_activity'
 assert p['P10']['semantic_type']=='source_assertion' and p['P10']['mechanism_scope']=='information_acquisition_allegation'
 assert sources['S08']['reporting_root_id']==sources['S09']['reporting_root_id']==sources['S07']['reporting_root_id']
 assert sources['S07']['historical_available_by'] is None and sources['S11']['historical_available_by'] is None
 assert all(not p['historical_IOC_constraint_authorized'] for p in data['propositions'])
 manifest=read(out/'manifest.json');cs=expected_configurations(data);assert read(out/'configuration_manifest.json')==cs
 rows=read(out/'configurations.json');assert len(rows)==70==len(cs)
 checks=[]
 for r,c in zip(rows,cs):
  check_row(r,c,data);checks.append(dict(configuration_id=r['configuration_id'],status='passed_computational_contract',logical_completion_mismatches=0,maximum_numerical_discrepancy=None,numerical_comparison_status='not_applicable_no_authorized_historical_bounds',scientific_source_adjudication='pending'))
 qs=read(out/'qualifications.json');check_qualifications(qs,data)
 assert read(out/'provenance_graph.json')==expected_graph(data,rows,qs),'Provenance differs'
 assert read(out/'comparisons.json')==expected_comparisons(rows),'Comparison differs'
 check_temporal_sensitivity(out,rows)
 refs=read(out/'retrospective_reference.json');assert refs==data['retrospective_proposals'],'Retrospective provisional reference corrupted'
 assert read(out/'status_ledger.json')==expected_status(rows,refs),'Status counts differ'
 packets=[dict(proposition_id=p['proposition_id'],source_evidence_ids=p['evidence_ids'],source_location=p['source_location'],proposed_qualification_id='q:'+p['proposition_id'],proposed_substantiation=p['substantiation'],independent_reviewer_id=None,independent_decision=None,review_status='pending',objections=p['alternatives'],protocol='ADJUDICATION_PROTOCOL.md') for p in data['propositions']]
 assert read(out/'review_packets.json')==packets,'Review packet differs'
 # Explicit invalid transformation catalogue is a design input, not an observation.
 blocked=read(out/'blocked_inferences.json');assert len(blocked)==10
 expected_bases=[['P01'],['P03','P05'],['P04'],['P12'],['P10','P11'],['P10','P11'],['P04'],['P14'],['P04','P12'],['P08']]
 for i,b in enumerate(blocked):
  assert b['control_id']=='BLOCK'+str(i+1).zfill(2) and b['basis_proposition_ids']==expected_bases[i] and b['status']=='not_authorized'
  assert b['source_observation_status']=='Genuine sources; proposed invalid interpretation is synthetic negative control'
  assert set(b)=={'control_id','proposed_inference','basis_proposition_ids','status','reason','source_observation_status'}
  assert b['proposed_inference']==data['blocked_transformations'][i]['proposed_inference'] and b['reason']==data['blocked_transformations'][i]['reason']
 tests=read(out/'validation_tests.json');expected=[]
 for r in rows:
  if r['variant']!='baseline' or not r['configuration_id'].endswith('__integrated'):continue
  for i in ['H2-1','H2-2','H2-3','H2-4','H2-5','H2-6','H2-7','H3-1','H3-2','H3-3','H3-4','H3-5','H3-6','V1','V2','V3','V4','V5','V6','V7','V8']:
   status='pending_independent_scientific_adjudication' if i in ('V2','V5','H3-6') else 'physical_validation_incomplete' if i in ('V3','H3-2') else 'not_executed_missing_snapshot' if r['execution_status']!='executed' else 'computational_contract_checked_scientific_review_pending'
   expected.append(dict(test_id=i,configuration_id=r['configuration_id'],case_id=r['case_id'],cutoff=r['frame']['evidence_cutoff'],evaluated_objects=r['retained_proposition_ids'],reference_basis=['ADJUDICATION_PROTOCOL.md','inputs/reference_materials.json','tests/verify_exports.py'],result=status,evidence=r['retained_evidence_ids'],criterion=data['validation_plan'][i],failures=[],withheld_findings=r['withholding_reasons'],scientific_limit='No independent historical/technical expert adjudication or empirical threat ground truth'))
 assert tests==expected,'Scientific test ledger differs'
 desired=expected_table(rows)
 with (out/'assessment_summary.csv').open(newline='') as f:
  reader=csv.DictReader(f);actual=list(reader);assert reader.fieldnames==list(desired[0])
 assert actual==[{k:'' if v is None else str(v) for k,v in x.items()} for x in desired],'Summary CSV differs'
 assert (out/'assessment_summaries.md').read_text()==expected_narrative(rows),'Narrative summary contains unsupported/altered claim'
 assert manifest['version']=='E5-1.0.1' and manifest['configuration_count']==70 and manifest['calibration']=='none' and manifest['scientific_independence']=='not claimed'
 required={'temporal_comparisons.json','historical_sensitivity.json','configurations.json','configuration_manifest.json','qualifications.json','provenance_graph.json','comparisons.json','retrospective_reference.json','blocked_inferences.json','validation_tests.json','status_ledger.json','review_packets.json','assessment_summary.csv','assessment_summaries.md'}
 assert set(manifest['artifact_sha256'])==required
 for n,h in manifest['artifact_sha256'].items():assert hashlib.sha256((out/n).read_bytes()).hexdigest()==h,n+': integrity differs'
 for n,h in manifest['inputs_and_source_sha256'].items():assert hashlib.sha256((ROOT/n).read_bytes()).hexdigest()==h,n+': source integrity differs'
 result=dict(status='passed_computational_and_reporting_contracts',configurations_audited=len(rows),source_records=len(sources),provisional_propositions=len(data['propositions']),independent_scientific_review='pending',empirical_threat_validation='not_established',numerical_accuracy=None,numerical_accuracy_reason='No authorized historical numerical outputs',logical_predicate_mismatches=0,audit_scope='Source/excerpt integrity; sealed provisional inputs; eligibility sets; all2048 modal completions; qualification/withholding contracts; full graph; reports/CSV/narrative; review and reference status',exclusions='Does not independently adjudicate original-source meaning, translation truth, historical availability assumptions or physical validity')
 for n,v in [('independent_checks.json',checks),('independent_verification.json',result)]:
  if (out/n).exists():assert read(out/n)==v,n+': verifier product differs'
  if write:(out/n).write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
 return result

def check_temporal_sensitivity(out,rows):
 expected=[]
 for case in ('H1','H2'):
  sequence=[r for r in rows if r['case_id']==case and r['variant']=='baseline' and r['configuration_id'].endswith('__integrated')]
  for a,b in zip(sequence,sequence[1:]):
   expected.append(dict(reference_id=a['configuration_id'],alternative_id=b['configuration_id'],comparison_class='C',changed_question=True,same_absolute_horizon=False,event_schema_unchanged=True,analytical_version_unchanged=True,newly_retained_propositions=sorted(set(b['retained_proposition_ids'])-set(a['retained_proposition_ids'])),no_longer_retained_propositions=sorted(set(a['retained_proposition_ids'])-set(b['retained_proposition_ids'])),source_correction_observed=False,physical_evolution_evaluated=False,numerical_confidence_change=None,interpretation='Newly eligible documentary information and a changed absolute horizon; not fixed-question confidence accumulation or operational warning performance'))
 assert read(out/'temporal_comparisons.json')==expected,'Temporal interpretation differs'
 families=[]
 for prefix in ('H1_near','H2_post'):
  group=[r for r in rows if r['configuration_id']==prefix+'__integrated' or r['family_id']==prefix+'_interpretation_models']
  families.append(dict(family_id=prefix+'_interpretation_models',model_ids=[r['configuration_id'] for r in group],no_op_control_ids=[r['configuration_id'] for r in group if expected_role(r)=='no_op_control'],substantive_alternative_ids=[r['configuration_id'] for r in group if expected_role(r)=='substantive_alternative'],model_outcomes=[dict(configuration_id=r['configuration_id'],comparison_role=expected_role(r),conditions=r['model_conditions'],pathway_catalog=r['frame']['pathway_catalog'],source_policy=r['evidence_access_policy'],logical_status=r['logical']['status'],scientific_status=r['scientific_status'],retained_proposition_ids=r['retained_proposition_ids'],withholding_reasons=r['withholding_reasons']) for r in group],numerical_ranges=None,reason='No authorized historical numerical calibration; four named interpretation configurations across both families are no-op controls, not distinct interpretation alternatives'))
 assert read(out/'historical_sensitivity.json')==families,'Sensitivity reporting differs'

if __name__=='__main__':
 try:print(json.dumps(audit(sys.argv[1],write=True),indent=2))
 except (AssertionError,KeyError,ValueError,FileNotFoundError,TypeError) as exc:print('E5 AUDIT FAILED: '+str(exc));sys.exit(1)
