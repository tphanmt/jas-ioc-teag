"""Exhaustive finite interaction certificates, not orbital search or propagation.

Time is a declared integer-hour reference grid, 0..24 inclusive. Access and
function intervals are closed, with zero modeled dwell duration. The exhaustive
claim concerns this grid and two declared interfaces only.
"""
from dataclasses import dataclass, asdict, replace
from itertools import product

HOURS = tuple(range(25))
INTERFACES = ('body', 'appendage')

@dataclass(frozen=True)
class PathwaySpec:
    pathway: str
    physical_pathway: str
    functional_pathway: str
    access: tuple[int, int]
    availability: tuple[int, int]
    accessible_interfaces: tuple[str, ...]
    supported_interfaces: tuple[str, ...]
    control_available: bool
    interface_characteristic: bool | None = True
    physical_control_assumption: str = 'reference-control'
    functional_control_support: str = 'reference-control'

    def __post_init__(self):
        if self.pathway not in ('A', 'B'):
            raise ValueError('Unknown pathway')
        for bounds in (self.access, self.availability):
            if len(bounds) != 2 or any(type(t) is not int for t in bounds) or not 0 <= bounds[0] <= bounds[1] <= 24:
                raise ValueError('Intervals must lie on the declared 0..24 integer grid')
        if not set(self.accessible_interfaces + self.supported_interfaces) <= set(INTERFACES):
            raise ValueError('Interface outside finite domain')

@dataclass(frozen=True)
class Candidate:
    pathway: str
    hour: int
    interface: str
    control_mode: str = 'reference-control'


def candidate_checks(candidate, spec, h, interface_state=None):
    physical = (getattr(h, 'O_' + spec.pathway)
                and spec.access[0] <= candidate.hour <= spec.access[1]
                and candidate.interface in spec.accessible_interfaces)
    functional = (getattr(h, 'C_' + spec.pathway)
                  and spec.availability[0] <= candidate.hour <= spec.availability[1]
                  and candidate.interface in spec.supported_interfaces
                  and spec.control_available)
    characteristic = spec.interface_characteristic if interface_state is None else interface_state
    if characteristic is None:
        raise ValueError('Unresolved interface requires explicit refinement')
    coupling = (candidate.pathway == spec.pathway == spec.physical_pathway == spec.functional_pathway
                and candidate.control_mode == spec.physical_control_assumption == spec.functional_control_support
                and characteristic)
    return {'physical': bool(physical), 'functional': bool(functional), 'coupling': bool(coupling)}


def evaluate(spec, h):
    """Return every satisfying candidate; unknown facts preserve both completions."""
    state = h.interface_A if spec.pathway == 'A' else None
    characteristic = spec.interface_characteristic if state is None else state
    completions = (False, True) if characteristic is None else (characteristic,)
    alternatives = []
    for completion in completions:
        matches = []
        for hour, interface in product(HOURS, INTERFACES):
            candidate = Candidate(spec.pathway, hour, interface)
            if all(candidate_checks(candidate, spec, h, completion).values()):
                matches.append(asdict(candidate))
        alternatives.append({'interface_characteristic': completion, 'witnesses': matches})
    existence = {bool(a['witnesses']) for a in alternatives}
    status = 'unresolved' if len(existence) > 1 else ('exists' if True in existence else 'absent')
    return {'status': status, 'exhaustive': True, 'candidates_per_completion': 50,
            'alternatives': alternatives}


def fixtures(name='K1'):
    a = PathwaySpec('A', 'A', 'A', (8, 10), (8, 10), ('body',), ('body',), True)
    b = PathwaySpec('B', 'B', 'B', (8, 10), (8, 10), ('appendage',), ('appendage',), True)
    changes = {
        'K1': {}, 'K2': {'availability': (13, 15)},
        'K3': {'supported_interfaces': ('appendage',)},
        'K4': {'control_available': False},
        'K5': {'interface_characteristic': None},
        'K6': {'control_available': False},
    }
    return (replace(a, **changes[name]), b)
