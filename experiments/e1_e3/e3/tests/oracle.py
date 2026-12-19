"""Independent E3 reference: no imports of primary E1/E2/E3 code.

Queries use fixed-point transitive closure rather than the primary graph walk.
Fields use exact fractions; surprisal diagnostics use Decimal logarithms.
"""
from fractions import Fraction as F
from decimal import Decimal as D,localcontext
from functools import lru_cache
import hashlib
import json

T=frozenset((11,15,21,23,27,29,31))
BITS=[tuple(int(x) for x in f'{i:05b}') for i in range(32)]
VARS=('O_A','O_B','C_A','C_B','I')


def canonical(value):return json.dumps(value,sort_keys=True,separators=(',',':'),allow_nan=False)


def values(c):
    spec=c['kernel']
    if spec['type']=='joint_OC':return [F(1,5) if b[0] and not b[2] else F(1) for b in BITS]
    index=VARS.index(spec['variable']);q=F(str(spec['q']))
    return [F(1) if bool(b[index])==spec['favored'] else q for b in BITS]


def decimal(f):return D(f.numerator)/D(f.denominator)


def info(prior,kernel,cid,hard):
    if hard:return {'constraint_id':cid,'aggregate_surprisal':None,'information_content':None,
                    'reason':'Hard support restriction; positive-kernel information functional not applied'}
    peak=max(prior)
    if peak==0:return {'constraint_id':cid,'aggregate_surprisal':None,'information_content':None,'reason':'Prior normalized capacity unavailable at K=0'}
    with localcontext() as ctx:
        ctx.prec=80
        psi=[-decimal(v).ln() for v in kernel]
        order=sorted(range(32),key=lambda i:psi[i]);result=D(0)
        # Sorted state-value / capacity-increment form, not the primary level sum.
        for j,i in enumerate(order):
            a=max((prior[n]/peak for n in order[j:]),default=F(0))
            b=max((prior[n]/peak for n in order[j+1:]),default=F(0))
            result+=psi[i]*decimal(a-b)
        return {'constraint_id':cid,'aggregate_surprisal':result,'information_content':1-(-result).exp(),'reason':None}


def mathematics(case,step,decisions):
    chosen=[c for c in case['constraints'] if decisions[c['id']]['numerical']]
    if step['withhold_numerical']:
        return {'status':'withheld_dependency','raw':None,'raw_peak':None,'normalized':None,'event':None,
            'choquet_indicator':None,'certificates':None,'binding_constraints':None,'exclusion_ledger':[],
            'information_diagnostics':None,'conflict_ledger':None,
            'withholding_reasons':['Unresolved source dependence: no unique authorized joint compatibility representation']}
    raw=[F(1)]*32;diagnostics=[];excluded=[]
    for c in chosen:
        field=values(c);old=raw[:]
        diagnostics.append(info(raw,field,c['id'],c['operation']=='hard'))
        raw=[min(a,b) for a,b in zip(raw,field)]
        if c['operation']=='hard':excluded.append({'evidence_id':c['id'],
            'excluded_ids':[i for i,v in enumerate(field) if v==0],
            'newly_excluded_ids':[i for i,v in enumerate(field) if v==0 and old[i]>0],
            'authorization':'Stipulated synthetic exact restriction; no empirical exclusion rule'})
    peak=max(raw);normalized=None if peak==0 else [v/peak for v in raw]
    status='consistent' if peak==1 else ('partial_conflict' if peak>0 else 'total_contradiction')
    p=max((normalized[i] for i in T),default=F(0)) if peak else None
    n=1-max((normalized[i] for i in range(32) if i not in T),default=F(0)) if peak else None
    cert={}
    for key,event in [('threat',T),('non_threat',set(range(32))-T)]:
        top=max(raw[i] for i in event)
        cert[key]={'raw_maximum':top,'state_ids':sorted(i for i in event if raw[i]==top)}
    return {'status':status,'raw':raw,'raw_peak':peak,'normalized':normalized,
        'event':None if not peak else {'possibility':p,'necessity':n,'width':p-n},
        'choquet_indicator':None if not peak else {'lower':n,'upper':p,'gap':p-n,
            'thresholds':[{'threshold':F(1),'increment':F(1),'state_ids':sorted(T),'necessity':n,'possibility':p}]},
        'certificates':None if not peak else cert,
        'binding_constraints':[{'state_id':i,'constraint_ids':[c['id'] for c in chosen if values(c)[i]==raw[i]]} for i in range(32)],
        'exclusion_ledger':excluded,'information_diagnostics':diagnostics,
        'conflict_ledger':{'raw_peak':peak,'status':status,'retained_constraint_ids':[c['id'] for c in chosen],
            'interpretation':'Raw incompatibility does not identify which source or rule is wrong' if peak<1 else 'No subnormal raw conflict',
            'automatic_source_deletion':False},
        'withholding_reasons':[] if peak else ['K=0: normalized possibility, necessity, width and posterior Choquet integrals undefined']}


def qualification(case,step):
    attempts=case['ingestions'][:step.get('ingestion_limit',len(case['ingestions']))]
    observations={e['id_k']:e for e in case['evidence']}
    ingestion=[{'attempt':i+1,'evidence_id':eid,'root_id':observations[eid]['r_k'],
        'new_atomic_record':eid not in attempts[:i],
        'new_evidentiary_root':all(observations[other]['r_k']!=observations[eid]['r_k'] for other in attempts[:i]),
        'reason':'duplicate_atomic_ingestion' if eid in attempts[:i] else 'first_atomic_ingestion'} for i,eid in enumerate(attempts)]
    time={'public':'published','acquired':'acquired','processed':'processed'}[step['access_policy']]
    eligible={s['id'] for s in case['sources'] if s[time]<=step['cutoff']}
    superseded={old for s in case['sources'] if s['id'] in eligible for old in s['supersedes']} if step['apply_supersession'] else set()
    active_sources=eligible-superseded-set(step['withdraw_sources'])
    eligibility=[]
    for e in case['evidence']:
        flags=[(e['id_k'] not in attempts,'not_ingested'),(e['d_k'] not in eligible,'source_not_available_at_cutoff'),
            (e['t_available']>step['cutoff'],'atomic_information_not_available_at_cutoff'),
            (e['d_k'] not in active_sources,'source_superseded_or_withdrawn'),
            (e['r_k'] in step['withdraw_roots'],'observation_root_withdrawn'),
            (e['id_k'] in step['withdraw_evidence'],'atomic_observation_withdrawn')]
        status=next((label for flag,label in flags if flag),'eligible')
        eligibility.append({'evidence_id':e['id_k'],'source_id':e['d_k'],'root_id':e['r_k'],'status':status})
    eactive={e['evidence_id'] for e in eligibility if e['status']=='eligible'}
    valid_products=set();remaining=list(case['products'])
    while remaining:
        additions=[p for p in remaining if p['model'] not in step.get('revoke_models',[]) and set(p['inputs'])<=eactive|valid_products]
        if not additions:break
        for p in additions:valid_products.add(p['id']);remaining.remove(p)
    rules={r['id']:r for r in case['rules']};decisions={}
    for c in case['constraints']:
        alternatives=[]
        for route in c['routes']:
            rule=step['rule_replacements'].get(route['id'],route['rule'])
            flags=[(rule in step['revoke_rules'],'inference_rule_revoked'),
                (not set(route['evidence'])<=eactive,'required_evidence_inactive'),
                (not set(route.get('products',[]))<=valid_products,'required_product_inactive'),
                (step['model_id'] in step.get('revoke_models',[]),'analytical_model_revoked'),
                (not rules[rule]['authorized'],'rule_not_scientifically_authorized'),
                (c['qualification']!='authorized','constraint_'+c['qualification']),
                (c['id'] in step['revoke_constraints'],'constraint_revoked'),
                (c['frame_id']!=case['frame']['id'],'assessment_scope_mismatch')]
            reasons={label for flag,label in flags if flag}
            if c['id'] in step['force_constraints']:reasons-={'rule_not_scientifically_authorized','constraint_withheld'}
            alternatives.append({'route_id':route['id'],'rule_id':rule,'valid':not reasons,'reasons':sorted(reasons)})
        active=any(a['valid'] for a in alternatives)
        if active:status='negative_control_forced' if c['id'] in step['force_constraints'] else 'authorized'
        elif c['id'] in step['revoke_constraints'] or any(a['rule_id'] in step['revoke_rules'] for a in alternatives):status='revoked'
        elif c['qualification']!='authorized':status=c['qualification']
        else:
            upstream={x for route in c['routes'] for x in route['evidence']}
            status='superseded' if any(e['evidence_id'] in upstream and e['status']=='source_superseded_or_withdrawn' for e in eligibility) else 'inactive'
        decisions[c['id']]={'constraint_id':c['id'],'target':c['target'],'status':status,'active':active,
            'numerical':active and c['operation'] in ('graded','hard'),'operation':c['operation'],
            'qualification':c['qualification'],'authorization_reason':c['reason'],
            'calibration':'not_numerically_authorized' if c['operation']=='qualitative' else 'synthetic_stipulated','routes':alternatives}
    return {'eligible_source_ids':sorted(eligible),'active_source_ids':sorted(active_sources),'eligible_evidence_ids':sorted(eactive),
        'evidence_eligibility':eligibility,'ingestion_ledger':ingestion,'constraints':decisions}


def graph_reference(c,step,decisions):
    nodes={};edges=set()
    for key,kind in [('sources','source_version'),('roots','observation_root'),('models','analytical_model'),('rules','inference_rule'),('assumptions','assumption'),('propositions','scoped_proposition')]:
        for record in c[key]:
            used_models={step['model_id']}|{p['model'] for p in c['products']}
            used_rules={step['rule_replacements'].get(rt['id'],rt['rule']) for constraint in c['constraints'] for rt in constraint['routes']}
            if (key=='models' and record['id'] not in used_models) or (key=='rules' and record['id'] not in used_rules):continue
            nodes[record['id']]={'id':record['id'],'kind':kind,'attributes':record}
    nodes['actor:synthetic']={'id':'actor:synthetic','kind':'attribution','attributes':{'actor':'synthetic-actor','status':'stipulated'}}
    for s in c['sources']:
        edges.add(('actor:synthetic',s['id'],'attribution'))
        edges.update((old,s['id'],'explicit_source_revision') for old in s['supersedes'])
    for e in c['evidence']:
        nodes[e['id_k']]={'id':e['id_k'],'kind':'atomic_evidence','attributes':e}
        edges.update(((e['d_k'],e['id_k'],'source_record'),(e['r_k'],e['id_k'],'observation_origin')))
    for product in c['products']:
        nodes[product['id']]={'id':product['id'],'kind':'derived_product','attributes':product}
        edges.update((i,product['id'],'derivation') for i in product['inputs'])
        edges.add((product['model'],product['id'],'shared_analytical_dependency'))
    for d in c['dependencies']:
        nodes[d['id']]={'id':d['id'],'kind':'dependency_assessment','attributes':d}
        edges.update((i,d['id'],'dependency_qualification') for i in (d['left'],d['right']))
    for constraint in c['constraints']:
        cid=constraint['id'];nodes[cid]={'id':cid,'kind':'constraint','attributes':{**constraint,'routes':[{**rt,'rule':step['rule_replacements'].get(rt['id'],rt['rule'])} for rt in constraint['routes']],'effective_status':decisions[cid]['status']}}
        for r in constraint['routes']:
            rule=step['rule_replacements'].get(r['id'],r['rule']);rid=r['id'];pid='product:'+rid
            nodes[rid]={'id':rid,'kind':'transformation_activity','attributes':{'rule':rule,'model':step['model_id'],'version':step['analytical_version']}}
            nodes[pid]={'id':pid,'kind':'derived_product','attributes':{'route':rid,'target':constraint['target']}}
            incoming=[(i,'transformation_input') for i in r['evidence']]+[(i,'shared_product_dependency') for i in r.get('products',[])]+[(i,'assumption_dependency') for i in constraint['assumptions']]+[(i,'dependency_authorization') for i in constraint['dependencies']]+[(rule,'inference_rule'),(step['model_id'],'analytical_model')]
            edges.update((i,rid,label) for i,label in incoming)
            edges.update(((rid,pid,'generation'),(pid,constraint['target'],'proposition_support'),(pid,cid,'qualified_derivation')))
        edges.add((constraint['target'],cid,'hypothesis_targeting'))
    aid=step['id'];nodes[aid]={'id':aid,'kind':'assessment_output','attributes':{'case_id':c['id'],'analytical_version':step['analytical_version']}}
    edges.update((cid,aid,'active_in' if d['active'] else 'reviewed_in') for cid,d in decisions.items())
    # Relational fixed point (independent of the primary traversal implementation).
    reach={(a,b) for a,b,_ in edges}
    while True:
        more={(a,d) for a,b in reach for c0,d in reach if b==c0}-reach
        if not more:break
        reach |= more
    if any(a==b for a,b in reach):raise ValueError('Reference graph is cyclic')
    queries={node:{'ancestors':sorted(a for a,b in reach if b==node),
                   'descendants':sorted(b for a,b in reach if a==node)} for node in nodes}
    root_ids={r['id'] for r in c['roots']}
    for query in queries.values():query['roots']=sorted(root_ids.intersection(query['ancestors']))
    graph={'analytical_version':step['analytical_version'],'nodes':[nodes[i] for i in sorted(nodes)],
           'edges':[{'source':a,'target':b,'relation':r} for a,b,r in sorted(edges)]}
    graph['graph_id']=hashlib.sha256(canonical(graph).encode()).hexdigest()
    return graph,queries


@lru_cache(maxsize=64)
def case_reference(serialized_case):
    c=json.loads(serialized_case);records=[];graphs=[]
    for step in c['steps']:
        q=qualification(c,step);decisions=q['constraints'];math=mathematics(c,step,decisions)
        graph,queries=graph_reference(c,step,decisions)
        active=sorted(cid for cid,d in decisions.items() if d['active'])
        numerical=sorted(cid for cid,d in decisions.items() if d['numerical'])
        lineage={cid:{'ancestors':queries[cid]['ancestors'],'roots':queries[cid]['roots'],
            'active_roots':sorted({root for r in d['routes'] if r['valid'] for root in queries[r['route_id']]['roots']}),
            'descendants':queries[cid]['descendants']} for cid,d in decisions.items()}
        previous=records[-1] if records else None
        affected=set()
        for node in step['changed_upstream']:
            for query_set in ([graphs[-1],queries] if graphs else [queries]):
                affected.update(query_set.get(node,{}).get('descendants',[]))
        increased=[]
        if previous and previous['mathematics']['raw'] is not None and math['raw'] is not None:
            increased=[i for i,(a,b) in enumerate(zip(previous['mathematics']['raw'],math['raw'])) if b>a]
        revision={'previous_assessment_id':None if previous is None else previous['assessment_id'],
            'kind':step['comparison_kind'],'reason':step['reason'],'changed_upstream':step['changed_upstream'],
            'potentially_affected_descendants':sorted(affected),
            'removed_numerical_constraints':[] if previous is None else sorted(set(previous['numerical_constraint_ids'])-set(numerical)),
            'retained_numerical_constraints':[] if previous is None else sorted(set(previous['numerical_constraint_ids'])&set(numerical)),
            'new_numerical_constraints':numerical if previous is None else sorted(set(numerical)-set(previous['numerical_constraint_ids'])),
            'increased_raw_state_ids':increased,'recomputation':'full_replay_from_vacuous_initial_field',
            'frame_comparison':'initial' if previous is None else ('changed_question' if previous['frame']!=c['frame'] else 'changed_model_reanalysis' if previous['model_id']!=step['model_id'] else 'fixed_event_replay')}
        row={'case_id':c['id'],'assessment_id':step['id'],'frame':c['frame'],'cutoff':step['cutoff'],'access_policy':step['access_policy'],
            'generated_at':step['generated_at'],'record_kind':step['record_kind'],'analytical_version':step['analytical_version'],'model_id':step['model_id'],
            'provenance_graph':graph,'lineage':lineage,
            'source_root_mapping':[{'source_id':s['id'],'root_ids':sorted({e['r_k'] for e in c['evidence'] if e['d_k']==s['id']})} for s in c['sources']],
            'dependencies':c['dependencies'],'eligibility':{k:v for k,v in q.items() if k!='constraints'},
            'constraint_decisions':[decisions[x['id']] for x in c['constraints']],
            'active_constraint_ids':active,'numerical_constraint_ids':numerical,'inactive_constraint_ids':sorted(set(decisions)-set(active)),
            'mathematics':math,'revision':revision,
            'source_to_result_explanations':[{'constraint_id':cid,'root_ids':lineage[cid]['active_roots'],
                'authorized_routes':[r['route_id'] for r in decisions[cid]['routes'] if r['valid']],
                'role':'numerical_contraction' if decisions[cid]['numerical'] else 'qualitative_only'} for cid in active]}
        if c['id']=='D8' and math['raw'] is not None:
            raw=math['raw'];marginal={var:[max(raw[i] for i,b in enumerate(BITS) if bool(b[VARS.index(var)])==v) for v in (False,True)] for var in ('O_A','C_A')}
            reconstructed=[min(marginal['O_A'][b[0]],marginal['C_A'][b[2]]) for b in BITS]
            row['joint_factor_diagnostic']={'marginals':marginal,'reconstructed_min_envelope':reconstructed,
                'lost_restriction_state_ids':[i for i,(a,b) in enumerate(zip(raw,reconstructed)) if b>a]}
        records.append(row);graphs.append(queries)
    return records
