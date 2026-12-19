"""Intentionally incorrect algorithm, only for a labeled normalization regression.

Never use this function in the production sequential evaluator.
"""
from e1_reference.inference import contract, normalize, bounds
from .model import DOMAIN, THREAT


def wrong_reinflated_update(kernels):
    state = dict.fromkeys(DOMAIN, 1.0)
    for kernel in kernels:
        _, state = normalize(contract(DOMAIN, (kernel,), state))
    return bounds(state, THREAT)
