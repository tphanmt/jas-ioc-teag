"""Raw-state sequential ledger; E1 owns minimum, normalization and capacity algebra."""
from math import exp, expm1, log, isfinite
from fractions import Fraction
from e1_reference.inference import contract, normalize, bounds, choquet_pair
from .model import DOMAIN, THREAT, FLAT, INDICATOR, PATH_COUNT, Context


def log_grade(value):
    return float('inf') if value == 0 else -log(value)


def finite_deformation(prior, incoming):
    # The extended difference infinity-infinity is handled as no further change
    # of already-excluded support, rather than evaluated as NaN.
    if prior == 0 or incoming >= prior:
        return 0.0
    return log_grade(incoming) - log_grade(prior)


def function_certificate(field, function):
    lower, upper = choquet_pair(field, function)
    previous, levels = 0.0, []
    for t in sorted({v for v in function.values() if v > 0}):
        event = {h for h, v in function.items() if v >= t}
        p, n, _ = bounds(field, event)
        levels.append({'threshold': t, 'increment': t-previous,
                       'state_ids': [i for i, h in enumerate(DOMAIN) if h in event],
                       'necessity': n, 'possibility': p})
        previous = t
    return {'lower': lower, 'upper': upper, 'gap': upper-lower, 'thresholds': levels}


def assessment(raw, context):
    reasons = []
    if not context.calibration_available:
        return {'status': 'calibration_unavailable', 'raw': None, 'raw_peak': None,
                'normalized': None, 'event': None, 'flat_event': None, 'choquet': None,
                'certificates': None, 'withheld_reasons': ['Numerical compatibility calibration explicitly unavailable; no numerical kernels evaluated'],
                'mechanism_wide_conclusion': None}
    peak, field = normalize(raw)
    status = 'consistent' if peak == 1 else ('partial_conflict' if peak > 0 else 'total_contradiction')
    base = {'status': status, 'raw': [raw[h] for h in DOMAIN], 'raw_peak': peak,
            'normalized': None if field is None else [field[h] for h in DOMAIN],
            'event': None, 'flat_event': None, 'choquet': None, 'certificates': None,
            'withheld_reasons': reasons, 'mechanism_wide_conclusion': 'scoped_to_stipulated_synthetic_catalog'}
    if peak == 0:
        reasons.append('K=0: normalized possibility, necessity, width and posterior Choquet integrals undefined')
        base['mechanism_wide_conclusion'] = None
        return base
    if context.compatibility == 'inconclusive':
        base['status'] = 'compatibility_inconclusive'
        reasons.append('Full threat membership unresolved; do not convert incomplete witness evaluation to false')
        base['mechanism_wide_conclusion'] = None
        return base
    if context.coverage == 'incomplete':
        base['status'] = 'incomplete_pathway_coverage'
        reasons.append('Bounds apply only to modeled pathways; mechanism-wide exclusion withheld')
        base['mechanism_wide_conclusion'] = None
    p, n, w = bounds(field, THREAT)
    fp, fn, fw = bounds(field, FLAT)
    base['event'] = {'possibility': p, 'necessity': n, 'width': w}
    base['flat_event'] = {'possibility': fp, 'necessity': fn, 'width': fw}
    base['choquet'] = {'indicator': function_certificate(field, INDICATOR),
                       'pathway_count': function_certificate(field, PATH_COUNT)}
    base['certificates'] = {}
    for label, subset in [('threat', THREAT), ('non_threat', set(DOMAIN)-THREAT)]:
        top = max((raw[h] for h in subset), default=0.0)
        base['certificates'][label] = {'raw_maximum': top,
            'state_ids': [i for i, h in enumerate(DOMAIN) if h in subset and raw[h] == top]}
    return base


def information(prior_raw, kernel):
    peak, field = normalize(prior_raw)
    if kernel.kind == 'hard':
        return {'aggregate_surprisal': None, 'information_content': None,
                'reason': 'Hard support restriction; positive-kernel information functional not applied', 'thresholds': None}
    if peak == 0:
        return {'aggregate_surprisal': None, 'information_content': None,
                'reason': 'Prior normalized capacity unavailable at K=0', 'thresholds': None}
    psi = {h: log_grade(kernel.compatibility(h)) for h in DOMAIN}
    certificate = function_certificate(field, psi)
    s = certificate['upper']
    content = -expm1(-s)
    return {'aggregate_surprisal': s, 'information_content': content,
            'information_content_complement': exp(-s),
            'information_rounding': 'rounded_to_one_finite_surprisal' if content == 1.0 else 'binary64',
            'reason': None, 'capacity': 'prior_max_normalized_possibility',
            'thresholds': certificate['thresholds']}


def run_sequence(kernels, context=None):
    context = Context() if context is None else context
    kernels = tuple(kernels)
    if any(k.frame_version != context.frame_version for k in kernels):
        raise ValueError('Kernel refers to another assessment frame')
    raw = dict.fromkeys(DOMAIN, 1.0)
    first = assessment(raw, context)
    first.update({'stage': 0, 'accepted_evidence_ids': [], 'retained_evidence_ids': [], 'incoming_id': None, 'incoming_kind': None,
                  'information': None, 'signed_width_reduction': None, 'local_surprisal': None,
                  'raw_impossibility': None if first['raw'] is None else [0.0]*len(DOMAIN),
                  'incremental_deformation': None, 'exclusion_ledger': []})
    rows, accepted = [first], {}
    exclusions = []
    for stage, kernel in enumerate(kernels, 1):
        if kernel.evidence_id in accepted:
            if accepted[kernel.evidence_id] != kernel:
                raise ValueError('Evidence identity reused with different content')
            raise ValueError('Same evidence object already accepted; do not count another information update')
        accepted[kernel.evidence_id] = kernel
        if not context.calibration_available:
            posterior = assessment(raw, context)
            info = {'aggregate_surprisal': None, 'information_content': None, 'reason': 'Calibration unavailable', 'thresholds': None}
            deformation, psi, phi = None, None, None
        else:
            prior = dict(raw)
            info = information(prior, kernel)
            raw = contract(DOMAIN, (kernel,), prior)
            if kernel.kind == 'hard':
                exclusions.append({'evidence_id': kernel.evidence_id,
                    'excluded_ids': [i for i, h in enumerate(DOMAIN) if kernel.compatibility(h) == 0],
                    'newly_excluded_ids': [i for i, h in enumerate(DOMAIN) if prior[h] > 0 and raw[h] == 0],
                    'authorization': 'Stipulated synthetic exact restriction; no empirical exclusion rule'})
            posterior = assessment(raw, context)
            deformation = [finite_deformation(prior[h], kernel.compatibility(h)) for h in DOMAIN]
            psi = [log_grade(kernel.compatibility(h)) for h in DOMAIN]
            phi = [log_grade(raw[h]) for h in DOMAIN]
        before, after = rows[-1]['event'], posterior['event']
        posterior.update({'stage': stage, 'accepted_evidence_ids': list(accepted) if context.calibration_available else [],
                          'retained_evidence_ids': list(accepted),
                          'incoming_id': kernel.evidence_id, 'incoming_kind': kernel.kind,
                          'information': info, 'signed_width_reduction': None if before is None or after is None else before['width']-after['width'],
                          'local_surprisal': psi, 'raw_impossibility': phi,
                          'incremental_deformation': deformation, 'exclusion_ledger': list(exclusions)})
        rows.append(posterior)
    return rows


SCALING_NORMALIZED_TOLERANCE = 1e-12


def scale_raw(raw, factor):
    """Diagnostic scaling with a certified binary64 normalized-shape guard.

    Reject support loss OR a normalized-coordinate error exceeding the declared
    1e-12 absolute tolerance. Exact rational comparisons assess the represented
    inputs/results, so severe subnormal rounding cannot evade a float tolerance.
    This guard qualifies a diagnostic representation, not an evidence rule.
    """
    if not isfinite(factor) or not 0 < factor <= 1:
        raise ValueError('Diagnostic scale must be finite and in (0,1]')
    if not raw or any(not isfinite(v) or not 0 <= v <= 1 for v in raw.values()):
        raise ValueError('Diagnostic scaling requires a nonempty valid raw field')
    result = {h: v*factor for h, v in raw.items()}
    if any(raw[h] > 0 and result[h] == 0 for h in raw):
        raise ValueError('Positive raw scaling underflows; use log or higher precision')
    peak = max(raw.values())
    if peak == 0:
        return result  # Both fields remain total contradiction; no normalization.
    result_peak = max(result.values())
    tolerance = Fraction(str(SCALING_NORMALIZED_TOLERANCE))
    for h in raw:
        before = Fraction.from_float(raw[h]) / Fraction.from_float(peak)
        after = Fraction.from_float(result[h]) / Fraction.from_float(result_peak)
        if abs(after-before) > tolerance:
            raise ValueError('Raw scaling distorts normalized grades beyond 1e-12; use log or higher precision')
    return result
