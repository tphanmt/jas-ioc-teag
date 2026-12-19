"""Historical negative controls are altered analyses, not historical records."""
import json,hashlib,shutil
import pytest
from verify_exports import audit
CASES=['post_cutoff_inclusion','assertion_to_world','plan_to_performance','duplicated_independent_root','collection_to_contact_intent','missing_technical_to_absence','proximity_to_contact','later_orbit_substitution','changed_horizon_as_fixed','unknown_witness_impossible','unauthorized_grade','withheld_zero','missing_source_ledger','bad_reference','bad_status','unsupported_narrative','unsupported_csv','missing_csv','wrong_survivor','wrong_predicate','bad_qualification_gate','fabricated_reviewer','fabricated_precision','fake_UIR_zero','fake_PC','bad_graph_edge','missing_exclusion_key','missing_withholding','misreported_not_executed','misreported_failed','misreported_incomplete','fabricated_numerical_envelope','bad_review_packet','corrupted_original_span']
@pytest.mark.parametrize('mutation',CASES)
def test_material_corruption_rejected(mutation,bundle,tmp_path):
 out=tmp_path/'changed';shutil.copytree(bundle,out)
 def load(n):return json.loads((out/n).read_text())
 def save(n,x):(out/n).write_text(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n')
 rows=load('configurations.json');r={x['configuration_id']:x for x in rows};a=r['H1_near__integrated'];b=r['H2_post__integrated']
 if mutation=='post_cutoff_inclusion':a['eligible_source_ids'].append('S11')
 if mutation=='collection_to_contact_intent':b['IOC']['Intent']['status']='supported_harmful_contact'
 if mutation=='missing_technical_to_absence':b['IOC']['Capability']['status']='proved_absent'
 if mutation=='proximity_to_contact':b['IOC']['Opportunity']['status']='established'
 if mutation=='unknown_witness_impossible':a['event']['physical_witness_status']='impossible'
 if mutation=='unauthorized_grade':a['numerical_kernels']=[{'q':.2,'source':'S03'}]
 if mutation=='withheld_zero':a['numerical']['possibility']=0
 if mutation=='missing_source_ledger':a['availability_ledger']=[]
 if mutation=='bad_status':a['scientific_status']='fully_empirically_validated'
 if mutation=='wrong_survivor':a['logical']['survivor_ids'].pop()
 if mutation=='wrong_predicate':a['event']['predicate']='I_contact'
 if mutation=='fake_UIR_zero':a['metrics']['UIR']=0
 if mutation=='fake_PC':a['metrics']['PC']=0
 if mutation=='fabricated_precision':a['metrics']['precision']=1
 if mutation=='missing_exclusion_key':del a['logical_exclusion_ledger']
 if mutation=='missing_withholding':a['withholding_reasons']=[]
 if mutation=='misreported_not_executed':r['H2_2017__integrated']['execution_status']='executed'
 save('configurations.json',rows)
 if mutation in ('assertion_to_world','plan_to_performance','duplicated_independent_root','later_orbit_substitution','bad_graph_edge'):
  g=load('provenance_graph.json')
  if mutation=='bad_graph_edge':g['edges'].pop()
  else:
   id='P10' if mutation=='assertion_to_world' else 'P03' if mutation=='plan_to_performance' else 'S09' if mutation=='duplicated_independent_root' else 'S12'
   n=next(n for n in g['nodes'] if n['id']==id)
   if mutation=='assertion_to_world':n['attributes']['semantic_type']='observed_condition'
   if mutation=='plan_to_performance':n['attributes']['activity_status']='performed'
   if mutation=='duplicated_independent_root':n['attributes']['reporting_root_id']='invented_independent'
   if mutation=='later_orbit_substitution':n['attributes']['historical_available_by']='2017-01-01T00:00:00Z'
  save('provenance_graph.json',g)
 if mutation=='changed_horizon_as_fixed':
  x=load('temporal_comparisons.json');x[0]['changed_question']=False;x[0]['comparison_class']='B';save('temporal_comparisons.json',x)
 if mutation=='bad_reference':
  x=load('retrospective_reference.json');x[1]['provisional_reference_state']='supported';save('retrospective_reference.json',x)
 if mutation in ('bad_qualification_gate','fabricated_reviewer'):
  x=load('qualifications.json')
  if mutation=='bad_qualification_gate':x[0]['gates'][5]['result']='authorized'
  else:x[0]['gates'][0]['reviewer_id']='invented_expert'
  save('qualifications.json',x)
 if mutation=='bad_review_packet':
  x=load('review_packets.json');x[0]['review_status']='expert_approved';save('review_packets.json',x)
 if mutation in ('misreported_failed','misreported_incomplete'):
  x=load('status_ledger.json');x['failed_computation' if mutation=='misreported_failed' else 'computationally_incomplete']=1;save('status_ledger.json',x)
 if mutation=='fabricated_numerical_envelope':
  x=load('historical_sensitivity.json');x[0]['numerical_ranges']={'width':[.2,1]};save('historical_sensitivity.json',x)
 if mutation=='unsupported_narrative':
  p=out/'assessment_summaries.md';p.write_text(p.read_text()+'\nMEV-1 was conclusively benign and Luch hostile.\n')
 if mutation=='unsupported_csv':
  p=out/'assessment_summary.csv';p.write_text(p.read_text().replace('evidence_limited_pending_independent_adjudication','validated_hostile'))
 if mutation=='missing_csv':(out/'assessment_summary.csv').unlink()
 if mutation=='corrupted_original_span':
  g=load('provenance_graph.json');next(n for n in g['nodes'] if n['id']=='e:P10')['attributes']['y_k']['original_passage_file']='invented.txt';save('provenance_graph.json',g)
 m=load('manifest.json')
 for n in m['artifact_sha256']:
  if (out/n).exists():m['artifact_sha256'][n]=hashlib.sha256((out/n).read_bytes()).hexdigest()
 save('manifest.json',m)
 with pytest.raises((AssertionError,KeyError,ValueError,FileNotFoundError,TypeError)):audit(out)
