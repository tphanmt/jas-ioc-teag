"""Eligibility selects constraints; unchanged E2 supplies all primary TEAG math."""
from e2_reference.kernels import Kernel,assignment
from e2_reference.engine import run_sequence
from e2_reference.model import DOMAIN


def kernel(constraint):
    spec=constraint['kernel']
    if spec['type']=='assignment':
        return assignment(constraint['id'],spec['variable'],spec['favored'],spec['q'])
    if spec['type']=='joint_OC':
        return Kernel(constraint['id'],tuple(.2 if h.O_A and not h.C_A else 1. for h in DOMAIN))
    raise ValueError('Unknown kernel specification')


def evaluate(case,step,decisions):
    accepted=[c for c in case['constraints'] if decisions[c['id']]['numerical']]
    if step.get('withhold_numerical',False):
        return {'status':'withheld_dependency','raw':None,'raw_peak':None,'normalized':None,'event':None,
                'choquet_indicator':None,'certificates':None,'binding_constraints':None,'exclusion_ledger':[],
                'information_diagnostics':None,'conflict_ledger':None,'withholding_reasons':['Unresolved source dependence: no unique authorized joint compatibility representation']}
    sequence=run_sequence([kernel(c) for c in accepted]);result=sequence[-1]
    binding=[{'state_id':i,'constraint_ids':[c['id'] for c in accepted if kernel(c).values[i]==result['raw'][i]]} for i in range(32)]
    return {'status':result['status'],'raw':result['raw'],'raw_peak':result['raw_peak'],'normalized':result['normalized'],
        'event':result['event'],'choquet_indicator':None if result['choquet'] is None else result['choquet']['indicator'],
        'certificates':result['certificates'],'binding_constraints':binding,'exclusion_ledger':result['exclusion_ledger'],
        'conflict_ledger':{'raw_peak':result['raw_peak'],'status':result['status'],
            'retained_constraint_ids':[c['id'] for c in accepted],
            'interpretation':'Raw incompatibility does not identify which source or rule is wrong' if result['raw_peak']<1 else 'No subnormal raw conflict',
            'automatic_source_deletion':False},
        'information_diagnostics':[{'constraint_id':r['incoming_id'],'aggregate_surprisal':(r['information'] or {}).get('aggregate_surprisal'),
            'information_content':(r['information'] or {}).get('information_content'),'reason':(r['information'] or {}).get('reason')} for r in sequence[1:]],
        'withholding_reasons':result['withheld_reasons']}
