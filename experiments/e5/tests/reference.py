"""Independent fixed historical-contract audit, no E1–E5 production imports.

Source interpretations are sealed provisional research inputs, NOT independently
scientifically adjudicated ground truth. Temporal sets use lexical canonical UTC
bounds; predicates use bit arithmetic, independent of primary E1 Boolean calls.
"""
import json,hashlib
from pathlib import Path
VARS=('O_A','O_B','C_A','C_B','I_contact','K_A','K_B','actor_link','servicing_purpose','collection_purpose','uncharacterized_purpose')
ROUTE={'P01':'I','P02':'O','P03':'I','P04':'C','P05':'I','P06':'O','P07':'C','P08':'context','P09':'identity','P10':'I','P11':'I','P12':'O','P13':'context','P14':'O','P15':'O','P16':'O'}
STATES=[[bool((n>>(10-j))&1) for j in range(11)] for n in range(2048)]

def read(p):return json.loads(p.read_text())
def hash_json(v):return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).hexdigest()
def predicate(s,model,catalog):
 oa,ob,ca,cb,intent,ka,kb,link,*purposes=s
 if model=='flat':return link and intent and (oa or ob) and (ca or cb)
 a=oa and ca and (model=='label' or ka)
 b=ob and cb and (model=='label' or kb) and 'B' in catalog
 return bool(link and intent and (a or b))

def source_status(s,cut,strict):
 if s['case_id']=='BOTH':return 'excluded_access_documentation'
 if s['case_id']!=cut['case_id']:return 'excluded_other_case'
 if s['historical_available_by'] is None:return 'unresolved_historical_availability'
 # Independent review of the sealed input packet found zero historical captures,
 # including for the regulator record. No source identity grants an exemption.
 if strict:return 'withheld_missing_independent_historical_capture'
 return 'excluded_post_cutoff' if s['historical_available_by']>cut['cutoff'] else 'eligible'

def expected_configurations(data):
 configs=[]
 for cut in data['cutoffs']:
  for tag,view,model,cls in [('integrated','integrated','joint','B'),('physical_only','physical_only','joint','B'),('contextual_only','contextual_only','joint','B'),('logical_only','logical_only','joint','B'),('flat','integrated','flat','A'),('label','integrated','label','A')]:
   configs.append(dict(configuration_id=cut['cutoff_id']+'__'+tag,cutoff_id=cut['cutoff_id'],case_id=cut['case_id'],view=view,event_model=model,comparison_class=cls,reference_id=cut['cutoff_id']+'__integrated',family_id=None,strict_archive=False,remove_root=None,conditions={},coverage=['A','B'],assumption_note='Primary declared dated-document policy; no new scientific mapping',variant='baseline'))
 for name in ('H1_near','H2_post'):
  for tag,cls,changes in [('strict_archive','C',{'strict_archive':True}),('remove_root','B',{'remove_root':'root:ILSlaunch' if name=='H1_near' else 'root:ParlySpeech20180907'}),('assertions_only','C',{}),('actor_link_conditional','C',{'conditions':{'actor_link':True}}),('witness_A_possible_conditional','C',{'conditions':{'K_A':True}}),('witness_A_absent_conditional','C',{'conditions':{'K_A':False}}),('A_catalog_only','C',{'coverage':['A']}),('no_semantic_transfer','C',{})]:
   c=dict(next(x for x in configs if x['configuration_id']==name+'__integrated'));c.update(configuration_id=name+'__'+tag,comparison_class=cls,family_id=name+'_interpretation_models',variant=tag,assumption_note='Explicit alternative analytical condition, not established historical truth or new evidence');c.update(changes);configs.append(c)
 for c in configs:
  if c['variant'] in ('assertions_only','no_semantic_transfer'):
   c['assumption_note']='No-op control: the integrated baseline already retains source assertions without semantic transfer; no distinct interpretation or new evidence is introduced'
 return configs

def row_reference(c,data):
 cut=next(x for x in data['cutoffs'] if x['cutoff_id']==c['cutoff_id'])
 availability=[dict(source_id=s['source_id'],availability_bound=s['historical_available_by'],status=source_status(s,cut,c['strict_archive']),reason=s['historical_availability_status']) for s in data['sources']]
 sources=[s['source_id'] for s in availability if s['status']=='eligible'];atomic={e['id_k']:e for e in data['atomic_evidence']}
 selected=[p for p in data['propositions'] if atomic[p['evidence_ids'][0]]['d_k'] in sources];before=[p['proposition_id'] for p in selected]
 if c['view']=='logical_only':selected=[]
 elif c['view']=='physical_only':selected=[p for p in selected if ROUTE[p['proposition_id']]=='O']
 elif c['view']=='contextual_only':selected=[p for p in selected if ROUTE[p['proposition_id']]!='O']
 if c['remove_root']:selected=[p for p in selected if atomic[p['evidence_ids'][0]]['r_k']!=c['remove_root']]
 ids=[p['proposition_id'] for p in selected];executed=bool(sources) and cut['decision']!='not_eligible_for_reconstruction'
 survivor=[n for n,s in enumerate(STATES) if all(s[VARS.index(k)]==v for k,v in c['conditions'].items())] if executed else None
 event=[n for n,s in enumerate(STATES) if predicate(s,c['event_model'],c['coverage'])]
 relation=None if survivor is None else 'inconsistent_frame' if not survivor else 'excluded' if not set(survivor)&set(event) else 'entailed' if not set(survivor)-set(event) else 'unresolved'
 return dict(availability_ledger=availability,eligible_source_ids=sources,eligible_proposition_ids_before_view=before,retained_proposition_ids=ids,retained_evidence_ids=sorted({e for p in selected for e in p['evidence_ids']}),retained_root_ids=sorted({atomic[e]['r_k'] for p in selected for e in p['evidence_ids']}),survivor=survivor,event=event,relation=relation,executed=executed,conclusions=len(ids)+1 if executed else 0)
