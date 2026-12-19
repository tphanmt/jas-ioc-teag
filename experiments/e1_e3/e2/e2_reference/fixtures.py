"""Declared sequences, boundaries and parameter sweeps, with no expected answers."""
from dataclasses import asdict
from .model import DOMAIN, THREAT, Context
from .kernels import assignment as a, uniform, Kernel

Q_VALUES = (0, .01, .1, .2, .5, .8, 1)
CAP_VALUES = (1, .8, .5, .2, .1, .01, 1e-12)


def compatible(q=.2):
    return [a('A:O','O_A',True,q), a('A:C','C_A',True,q), a('A:I','I',True,q)]


def mismatch(q=.2):
    return [a('B:O_A','O_A',True,q), a('B:C_B','C_B',True,q), a('B:I','I',True,q),
            a('B:C_A','C_A',False,q), a('B:O_B','O_B',False,q)]


def event_kernel(name, inside, outside):
    return Kernel(name, tuple(inside if h in THREAT else outside for h in DOMAIN))


def cases():
    A, B = compatible(), mismatch()
    C = [a('C:O','O_A',True),a('C:C','C_A',True),a('C:I','I',False)]
    D = [a('D:O+','O_A',True),a('D:O-','O_A',False)]
    k1, k2 = event_kernel('R:k1',.5,.25), event_kernel('R:k2',.4,1.0)
    runs = [
        ('sequence_A',A,Context()), ('sequence_B',B,Context()),
        ('sequence_C',C,Context()), ('sequence_D',D,Context()),
        ('nonbinding',A+[a('nonbinding:O','O_A',True,.5)],Context()),
        ('uniform_after_A',A+[uniform('uniform:0.2',.2)],Context()),
        ('B0',[],Context()), ('B1',[uniform('B1:cap',.2)],Context()),
        ('B2',D,Context()),
        ('B3',[a('B3:O+','O_A',True,0),a('B3:O-','O_A',False,0)],Context()),
        ('B4',[a('B4:I-','I',False,0)],Context()), ('B5',compatible(0),Context()),
        ('B6',A+[uniform('B6:cap',.5)],Context()),
        ('B7',A+[uniform('B7:cap',.2)],Context()), ('B8',A[:2],Context()),
        ('normalization_forward',[k1,k2],Context()),
        ('normalization_reverse',[k2,k1],Context()),
        ('calibration_unavailable',A,Context(calibration_available=False)),
        ('incomplete_coverage',C,Context(coverage='incomplete')),
        ('inconclusive_compatibility',A,Context(compatibility='inconclusive')),
        ('near_zero', [a('tiny:O','O_A',True,1e-300)],Context()),
        ('smallest_positive',[uniform('tiny:cap',float.fromhex('0x0.0000000000001p-1022'))],Context()),
    ]
    for q in Q_VALUES:
        runs += [(f'sensitivity_A_q{q}',compatible(q),Context()),
                 (f'sensitivity_B_q{q}',mismatch(q),Context())]
    for cap in CAP_VALUES:
        runs.append((f'uniform_cap_{cap}',A+[uniform(f'cap:{cap}',cap)],Context()))
    # Distinct evidence objects with the same numerical kernel are retained.
    runs.append(('distinct_identical_kernel',A+[a('new-object:same-kernel','O_A',True)],Context()))
    return runs


def inputs():
    return [{'case_id':name,'context':asdict(context),'evidence':[k.record() for k in kernels]}
            for name,kernels,context in cases()]
