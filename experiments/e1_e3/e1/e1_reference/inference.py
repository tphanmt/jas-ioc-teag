"""Canonical raw min-contraction, max normalization, dual capacities and Choquet."""
from dataclasses import dataclass
from math import isfinite, log
from .hypotheses import VARIABLES

@dataclass(frozen=True)
class Evidence:
    evidence_id: str
    variable: str
    favored: bool
    q: float
    origin: str = 'E1 synthetic fixture; not empirically calibrated'

    def __post_init__(self):
        if self.variable not in VARIABLES or type(self.favored) is not bool:
            raise ValueError('Invalid synthetic assignment')
        if not isfinite(self.q) or not 0 <= self.q <= 1:
            raise ValueError('Grade outside [0,1]')

    def compatibility(self, h):
        return 1.0 if getattr(h, self.variable) == self.favored else self.q


def contract(domain, evidence, initial=None):
    evidence = tuple(evidence)
    if not domain or len(set(domain)) != len(domain):
        raise ValueError('Structural domain must be nonempty and unique')
    if initial is not None and set(initial) != set(domain):
        raise ValueError('Initial field must cover exactly the domain')
    raw = {}
    for h in domain:
        start = 1.0 if initial is None else initial[h]
        values = [start] + [e.compatibility(h) for e in evidence]
        if any(not isfinite(v) or not 0 <= v <= 1 for v in values):
            raise ValueError('Invalid compatibility grade')
        raw[h] = min(values)
    return raw


def normalize(raw):
    if not raw or any(not isfinite(v) or not 0 <= v <= 1 for v in raw.values()):
        raise ValueError('Invalid raw field')
    peak = max(raw.values())
    if peak == 0:
        return peak, None
    return peak, {h: v / peak for h, v in raw.items()}


def bounds(field, event):
    """Empty-set maxima are zero. Total conflict must be withheld upstream."""
    if field is None or not field or max(field.values()) != 1.0:
        raise ValueError('Normalized consistent field required')
    if any(not isfinite(v) or not 0 <= v <= 1 for v in field.values()):
        raise ValueError('Invalid field')
    event = frozenset(event)
    if not event <= field.keys():
        raise ValueError('Event outside domain')
    p = max((v for h, v in field.items() if h in event), default=0.0)
    n = 1.0 - max((v for h, v in field.items() if h not in event), default=0.0)
    return p, n, p - n


def choquet_pair(field, function):
    """General finite level-set sum; returns (necessity integral, possibility integral)."""
    bounds(field, set())  # Validate even a zero concern function.
    if set(function) != set(field):
        raise ValueError('Function must cover domain')
    if any(not isfinite(v) or v < 0 for v in function.values()):
        raise ValueError('Concern must be finite and nonnegative')
    lower = upper = previous = 0.0
    for level in sorted({v for v in function.values() if v > 0}):
        event = {h for h, v in function.items() if v >= level}
        p, n, _ = bounds(field, event)
        lower += (level - previous) * n
        upper += (level - previous) * p
        previous = level
    return lower, upper


def surprisal(grade):
    return float('inf') if grade == 0 else -log(grade)
