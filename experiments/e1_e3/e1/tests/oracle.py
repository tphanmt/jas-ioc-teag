"""Independent integer truth tables and rational arithmetic. No production imports."""
from fractions import Fraction
FLAT = frozenset((11, 13, 15, 19, 21, 23, 27, 29, 31))
LABEL = frozenset((11, 15, 21, 23, 27, 29, 31))
B_ONLY = frozenset((11, 15, 27, 31))
SCENARIOS = {'S0': {}, 'S1': {0:1,1:0,2:0,3:1,4:1},
             'S2': {0:1,1:0,2:1,3:0,4:1}, 'S3': {0:1,1:0,2:1,3:0}}

def reference(scenario, model, q='0.2', witness='K1'):
    assignment = ({0:0,1:1,2:0,3:1,4:1} if witness == 'K6' else dict(SCENARIOS[scenario]))
    q = Fraction(q)
    states = []
    for integer in range(32):
        bits = tuple(int(c) for c in f'{integer:05b}')
        grade = q if any(bits[i] != v for i,v in assignment.items()) else Fraction(1)
        for interface in ((0,1) if witness == 'K5' else (1,)):
            if model == 'flat':
                member = integer in FLAT
            elif model == 'pathway_label':
                member = integer in LABEL
            elif witness in ('K2','K3','K4','K6'):
                member = integer in B_ONLY
            elif witness == 'K5':
                member = integer in B_ONLY or (interface == 1 and integer in (21,23,29,31))
            else:
                member = integer in LABEL
            states.append((member,grade))
    p = max(g for m,g in states if m)
    n = 1-max(g for m,g in states if not m)
    return p,n,p-n
