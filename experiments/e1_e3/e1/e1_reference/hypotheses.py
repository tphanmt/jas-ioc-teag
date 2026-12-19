"""Finite structural domain; event failure never removes a configuration."""
from dataclasses import dataclass, asdict
from itertools import product

VARIABLES = ('O_A', 'O_B', 'C_A', 'C_B', 'I')

@dataclass(frozen=True, order=True)
class Hypothesis:
    O_A: bool
    O_B: bool
    C_A: bool
    C_B: bool
    I: bool
    interface_A: bool | None = None

    def record(self):
        return asdict(self)


def enumerate_hypotheses(refine_interface=False):
    """K5 refines a target-interface fact, not an asserted compatibility flag."""
    states = (False, True) if refine_interface else (None,)
    return tuple(Hypothesis(*bits, state)
                 for bits in product((False, True), repeat=5) for state in states)
