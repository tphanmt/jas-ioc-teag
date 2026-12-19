"""Stipulated qualification, evidence eligibility and alternative derivation checks."""
from .evidence import ingest,eligible_sources


def qualify(case,step):
    attempts=case['ingestions'][:step.get('ingestion_limit',len(case['ingestions']))]
    ingested,ingestion=ingest(case['evidence'],attempts)
    eligible,active_sources=eligible_sources(case['sources'],step)
    eactive=[];erecord=[]
    for e in case['evidence']:
        reason=('not_ingested' if e['id_k'] not in ingested else
                'source_not_available_at_cutoff' if e['d_k'] not in eligible else
                'atomic_information_not_available_at_cutoff' if e['t_available']>step['cutoff'] else
                'source_superseded_or_withdrawn' if e['d_k'] not in active_sources else
                'observation_root_withdrawn' if e['r_k'] in step.get('withdraw_roots',[]) else
                'atomic_observation_withdrawn' if e['id_k'] in step.get('withdraw_evidence',[]) else 'eligible')
        erecord.append({'evidence_id':e['id_k'],'source_id':e['d_k'],'root_id':e['r_k'],'status':reason})
        if reason=='eligible':eactive.append(e['id_k'])
    rules={r['id']:r for r in case['rules']};decisions={}
    products={p['id']:p for p in case['products']}
    def product_valid(pid,visiting=()):
        if pid in visiting:raise ValueError('Cyclic analytical product')
        product=products[pid]
        return product['model'] not in step.get('revoke_models',[]) and all(
            item in eactive if item not in products else product_valid(item,visiting+(pid,))
            for item in product['inputs'])
    forced=set(step.get('force_constraints',[]))
    if forced and step['record_kind']!='defective_negative_control':raise ValueError('Authorization bypass requires explicit defective negative-control label')
    for c in case['constraints']:
        alternatives=[]
        for route in c['routes']:
            rid=step.get('rule_replacements',{}).get(route['id'],route['rule'])
            reasons=[]
            if rid in step.get('revoke_rules',[]):reasons.append('inference_rule_revoked')
            if not set(route['evidence'])<=set(eactive):reasons.append('required_evidence_inactive')
            if any(not product_valid(pid) for pid in route.get('products',[])):reasons.append('required_product_inactive')
            if step['model_id'] in step.get('revoke_models',[]):reasons.append('analytical_model_revoked')
            if not rules[rid]['authorized']:reasons.append('rule_not_scientifically_authorized')
            if c['qualification']!='authorized':reasons.append('constraint_'+c['qualification'])
            if c['id'] in step.get('revoke_constraints',[]):reasons.append('constraint_revoked')
            if c['frame_id']!=case['frame']['id']:reasons.append('assessment_scope_mismatch')
            if c['id'] in forced:
                reasons=[r for r in reasons if r not in ('rule_not_scientifically_authorized','constraint_withheld')]
            alternatives.append({'route_id':route['id'],'rule_id':rid,'valid':not reasons,'reasons':sorted(reasons)})
        active=any(r['valid'] for r in alternatives)
        if active:status='negative_control_forced' if c['id'] in forced else 'authorized'
        elif c['id'] in step.get('revoke_constraints',[]) or any(r['rule_id'] in step.get('revoke_rules',[]) for r in alternatives):status='revoked'
        elif c['qualification']!='authorized':status=c['qualification']
        elif any(e['status']=='source_superseded_or_withdrawn' for e in erecord if e['evidence_id'] in {x for rt in c['routes'] for x in rt['evidence']}):status='superseded'
        else:status='inactive'
        decisions[c['id']]={'constraint_id':c['id'],'target':c['target'],'status':status,'active':active,
            'numerical':active and c['operation'] in ('graded','hard'),
            'operation':c['operation'],'qualification':c['qualification'],'authorization_reason':c['reason'],
            'calibration':'synthetic_stipulated' if c['operation']!='qualitative' else 'not_numerically_authorized',
            'routes':alternatives}
    return {'eligible_source_ids':eligible,'active_source_ids':active_sources,'eligible_evidence_ids':sorted(eactive),
        'evidence_eligibility':erecord,'ingestion_ledger':ingestion,'constraints':decisions}
