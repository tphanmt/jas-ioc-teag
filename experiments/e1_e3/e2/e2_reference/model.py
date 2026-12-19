"""Fixed E1 assessment, witness-derived events and bounded verification functions."""
from dataclasses import dataclass
from e1_reference.hypotheses import enumerate_hypotheses, VARIABLES
from e1_reference.events import membership
from e1_reference.witnesses import fixtures
from e1_reference.run import FRAME as E1_FRAME

DOMAIN = enumerate_hypotheses()
INDEX = {h: n for n, h in enumerate(DOMAIN)}
SPECS = fixtures('K1')
THREAT = frozenset(h for h in DOMAIN if membership(h, 'full_joint', SPECS))
FLAT = frozenset(h for h in DOMAIN if membership(h, 'flat', SPECS))
INDICATOR = {h: float(h in THREAT) for h in DOMAIN}
PATH_COUNT = {h: float(h.I * (h.O_A*h.C_A + h.O_B*h.C_B)) for h in DOMAIN}
FRAME = dict(E1_FRAME)  # Same actor/target/effect/horizon and E1 model version.

@dataclass(frozen=True)
class Context:
    frame_version: str = 'E1-1.0.0'
    calibration_available: bool = True
    compatibility: str = 'resolved_K1'
    coverage: str = 'complete_synthetic_catalog'

    def __post_init__(self):
        if self.frame_version != FRAME['version']:
            raise ValueError('Assessment-frame changes are outside E2')
        if self.compatibility not in ('resolved_K1', 'inconclusive'):
            raise ValueError('Unknown compatibility status')
        if self.coverage not in ('complete_synthetic_catalog', 'incomplete'):
            raise ValueError('Unknown coverage status')
