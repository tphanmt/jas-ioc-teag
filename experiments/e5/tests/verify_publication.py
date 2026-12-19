"""Audit all journal table/figure CSV sources, not figure pixels or prose."""
import csv,json,sys
from pathlib import Path
from verify_exports import audit,load,expected_table

def check_csv(p,expected):
 with p.open(newline='') as f:
  rd=csv.DictReader(f);rows=list(rd);assert rd.fieldnames==list(expected[0]),str(p)+': headers'
 assert rows==[{k:'' if v is None else str(v) for k,v in r.items()} for r in expected],str(p)+': values/rows'

def verify(root):
 root=Path(root);audit(root);data=load();rows=json.loads((root/'configurations.json').read_text());main=[r for r in rows if r['variant']=='baseline' and r['configuration_id'].endswith('__integrated')];refs=json.loads((root/'retrospective_reference.json').read_text())
 check_csv(root/'journal_tables/main_assessments.csv',expected_table(main))
 check_csv(root/'journal_tables/qualified_evidence.csv',[dict(proposition_id=p['proposition_id'],source_id=next(e['d_k'] for e in data['atomic_evidence'] if e['id_k']==p['evidence_ids'][0]),semantic_type=p['semantic_type'],meaning=p['meaning'],substantiation=p['substantiation'],scope=p['qualification_scope'],review_status=p['scientific_review_status'],historical_IOC_constraint_authorized=p['historical_IOC_constraint_authorized']) for p in data['propositions']])
 # Dict key order in loaded JSON is alphabetical; table exporter uses same refs.
 check_csv(root/'journal_tables/retrospective.csv',refs)
 availability=[]
 for case in ('H1','H2'):
  for s in data['sources']:
   if s['case_id']!=case:continue
   for r in main:
    if r['case_id']!=case:continue
    a=next(a for a in r['availability_ledger'] if a['source_id']==s['source_id']);availability.append(dict(source_id=s['source_id'],cutoff_id=r['cutoff_id'],availability_status=a['status'],available_by=s['historical_available_by']))
 check_csv(root/'figures/01_historical_availability_data.csv',availability)
 check_csv(root/'figures/02_assessment_limits_data.csv',[dict(configuration_id=r['configuration_id'],retained_proposition_count=len(r['retained_proposition_ids']),logical_status=r['logical']['status'],execution_status=r['execution_status'],numerical_status=r['numerical']['status']) for r in main])
 check_csv(root/'figures/03_retrospective_limits_data.csv',[dict(provisional_state=s,count=sum(r['provisional_reference_state']==s for r in refs),independently_adjudicated_count=0) for s in ('supported','contradicted','unresolved','scope_mismatch','not_evaluable')])
 for name in ('01_historical_availability','02_assessment_limits','03_retrospective_limits'):
  for ext in ('pdf','svg','png'):assert (root/'figures'/(name+'.'+ext)).stat().st_size>1000
 return {'status':'passed_source_data_contract','journal_csvs':3,'figure_source_csvs':3,'rendered_pixels_and_scientific_prose':'not independently certified'}
if __name__=='__main__':
 try:print(json.dumps(verify(sys.argv[1]),indent=2))
 except (AssertionError,KeyError,ValueError,FileNotFoundError,TypeError) as exc:print('PUBLICATION AUDIT FAILED: '+str(exc));sys.exit(1)
