"""Three event models evaluated over the same structural domain and field."""
from .witnesses import evaluate

MODELS = ('flat', 'pathway_label', 'full_joint')


def membership(h, model, specs):
    if model not in MODELS:
        raise ValueError('Unknown model')
    if model == 'flat':
        return h.I and (h.O_A or h.O_B) and (h.C_A or h.C_B)
    if model == 'pathway_label':
        return h.I and ((h.O_A and h.C_A) or (h.O_B and h.C_B))
    if not h.I:
        return False
    statuses = [evaluate(spec, h)['status'] for spec in specs]
    if 'exists' in statuses:
        return True
    if 'unresolved' in statuses:
        raise ValueError('Refine unresolved configurations before scalar event evaluation')
    return False
