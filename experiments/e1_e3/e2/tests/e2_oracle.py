"""Independent reference math. No imports from e1_reference or e2_reference.

Integer truth tables, rational min/normalization, sorted capacity-increment
Choquet sums and 90-digit Decimal logarithms. Input values_exact_binary declare
represented floats exactly, including subnormals; decimal values aid readability.
"""
from fractions import Fraction as F
from decimal import Decimal as D, localcontext

T = frozenset((11,15,21,23,27,29,31))
FLAT = frozenset((11,13,15,19,21,23,27,29,31))
COUNTS = tuple(int(n in (21,23,29,31)) + int(n in (11,15,27,31)) for n in range(32))


def dec(x):
    x=F(x)
    return D(x.numerator)/D(x.denominator)


def field_from_records(kernels):
    result=[F(1)]*32
    for kernel in kernels:
        values=[F(v) for v in kernel['values_exact_binary']]
        result=[v if v<r else r for r,v in zip(result,values)]
    return result


def normalized(raw):
    k=sorted(raw)[-1]
    return k, None if k==0 else [r/k for r in raw]


def capacity(field,event,necessity=False):
    if necessity:
        complement=[field[i] for i in range(32) if i not in event]
        return F(1)-(sorted(complement)[-1] if complement else F(0))
    members=[field[i] for i in event]
    return sorted(members)[-1] if members else F(0)


def event_values(field,event=T):
    p,n=capacity(field,event),capacity(field,event,True)
    return {'possibility':p,'necessity':n,'width':p-n}


def choquet(field,values,necessity=False):
    # Ascending values, differences of successive upper-tail capacities.
    order=sorted(range(32),key=lambda i:values[i])
    total=F(0)
    for j,i in enumerate(order):
        tail=set(order[j:]);following=set(order[j+1:])
        total += values[i]*(capacity(field,tail,necessity)-capacity(field,following,necessity))
    return total


def logs(kernel):
    with localcontext() as ctx:
        ctx.prec=90
        return [None if F(v)==0 else -dec(F(v)).ln() for v in kernel['values_exact_binary']]


def info(prior_raw,kernel):
    _,field=normalized(prior_raw)
    if kernel['kind']=='hard' or field is None:
        return None
    with localcontext() as ctx:
        ctx.prec=90
        values=logs(kernel)
        order=sorted(range(32),key=lambda i:values[i])
        s=D(0)
        for j,i in enumerate(order):
            c1=capacity(field,set(order[j:]))
            c2=capacity(field,set(order[j+1:]))
            s += values[i]*dec(c1-c2)
        return s,1-(-s).exp(),(-s).exp()


def stage_reference(case,stage):
    if not case['context']['calibration_available']:
        return {'raw':None,'peak':None,'field':None,'event':None,'flat_event':None,'choquet':None,'info':None}
    accepted=case['evidence'][:stage]
    raw=field_from_records(accepted)
    k,field=normalized(raw)
    info_value=info(field_from_records(accepted[:-1]),accepted[-1]) if stage else None
    if field is None or case['context']['compatibility']=='inconclusive':
        event=flat_event=integrals=None
    else:
        event,flat_event=event_values(field),event_values(field,FLAT)
        functions={'indicator':tuple(F(int(i in T)) for i in range(32)),
                   'pathway_count':tuple(map(F,COUNTS))}
        integrals={name:(choquet(field,values,True),choquet(field,values)) for name,values in functions.items()}
    return {'raw':raw,'peak':k,'field':field,'event':event,'flat_event':flat_event,'choquet':integrals,'info':info_value}
