"""Explicit finite evidence objects; hard support masks are a separate kind."""
from dataclasses import dataclass
from math import isfinite
from fractions import Fraction
from .model import DOMAIN, INDEX, VARIABLES

@dataclass(frozen=True)
class Kernel:
    evidence_id: str
    values: tuple[float, ...]
    kind: str = 'graded'
    description: str = 'Synthetic algebra fixture; not empirically calibrated'
    frame_version: str = 'E1-1.0.0'

    def __post_init__(self):
        if not self.evidence_id or len(self.values) != len(DOMAIN):
            raise ValueError('Evidence identity and complete finite kernel required')
        if self.kind not in ('graded', 'hard'):
            raise ValueError('Unsupported evidence kind')
        if any(not isfinite(v) or not 0 <= v <= 1 for v in self.values):
            raise ValueError('Invalid compatibility grade')
        if self.kind == 'graded' and any(v == 0 for v in self.values):
            raise ValueError('Exact zeros require a separately declared hard mask')
        if self.kind == 'hard' and any(v not in (0, 1) for v in self.values):
            raise ValueError('Hard masks must be Boolean')

    def compatibility(self, h):
        return self.values[INDEX[h]]

    def record(self):
        return {'evidence_id': self.evidence_id, 'kind': self.kind, 'description': self.description,
                'frame_version': self.frame_version,
                'values': [str(v) for v in self.values],
                'values_exact_binary': [str(Fraction.from_float(v)) for v in self.values],
                'excluded_ids': [i for i, v in enumerate(self.values) if v == 0]}


def assignment(evidence_id, variable, favored, q=.2):
    if variable not in VARIABLES or type(favored) is not bool:
        raise ValueError('Invalid Boolean evidence assignment')
    values = tuple(1.0 if getattr(h, variable) == favored else float(q) for h in DOMAIN)
    return Kernel(evidence_id, values, 'hard' if q == 0 else 'graded',
                  f'Synthetic {variable}={int(favored)}; disagreement={q}; hard only if q=0')


def uniform(evidence_id, cap):
    return Kernel(evidence_id, (float(cap),)*len(DOMAIN), 'hard' if cap == 0 else 'graded',
                  f'Synthetic uniform compatibility cap {cap}')
