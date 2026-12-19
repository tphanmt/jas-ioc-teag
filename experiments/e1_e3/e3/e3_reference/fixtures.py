"""Stipulated controlled E3 evidence/authorization fixtures, not truth inference."""
from copy import deepcopy

FRAME={'id':'E1-fixed-frame','definition_version':'E1-1.0.0','actor':'synthetic-actor','spacecraft':'synthetic-spacecraft',
 'target':'synthetic-target','mechanism':'contact-based interference',
 'adverse_effect':'deliberate degradation of target attitude-pointing performance through mechanical contact',
 'absolute_interval_hours':[0,24],'pathways':['A:direct body-interface contact','B:appendage capture/manipulation'],
 'witness_fixture':'K1','event':'I AND ((O_A AND C_A) OR (O_B AND C_B))'}


def new_case(identifier,description):
    return {'id':identifier,'description':description,'frame':deepcopy(FRAME),'sources':[],'roots':[],'evidence':[],
        'models':[{'id':'model:v1','version':'v1','meaning':'fixed synthetic analytical model'},
                  {'id':'model:v2','version':'v2','meaning':'revised synthetic analytical model'}],
        'rules':[],'assumptions':[{'id':'assumption:synthetic','meaning':'Synthetic qualification and compatibility grades; no empirical calibration'}],
        'propositions':[],'products':[],'dependencies':[],'constraints':[],'ingestions':[],'steps':[],
        'scientific_assumptions':['Fixed absolute assessment scope [0,24] across cutoffs','K1 compatibility stipulated',
            'Authorization decisions are synthetic fixture inputs, not machine-inferred truth',
            'Distinct roots alone do not establish independence of data generation, calibration or models']}


def source(c,name,published=4,acquired=5,processed=6,supersedes=()):
    sid='source:'+name
    if sid not in {s['id'] for s in c['sources']}:
        c['sources'].append({'id':sid,'document_id':name.split(':v')[0],'version':name.split(':')[-1],
            'published':published,'acquired':acquired,'retrieved':acquired,'processed':processed,'supersedes':list(supersedes),
            'access_conditions':'synthetic publicly accessible record; analyst-specific acquisition retained'})
    return sid


def observation(c,name,document=None,root=None,published=4,acquired=5,processed=6,event=2,assertion=None,supersedes=()):
    sid=source(c,document or name+':v1',published,acquired,processed,supersedes)
    rid='root:'+(root or name)
    if rid not in {r['id'] for r in c['roots']}:
        c['roots'].append({'id':rid,'kind':'observation_or_reporting_act','origin':'stipulated synthetic origin',
                          'independence':'not_inferred_from_identifier'})
    eid='evidence:'+name
    record={'id_k':eid,'d_k':sid,'r_k':rid,'t_event':[event,event], 't_available':published,
        'mu_k':['assertion' if assertion else 'synthetic_observation','nominal'],
        'y_k':assertion or ('Synthetic observation '+name),'ell_k':['preserved source span','stipulated interpretation'],
        'b_k':['orbital_conditions' if name.startswith('O') else 'synthetic_reference'],
        'P_k':[],'A_k':['No empirical observation model','Alternative interpretations retained unless expressly authorized']}
    c['evidence'].append(record);c['ingestions'].append(eid)
    return eid


def constraint(c,name,evidence,variable=None,favored=True,q=.2,operation='graded',qualification='authorized',
               rule=None,reason='Stipulated synthetic inference authorization',products=(),joint=False):
    cid='constraint:'+name;pid='proposition:'+name;rid=rule or 'rule:'+name+':v1'
    if rid not in {r['id'] for r in c['rules']}:
        c['rules'].append({'id':rid,'version':rid.split(':')[-1],'authorized':qualification=='authorized','reason':reason})
    target=('declared_cooperative_objective' if name=='declared_cooperation' else 'limited_maneuvering_function') if operation=='qualitative' else ('joint_OC' if joint else variable)
    c['propositions'].append({'id':pid,'target':target,'scope':deepcopy(FRAME),'semantics':'source_assertion' if name=='declared_cooperation' else 'scoped_world_proposition'})
    spec=None if operation=='qualitative' else ({'type':'joint_OC'} if joint else {'type':'assignment','variable':variable,'favored':favored,'q':q})
    c['constraints'].append({'id':cid,'target':pid,'operation':operation,'qualification':qualification,'reason':reason,
        'kernel':spec,'frame_id':FRAME['id'],'absolute_scope':[0,24],'assumptions':['assumption:synthetic'],
        'dependencies':[],'routes':[{'id':'route:'+name+':1','evidence':list(evidence),'rule':rid,'products':list(products)}]})
    for e in c['evidence']:
        if e['id_k'] in evidence:e['P_k'].append(pid)
    return cid


def alternative(c,cid,evidence,products=()):
    item=next(x for x in c['constraints'] if x['id']==cid)
    item['routes'].append({'id':'route:'+cid.split(':',1)[1]+':'+str(len(item['routes'])+1),
        'evidence':list(evidence),'rule':item['routes'][0]['rule'],'products':list(products)})
    for e in c['evidence']:
        if e['id_k'] in evidence:e['P_k'].append(item['target'])


def step(c,label,**overrides):
    entry={'id':c['id']+':'+label,'analytical_version':'v1','model_id':'model:v1','cutoff':17,
        'access_policy':'public','generated_at':30,'record_kind':'controlled_assessment','comparison_kind':'initial',
        'reason':'Stipulated controlled assessment','changed_upstream':[],'withdraw_roots':[],'withdraw_evidence':[],
        'withdraw_sources':[],'revoke_rules':[],'revoke_constraints':[],'force_constraints':[],
        'rule_replacements':{},'withhold_numerical':False,'apply_supersession':True}
    entry.update(overrides);c['steps'].append(entry)
    return entry


def simple_A(identifier):
    c=new_case(identifier,'Compatible synthetic IOC with versioned revisions')
    for var in ('O_A','C_A','I'):
        e=observation(c,var);constraint(c,var,[e],var)
    return c


def limited_shared(identifier):
    c=new_case(identifier,'One maneuver observation; two qualified inference routes')
    e=observation(c,'maneuver')
    constraint(c,'O',[e],'O_A')
    constraint(c,'limited_C',[e],operation='qualitative',reason='Demonstrated maneuver function only; does not establish complete C_A')
    step(c,'qualified')
    return c


def unsupported(identifier):
    c=new_case(identifier,'D5 physical access does not establish contact-effect Capability')
    for var,value in [('I',True),('O_B',False),('C_B',False)]:
        e=observation(c,'premise_'+var);constraint(c,'hard_'+var,[e],var,value,0,'hard')
    e=observation(c,'O_A',published=10,acquired=10,processed=11,event=8)
    constraint(c,'O_A',[e],'O_A')
    constraint(c,'unsupported_C',[e],'C_A',qualification='withheld',rule='rule:bad:v1',
        reason='Physical access alone does not establish contact-effect Capability')
    return c


def cases():
    items=[]
    c=new_case('P1','Repeated ingestion of one atomic record')
    e=observation(c,'O');constraint(c,'O',[e],'O_A');c['ingestions']=[e,e,e]
    step(c,'duplicates');items.append(c)
    c=new_case('P2','Three publications repeat one announcement')
    es=[observation(c,'report'+str(i),document='publication'+str(i)+':v1',root='announcement',assertion='Same operator announcement') for i in range(1,4)]
    cid=constraint(c,'O',[es[0]],'O_A')
    for e in es[1:]:alternative(c,cid,[e])
    step(c,'repeated_reporting');items.append(c)
    c=new_case('P3','One document contains two distinct original observations')
    for name,var in [('observation_one','O_A'),('observation_two','C_A')]:
        e=observation(c,name,document='one_document:v1');constraint(c,name,[e],var)
    step(c,'two_origins');items.append(c)
    items.append(limited_shared('P4'))
    c=new_case('P5','Two physical findings share an orbital-state solution')
    e1=observation(c,'O_one');e2=observation(c,'O_two')
    c['products'].append({'id':'product:state_solution','inputs':[e1,e2],'model':'model:v1','version':'state-v1'})
    constraint(c,'O_one',[e1],'O_A',products=['product:state_solution'])
    constraint(c,'O_two',[e2],'O_B',products=['product:state_solution'])
    step(c,'shared_solution');items.append(c)
    for name in ('P6','D7'):
        c=new_case(name,'Reports with unresolved origins; joint numerical qualification withheld')
        es=[observation(c,'report'+str(i),assertion='Unresolved-origin report '+str(i)) for i in (1,2)]
        for root in c['roots']:
            root.update(kind='unresolved_reporting_origin',origin='Unresolved origin; identifier is not proof of an independent observation')
        c['dependencies']=[{'id':'dependency:unknown','left':'root:report1','right':'root:report2',
            'status':'unresolved','reason':'Relationship unknown; no independence inferred; numerical joint representation not authorized'}]
        for i,e in enumerate(es,1):
            constraint(c,'report'+str(i),[e],'O_A',qualification='withheld',reason='Unresolved joint qualification')
            c['constraints'][-1]['dependencies']=['dependency:unknown']
        step(c,'unresolved',withhold_numerical=True);items.append(c)
    c=new_case('ASSERT','Authenticated assertion is not verified exclusive actual Intent')
    e=observation(c,'statement',assertion='Authenticated operator declaration of a cooperative objective')
    constraint(c,'declared_cooperation',[e],operation='qualitative',reason='Authenticated declaration exists; completeness and truth not established')
    constraint(c,'actual_nonharmful_intent',[e],'I',False,qualification='withheld',reason='Declaration does not establish truthful, complete or exclusive actual purpose')
    step(c,'assertion_semantics');items.append(c)
    c=new_case('D1','Exact duplicate object is one evidentiary act')
    e=observation(c,'O');constraint(c,'O',[e],'O_A');c['ingestions']=[e,e,e]
    step(c,'first',ingestion_limit=1)
    step(c,'repeated',ingestion_limit=3,comparison_kind='duplicate_ingestion',reason='Same atomic object resubmitted')
    items.append(c)
    c=deepcopy(next(x for x in items if x['id']=='P2'));c['id']='D2';c['steps']=[];step(c,'repeated');items.append(c)
    c=new_case('D3','Separate stipulated observation-generation acts with identical kernels')
    for i in (1,2):
        e=observation(c,'O'+str(i));constraint(c,'O'+str(i),[e],'O_A')
    c['dependencies']=[{'id':'dependency:separate_generation','left':'root:O1','right':'root:O2',
        'status':'distinct_generation_stipulated','reason':'Synthetic generators stipulated separate; shared analytical/calibration assumptions remain'}]
    step(c,'one',ingestion_limit=1);step(c,'both',comparison_kind='new_evidence',reason='Separate observation, same numerical kernel');items.append(c)
    items.append(limited_shared('D4'))
    c=unsupported('D5');step(c,'initial',cutoff=8)
    step(c,'authorized_only',cutoff=12,comparison_kind='new_evidence')
    step(c,'invalid_capability',cutoff=12,record_kind='defective_negative_control',force_constraints=['constraint:unsupported_C'],comparison_kind='invalid_authorization',reason='Intentionally accept unsupported inference')
    items.append(c)
    c=new_case('D6','Conflicting distinct observations retained')
    for name,value in [('positive',True),('negative',False)]:
        e=observation(c,name);constraint(c,name,[e],'O_A',value)
    step(c,'conflict');items.append(c)
    c=new_case('D8','Authorized genuinely joint Opportunity-Capability kernel')
    e=observation(c,'joint');constraint(c,'joint',[e],joint=True)
    step(c,'joint_relation');items.append(c)
    c=simple_A('R1');step(c,'original')
    step(c,'withdraw_C',withdraw_evidence=['evidence:C_A'],changed_upstream=['evidence:C_A'],comparison_kind='evidence_withdrawal',reason='Stipulated withdrawal of Capability observation')
    items.append(c)
    for identifier,alt in [('R2',False),('R2_ALT',True)]:
        c=new_case(identifier,'Shared-root withdrawal; alternative derivations reevaluated')
        e=observation(c,'shared',assertion='Synthetic combined observation expressly qualified for access and complete contact-effect functionality')
        c['scientific_assumptions'].append('R2 shared observation has two explicitly stipulated complete authorizations; unlike D4 this is not maneuver-only evidence')
        o=constraint(c,'O',[e],'O_A');constraint(c,'C',[e],'C_A')
        e=observation(c,'I');constraint(c,'I',[e],'I')
        if alt:
            e=observation(c,'O_alternative');alternative(c,o,[e])
        step(c,'original')
        step(c,'withdraw_shared',withdraw_roots=['root:shared'],changed_upstream=['root:shared'],comparison_kind='root_withdrawal',reason='Shared root withdrawn; all descendants reconsidered')
        items.append(c)
    c=simple_A('R3')
    # The correction is an explicit source-version relation, not a newest-report rule.
    e=observation(c,'I_corrected',document='I:v2',root='I_correction',published=18,acquired=18,processed=19,event=2,
        supersedes=['source:I:v1'],assertion='Explicit correction: non-harmful Intent favored')
    constraint(c,'I_corrected',[e],'I',False)
    step(c,'original',cutoff=17)
    step(c,'corrected',cutoff=20,changed_upstream=['source:I:v1'],comparison_kind='source_correction',reason='Explicit correction supersedes prior Intent assertion')
    step(c,'invalid_concurrent',cutoff=20,apply_supersession=False,record_kind='defective_negative_control',comparison_kind='invalid_source_versioning',reason='Intentionally retain superseded assertion')
    items.append(c)
    c=new_case('R4','Withdrawal of a stipulated hard exclusion restores support')
    e=observation(c,'I');constraint(c,'I',[e],'I',False,0,'hard')
    step(c,'hard_restriction')
    step(c,'withdrawn',withdraw_evidence=['evidence:I'],changed_upstream=['evidence:I'],comparison_kind='hard_restriction_withdrawal',reason='Stipulated hard restriction withdrawn')
    items.append(c)
    c=unsupported('R5')
    step(c,'invalid_rule',cutoff=12,record_kind='defective_negative_control',force_constraints=['constraint:unsupported_C'])
    step(c,'rule_revoked',cutoff=12,revoke_rules=['rule:bad:v1'],changed_upstream=['rule:bad:v1'],comparison_kind='rule_revision',reason='Revoke unsupported inference; source and Opportunity route unchanged')
    items.append(c)
    c=simple_A('R6')
    e=next(e for e in c['evidence'] if e['id_k']=='evidence:I');e['t_event']=[8,8];e['t_available']=14
    s=next(s for s in c['sources'] if s['id']=='source:I:v1');s.update(published=14,acquired=16,retrieved=16,processed=16.5)
    for cutoff in (12,15,17):
        for policy in ('public','acquired'):
            step(c,policy+str(cutoff),cutoff=cutoff,access_policy=policy,record_kind='retrospective_public_reconstruction' if policy=='public' else 'actual_acquisition_reconstruction',
                comparison_kind='information_cutoff_comparison',reason='Fixed absolute horizon; only information eligibility changes')
    step(c,'processed16',cutoff=16,access_policy='processed',record_kind='actual_processing_reconstruction',reason='Acquired at 16 but not processed until 16.5')
    items.append(c)
    c=simple_A('R6_RETRO')
    e=next(e for e in c['evidence'] if e['id_k']=='evidence:I');e['t_available']=10;e['t_event']=[8,8]
    s=next(s for s in c['sources'] if s['id']=='source:I:v1');s.update(published=10,acquired=20,retrieved=20,processed=21)
    step(c,'public12',cutoff=12,record_kind='retrospective_public_reconstruction',reason='Later researcher discovery of demonstrably pre-cutoff public source')
    step(c,'acquired12',cutoff=12,access_policy='acquired',record_kind='actual_acquisition_reconstruction',reason='Historical analyst had not acquired source')
    items.append(c)
    c=unsupported('R7')
    c['rules'].append({'id':'rule:corrected:v2','version':'v2','authorized':False,'reason':'Corrected rule withholds unsupported Capability'})
    step(c,'historical_v1',cutoff=12,generated_at=12,record_kind='defective_negative_control',force_constraints=['constraint:unsupported_C'],reason='Preserved synthetic legacy-v1 invalid treatment')
    step(c,'retrospective_v2',cutoff=12,analytical_version='v2',model_id='model:v2',record_kind='retrospective_model_reanalysis',
        rule_replacements={'route:unsupported_C:1':'rule:corrected:v2'},changed_upstream=['rule:bad:v1','model:v1'],
        comparison_kind='changed_model_reanalysis',reason='Same historical evidence; later analytical model and inference-rule correction')
    items.append(c)
    c=new_case('R8','Conflict-resolution replay changes raw consistency but not event bounds')
    for name,value in [('positive',True),('negative',False)]:
        e=observation(c,name);constraint(c,name,[e],'O_A',value)
    step(c,'conflict')
    step(c,'withdraw_negative',withdraw_evidence=['evidence:negative'],changed_upstream=['evidence:negative'],comparison_kind='conflict_resolution_replay',reason='Remove one conflicting observation without selecting a winner automatically')
    items.append(c)
    return items
