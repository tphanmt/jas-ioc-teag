"""Historical snapshot/qualification adapters. No historical numeric kernels.

The minimal extension represents uncomputed compatibility and attribution plus
nonexclusive purposes explicitly. E1 Boolean event operators are reused; no
synthetic interaction hours, distances or evidence grades enter historical runs.
"""
from datetime import datetime
from itertools import product
from collections import Counter
from copy import deepcopy
import hashlib,json
from pathlib import Path
from types import SimpleNamespace
from e1_reference.events import membership
from e3_reference.graph import Node,Edge,ProvenanceGraph,canonical

VARIABLES=('O_A','O_B','C_A','C_B','I_contact','K_A','K_B','actor_link','servicing_purpose','collection_purpose','uncharacterized_purpose')
STATES=tuple(product((False,True),repeat=len(VARIABLES)))
ROUTING={'P01':'I','P02':'O','P03':'I','P04':'C','P05':'I','P06':'O','P07':'C','P08':'context','P09':'identity','P10':'I','P11':'I','P12':'O','P13':'context','P14':'O','P15':'O','P16':'O'}
MECHANISM='deliberate degradation of target attitude-pointing performance through mechanical contact'
MODEL='historical_modal_completion_v1'
NUMERIC_REASON='No authorized historical observation-to-compatibility or cross-channel calibration model; no empirical TEAG bounds or surrogate vacuous field reported'
PHYSICAL_REASON='No qualified historically eligible target-relative state/uncertainty, technical effect envelope and common-pathway physical model'

def dt(s):return datetime.fromisoformat(s.replace('Z','+00:00'))
def eligible(s,cut,strict=False):
 if s['case_id']=='BOTH':return 'excluded_access_documentation'
 if s['case_id']!=cut['case_id']:return 'excluded_other_case'
 if s['historical_available_by'] is None:return 'unresolved_historical_availability'
 # The sealed corpus contains no independently timestamped historical captures.
 # A dated regulator notice is not an exception to this stricter requirement.
 if strict:return 'withheld_missing_independent_historical_capture'
 return 'eligible' if dt(s['historical_available_by'])<=dt(cut['cutoff']) else 'excluded_post_cutoff'

def configs(data):
 out=[]
 for cut in data['cutoffs']:
  for view,model,cls in [('integrated','joint','B'),('physical_only','joint','B'),('contextual_only','joint','B'),('logical_only','joint','B'),('integrated','flat','A'),('integrated','label','A')]:
   id=cut['cutoff_id']+'__'+(view if model=='joint' else model)
   out.append(dict(configuration_id=id,cutoff_id=cut['cutoff_id'],case_id=cut['case_id'],view=view,event_model=model,comparison_class=cls,reference_id=cut['cutoff_id']+'__integrated',family_id=None,strict_archive=False,remove_root=None,conditions={},coverage=['A','B'],assumption_note='Primary declared dated-document policy; no new scientific mapping',variant='baseline'))
 for cutid in ('H1_near','H2_post'):
  case=cutid[:2];root='root:ILSlaunch' if case=='H1' else 'root:ParlySpeech20180907'
  for tag,cls,change in [
   ('strict_archive','C',{'strict_archive':True}),
   ('remove_root','B',{'remove_root':root}),
   ('assertions_only','C',{}),
   ('actor_link_conditional','C',{'conditions':{'actor_link':True}}),
   ('witness_A_possible_conditional','C',{'conditions':{'K_A':True}}),
   ('witness_A_absent_conditional','C',{'conditions':{'K_A':False}}),
   ('A_catalog_only','C',{'coverage':['A']}),
   ('no_semantic_transfer','C',{})]:
   base=next(deepcopy(c) for c in out if c['configuration_id']==cutid+'__integrated')
   base.update(configuration_id=cutid+'__'+tag,comparison_class=cls,family_id=cutid+'_interpretation_models',variant=tag,assumption_note='Explicit alternative analytical condition, not established historical truth or new evidence');base.update(change);out.append(base)
 for c in out:
  if c['variant'] in ('assertions_only','no_semantic_transfer'):
   c['assumption_note']='No-op control: the integrated baseline already retains source assertions without semantic transfer; no distinct interpretation or new evidence is introduced'
 return out

def event(state,model='joint',coverage=('A','B')):
 oa,ob,ca,cb,intent,ka,kb,link,*purposes=state
 if model=='joint':oa=oa and ka;ob=ob and kb
 if 'B' not in coverage:ob=False
 h=SimpleNamespace(O_A=oa,O_B=ob,C_A=ca,C_B=cb,I=intent and link)
 return bool(membership(h,'flat' if model=='flat' else 'pathway_label',()))

def qualify(p,data):
 dim=ROUTING[p['proposition_id']]
 reasons={
 'G1':('provisional_source_grounding_checked','Original-language excerpt, source locator and reporting root retained; whole-version capture and independent review remain limited'),
 'G2':('not_authorized_for_horizon_transfer','Assertion scope is documented; no automatic transfer from historical/planned activity to target-specific future harmful-contact state'),
 'G3':('not_met_no_scoped_contradiction','The qualified source assertion does not establish a contradiction of any contact-threat completion'),
 'G4':('alternatives_retained','Concurrent purposes, uncertain actor control, technical limits, broad geometry and unmodeled implementations retained'),
 'G5':('dependence_and_coverage_limited','Shared root is preserved; distinct documents do not establish independent physical corroboration; missing evidence is not absence'),
 'G6':('withheld_no_validated_mapping','Codebook design rule is not a calibrated historical mapping or validated physical-effect implication'),
 'G7':('computational_contract_checked','Typed I/O, traceability, versioning and abstention are deterministic; semantic/expert validation is separate')}
 return dict(qualification_id='q:'+p['proposition_id'],proposition_id=p['proposition_id'],substantiation=p['substantiation'],substantiation_scope=p['qualification_scope'],use_disposition=p['inference_use'],proposed_IOC_destination=dim,mechanism=MECHANISM,actor=p['actor'],target=p['target'],temporal_scope=p['event_time'],codebook_rule_ids=p['codebook_rule_ids'],gates=[dict(gate_id=k,result=v[0],justification=v[1],procedure='source_grounded_research_assistant_review_v1',supporting_evidence_ids=p['evidence_ids'],reviewer_id=None,independent_scientific_review='pending') for k,v in reasons.items()],authorized_logical_constraint=False,authorized_numerical_mapping=False,contradicted_state_ids=[],compatibility_parameters=None,withholding_reason='Contextual/source-level claim retained; '+PHYSICAL_REASON if dim in ('O','C') else 'No source-to-actual-contact-purpose/actor inference or justified contradiction; retain attributed assertion',independent_adjudication='pending')

def graph(data,rows,qualifications):
 nodes={};edges=set()
 def n(i,k,a):nodes[i]=Node(i,k,canonical(a))
 def e(a,b,r):edges.add(Edge(a,b,r))
 n('model:'+MODEL,'analytical_model',{'version':MODEL,'calibration':'none'})
 registry=data['codebook_registry'];ruledefs={r['rule_id']:r for f in registry['families'] for r in f['rules']}
 for s in data['sources']:
  n(s['source_id'],'source_version',s);n(s['reporting_root_id'],'observation_root',{'id':s['reporting_root_id']})
 for a in data['atomic_evidence']:
  n(a['id_k'],'atomic_evidence',a);e(a['d_k'],a['id_k'],'source_record');e(a['r_k'],a['id_k'],'observation_origin')
 for p in data['propositions']:
  pid=p['proposition_id'];n(pid,'scoped_proposition',p)
  for eid in p['evidence_ids']:e(eid,pid,'source_grounded_interpretation')
  q=next(q for q in qualifications if q['proposition_id']==pid);n(q['qualification_id'],'qualification',q);e(pid,q['qualification_id'],'qualification_input');e('model:'+MODEL,q['qualification_id'],'processing_model')
  for rid in p['codebook_rule_ids']:n(rid,'inference_rule',ruledefs[rid]);e(rid,q['qualification_id'],'design_rule_review')
 for r in rows:
  aid=r['configuration_id'];n(aid,'assessment_output',{'frame':r['frame'],'scientific_status':r['scientific_status']})
  e('model:'+MODEL,aid,'assessment_model')
  for pid in r['retained_proposition_ids']:e('q:'+pid,aid,'retained_context_not_constraint')
 return ProvenanceGraph(MODEL,tuple(nodes.values()),tuple(edges)).record()

def run_assessment(c,data,qualifications):
 cut=next(x for x in data['cutoffs'] if x['cutoff_id']==c['cutoff_id']);case=next(x for x in data['cases'] if x['case_id']==c['case_id'])
 availability=[dict(source_id=s['source_id'],availability_bound=s['historical_available_by'],status=eligible(s,cut,c['strict_archive']),reason=s['historical_availability_status']) for s in data['sources']]
 source_ids=[x['source_id'] for x in availability if x['status']=='eligible']
 by_e={e['id_k']:e for e in data['atomic_evidence']}
 props=[p for p in data['propositions'] if any(by_e[e]['d_k'] in source_ids for e in p['evidence_ids'])]
 base_props=[p['proposition_id'] for p in props]
 if c['view']=='physical_only':props=[p for p in props if ROUTING[p['proposition_id']]=='O']
 if c['view']=='contextual_only':props=[p for p in props if ROUTING[p['proposition_id']]!='O']
 if c['view']=='logical_only':props=[]
 if c['remove_root']:props=[p for p in props if all(by_e[e]['r_k']!=c['remove_root'] for e in p['evidence_ids'])]
 ids=[p['proposition_id'] for p in props];executed=bool(source_ids) and cut['decision']!='not_eligible_for_reconstruction'
 survivors=[i for i,s in enumerate(STATES) if all(s[VARIABLES.index(k)]==v for k,v in c['conditions'].items())] if executed else None
 threat=[i for i,s in enumerate(STATES) if event(s,c['event_model'],c['coverage'])]
 relation=None if survivors is None else 'inconsistent_frame' if not survivors else 'excluded' if not set(survivors)&set(threat) else 'entailed' if set(survivors)<=set(threat) else 'unresolved'
 reasons=[NUMERIC_REASON,PHYSICAL_REASON,'Independent historical/multilingual and physical/technical adjudication pending']
 if not executed:reasons.insert(0,'No eligible case-specific historical evidence snapshot under this cutoff/policy; assessment not executed')
 roots=sorted({by_e[e]['r_k'] for p in props for e in p['evidence_ids']})
 outputcount=len(ids)+1 if executed else 0
 frame=dict(frame_id=c['configuration_id']+':frame',assessed_spacecraft=case['assessed_spacecraft'],target=case['target'],candidate_actors=case['candidate_actors'],actor_attribution='candidate roles retained; no forced event-specific command attribution',mechanism=MECHANISM,effect='attitude-pointing degradation',horizon_start=cut['horizon_start'],horizon_end=cut['horizon_end'],horizon_hours=24,pathway_catalog=c['coverage'],pathway_catalog_exhaustive=False,model_version=MODEL,evidence_cutoff=cut['cutoff'])
 alternatives=['compatible contact without harmful purpose','harmful purpose without physical Opportunity','harmful purpose and Opportunity without necessary Capability','Opportunity and Capability on incompatible pathways','unresolved controlling actor','concurrent servicing, collection and other purposes','unmodeled technical implementation']
 return dict(configuration_id=c['configuration_id'],case_id=c['case_id'],cutoff_id=c['cutoff_id'],reference_id=c['reference_id'],comparison_class=c['comparison_class'],family_id=c['family_id'],variant=c['variant'],frame=frame,model_conditions=c['conditions'],model_condition_status='explicit conditional alternatives; not source-established historical constraints',assumption_note=c['assumption_note'],evidence_access_policy='strict_independent_capture' if c['strict_archive'] else data['study_policy']['evidence_access_policy'],availability_ledger=availability,eligible_source_ids=source_ids,eligible_proposition_ids_before_view=base_props,retained_proposition_ids=ids,retained_evidence_ids=sorted({e for p in props for e in p['evidence_ids']}),retained_root_ids=roots,qualification_ids=['q:'+i for i in ids],authorized_constraint_ids=[],numerical_kernels=[],logical_exclusion_ledger=[],event=dict(predicate={'joint':'actor_link AND I_contact AND ((O_A AND C_A AND K_A) OR (O_B AND C_B AND K_B))','flat':'actor_link AND I_contact AND (O_A OR O_B) AND (C_A OR C_B)','label':'actor_link AND I_contact AND ((O_A AND C_A) OR (O_B AND C_B))'}[c['event_model']] if 'B' in c['coverage'] else 'actor_link AND I_contact AND O_A AND C_A AND K_A',representation=c['event_model'],variables=list(VARIABLES),domain_size=len(STATES),threat_completion_ids=threat,physical_witness_status='unresolved',witness_inputs=None,implementation='E1 flat/pathway-label Boolean operators on explicit joint compatibility flags; no fabricated physical witness'),logical=dict(status=relation,survivor_ids=survivors,survivor_count=None if survivors is None else len(survivors),threat_survives=None if survivors is None else bool(set(survivors)&set(threat)),non_threat_survives=None if survivors is None else bool(set(survivors)-set(threat)),interpretation='Finite propositional completions under declared assumptions, not physically validated trajectories or historical truth'),IOC=dict(Opportunity={'status':'unresolved','basis_proposition_ids':[p['proposition_id'] for p in props if ROUTING[p['proposition_id']]=='O'],'limitation':'Broad/reported geometry or past contact is not a qualified current-horizon reachability certificate'},Capability={'status':'unresolved_target_effect','basis_proposition_ids':[p['proposition_id'] for p in props if ROUTING[p['proposition_id']]=='C'],'limitation':'Technical and servicing functions do not establish target-specific harmful-contact effect production'},Intent={'status':'unresolved_contact_specific_purpose','basis_proposition_ids':[p['proposition_id'] for p in props if ROUTING[p['proposition_id']]=='I'],'limitation':'Declaration/allegation retained with source attribution; nonexclusive actual contact-purpose alternatives remain'}),numerical=dict(status='withheld_unauthorized_historical_calibration',raw_field=None,raw_peak=None,normalized_field=None,possibility=None,necessity=None,width=None,choquet=None,maximizing_witnesses=None,binding_constraints=None),qualitative_finding_ids=ids,qualitative_threat_ordering=None,highest_inferential_level='qualitative_source_context_and_conditional_logical_nonresolution' if executed and ids else 'conditional_logical_nonresolution' if executed else 'not_executed',execution_status='executed' if executed else 'not_executed_missing_snapshot',scientific_status='evidence_limited_pending_independent_adjudication' if executed else 'historical_reconstruction_not_evaluable',physical_model_status='missing_or_unvalidated',scientific_review_status='pending',mechanism_wide_threat_conclusion=None,withholding_reasons=reasons,alternatives=alternatives,metrics=dict(reported_conclusion_count=outputcount,source_conclusion_count=len(ids) if executed else 0,independently_adjudicated_conclusion_count=0,UIR=None,UIR_reason='No independent scientifically adjudicated supported-subset reference; not assigned zero',precision=None,recall=None,semantic_metric_reason='Independent proposition reference unavailable',provenance_outputs_requiring_lineage=outputcount,complete_required_lineage_outputs=outputcount,PC=1. if outputcount else None,PC_scope='Source/evidence/proposition/qualification/rule/model/output contract completeness; not source truth or physical validity'),verification_reference={'file':'independent_checks.json','configuration_id':c['configuration_id']})

def comparisons(rows):
 out=[];lookup={r['configuration_id']:r for r in rows}
 for r in rows:
  ref=lookup[r['reference_id']];a=set(r['event']['threat_completion_ids']);b=set(ref['event']['threat_completion_ids'])
  sameframe=all(r['frame'][k]==ref['frame'][k] for k in r['frame'] if k!='frame_id')
  out.append(dict(configuration_id=r['configuration_id'],reference_id=r['reference_id'],comparison_class=r['comparison_class'],same_event=a==b,same_frame=sameframe,extra_completion_ids=sorted(a-b),missing_completion_ids=sorted(b-a),event_symmetric_difference=len(a^b),removed_proposition_ids=sorted(set(ref['retained_proposition_ids'])-set(r['retained_proposition_ids'])),added_proposition_ids=sorted(set(r['retained_proposition_ids'])-set(ref['retained_proposition_ids'])),logical_relation_reference=ref['logical']['status'],logical_relation_alternative=r['logical']['status'],numerical_difference=None,numerical_comparison_status='not_authorized_no_historical_calibration',interpretation='Event-set discrepancy or conditional qualitative comparison only; not empirical accuracy or confidence gain'))
 return out
