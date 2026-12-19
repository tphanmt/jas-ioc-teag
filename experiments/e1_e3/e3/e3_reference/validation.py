"""Structural input validation, not a classifier of source truth or credibility."""
from .fixtures import FRAME
from .evidence import AtomicEvidence


def validate_case(case):
    if case['frame']!=FRAME:raise ValueError('Fixed assessment frame changed')
    for key in ('sources','roots','rules','models','products','assumptions','propositions','constraints'):
        ids=[r['id'] for r in case[key]]
        if len(set(ids))!=len(ids):raise ValueError('Duplicate '+key+' identity')
    observations={e['id_k']:e for e in case['evidence']}
    if len(observations)!=len(case['evidence']):raise ValueError('Duplicate atomic evidence identity')
    source_ids={s['id'] for s in case['sources']};roots={r['id'] for r in case['roots']}
    rules={r['id'] for r in case['rules']};models={m['id'] for m in case['models']}
    propositions={p['id'] for p in case['propositions']};products={p['id'] for p in case['products']}
    for e in case['evidence']:
        AtomicEvidence.parse(e)
        if e['d_k'] not in source_ids or e['r_k'] not in roots:raise ValueError('Missing source/root identity')
        if e['t_event'][0]>e['t_event'][1]:raise ValueError('Invalid event interval')
    for c in case['constraints']:
        if c['qualification'] not in ('proposed','authorized','withheld','superseded','revoked'):raise ValueError('Unknown qualification status')
        if c['operation'] not in ('graded','hard','qualitative'):raise ValueError('Unknown operation authorization')
        if c['target'] not in propositions or c['absolute_scope']!=FRAME['absolute_interval_hours'] or c['frame_id']!=FRAME['id']:raise ValueError('Constraint scope/target mismatch')
        if not c['routes']:raise ValueError('Constraint requires a derivation route')
        if c['operation']=='qualitative' and c['kernel'] is not None:raise ValueError('Qualitative authorization cannot silently contract')
        if c['operation']!='qualitative':
            spec=c['kernel']
            if spec['type']=='assignment':
                if spec['variable'] not in ('O_A','O_B','C_A','C_B','I') or type(spec['favored']) is not bool:raise ValueError('Invalid Boolean assignment')
                if (c['operation']=='hard' and spec['q']!=0) or (c['operation']=='graded' and not 0<spec['q']<=1):raise ValueError('Hard/graded authorization mismatch')
            elif spec['type']!='joint_OC' or c['operation']!='graded':raise ValueError('Invalid joint constraint')
        for r in c['routes']:
            if r['rule'] not in rules or not set(r['evidence'])<=set(observations) or not set(r.get('products',[]))<=products:raise ValueError('Missing route lineage')
    step_ids=[s['id'] for s in case['steps']]
    if len(set(step_ids))!=len(step_ids):raise ValueError('Duplicate immutable assessment identity')
    for s in case['steps']:
        if s['access_policy'] not in ('public','acquired','processed') or s['model_id'] not in models:raise ValueError('Invalid replay policy/model')
        if s['force_constraints'] and s['record_kind']!='defective_negative_control':raise ValueError('Unlabeled defective authorization')
