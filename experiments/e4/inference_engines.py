"""
Evidential inference engines for the E4 physics-grounded RPO benchmark
(remediated audit-verified version):
  1. Joint IOC-TEAG (proposed): provenance-aware possibilistic contraction on
     the joint physical-functional-intentional domain J_B with paired Choquet
     evaluation on pointing-degradation severity f(h).
  2. Flat IOC-TEAG (ablation): ignores pathway-witness compatibility.
  3. Baseline B1: Reachable-Domain physical-only metric (Zhang et al. style).
  4. Baseline B2: Vanilla 32-state joint-frame Dempster-Shafer fusion using
     Dempster's rule without provenance deduplication (reports Bel, Pl, K_DST).
  5. Baseline B3-Flat: Factorized Flat-IOC Bayesian baseline (no pathway coupling).
  6. Baseline B3-Joint: Pathway-coupled 32-state Joint Bayesian baseline on J_B
     (exact Bayes updating without provenance deduplication, uniform prior when
     Intent is absent).
"""

from dataclasses import dataclass
import numpy as np

O_STATES = ("O_none", "O_l1_only", "O_l2_only", "O_both")
C_STATES = ("C_none", "C_grapple_only", "C_impulse_only", "C_both")
I_STATES = ("I_benign", "I_harmful")

JOINT_DOMAIN = [
    (o, c, i)
    for o in O_STATES
    for c in C_STATES
    for i in I_STATES
]


def is_joint_threat(h: tuple[str, str, str]) -> bool:
    """Mechanism-specific joint event T: common pathway witness + harmful intent."""
    o, c, i = h
    if i != "I_harmful":
        return False
    l1_compat = (o in ("O_l1_only", "O_both")) and (c in ("C_grapple_only", "C_both"))
    l2_compat = (o in ("O_l2_only", "O_both")) and (c in ("C_impulse_only", "C_both"))
    return l1_compat or l2_compat


def is_flat_threat(h: tuple[str, str, str]) -> bool:
    """Flat IOC predicate ignoring pathway-witness compatibility."""
    o, c, i = h
    return (o != "O_none") and (c != "C_none") and (i == "I_harmful")


def severity_concern_function(
    h: tuple[str, str, str],
    sev_l1: float,
    sev_l2: float,
) -> float:
    """
    Bounded physical concern function f: J_B -> [0, 1] measuring expected
    attitude-pointing degradation severity for coherent threat configurations.
    """
    if not is_joint_threat(h):
        return 0.0
    o, c, _ = h
    s1 = sev_l1 if (o in ("O_l1_only", "O_both") and c in ("C_grapple_only", "C_both")) else 0.0
    s2 = sev_l2 if (o in ("O_l2_only", "O_both") and c in ("C_impulse_only", "C_both")) else 0.0
    return float(max(s1, s2))


@dataclass(frozen=True)
class EvidenceRecord:
    """Provenance-tagged evidence record supplying a compatibility kernel on J_B."""
    record_id: str
    source_root: str
    dimension: str        # 'O', 'C', 'I', or 'OC'
    kernel: np.ndarray    # length len(JOINT_DOMAIN), values in [0, 1]
    authorized: bool = True


def expand_marginal_kernel(dimension: str, grade_map: dict[str, float]) -> np.ndarray:
    """Lift a component-level compatibility dictionary onto the 32-state joint domain J_B."""
    dim_idx = {"O": 0, "C": 1, "I": 2}[dimension]
    arr = np.ones(len(JOINT_DOMAIN), dtype=float)
    for idx, h in enumerate(JOINT_DOMAIN):
        arr[idx] = float(np.clip(grade_map[h[dim_idx]], 0.0, 1.0))
    return arr


def paired_choquet_integral(
    pi_hat: np.ndarray,
    f_vals: np.ndarray,
) -> tuple[float, float]:
    """
    Exact finite paired Choquet integrals (lower wrt necessity N_E, upper wrt
    possibility Pi_E) for a bounded nonnegative function f: J_B -> [0, 1].
    """
    levels = np.unique(np.concatenate([[0.0], np.sort(f_vals)]))
    c_low = 0.0
    c_high = 0.0
    for k in range(len(levels) - 1):
        t_low = levels[k]
        t_high = levels[k + 1]
        dt = t_high - t_low
        if dt <= 0.0:
            continue
        mask = f_vals >= t_high - 1e-15
        pi_set = float(np.max(pi_hat[mask])) if np.any(mask) else 0.0
        comp_mask = ~mask
        n_set = 1.0 - (float(np.max(pi_hat[comp_mask])) if np.any(comp_mask) else 0.0)
        c_low += n_set * dt
        c_high += pi_set * dt
    return float(c_low), float(c_high)


def run_teag_inference(
    records: list[EvidenceRecord],
    event_mask: np.ndarray,
    f_vals: np.ndarray | None = None,
    conflict_threshold: float = 0.25,
) -> dict:
    """
    Execute order-independent, provenance-aware TEAG min-contraction on J_B.

    Multiple authorized records sharing the same (source_root, dimension) are
    first consolidated via conservative elementwise max (disjunctive envelope),
    which is strictly order-independent and exactly idempotent for duplicate
    copies from a single root, before min-contraction across distinct roots.
    """
    n_states = len(JOINT_DOMAIN)
    by_root: dict[tuple[str, str], list[np.ndarray]] = {}
    for rec in records:
        if not rec.authorized:
            continue
        by_root.setdefault((rec.source_root, rec.dimension), []).append(rec.kernel)

    raw = np.ones(n_states, dtype=float)
    active_roots = 0
    deduplicated_count = 0
    for _, kernels in by_root.items():
        if len(kernels) > 1:
            deduplicated_count += len(kernels) - 1
            consolidated = np.maximum.reduce(kernels)
        else:
            consolidated = kernels[0]
        raw = np.minimum(raw, consolidated)
        active_roots += 1

    raw_peak = float(np.max(raw))
    if raw_peak <= 0.0:
        return {
            "raw_peak": 0.0,
            "Pi": np.nan,
            "N": np.nan,
            "W": np.nan,
            "choquet_low": np.nan,
            "choquet_high": np.nan,
            "high_conflict": True,
            "withheld": True,
            "active_roots": active_roots,
            "deduplicated": deduplicated_count,
        }

    pi_hat = raw / raw_peak
    pi_T = float(np.max(pi_hat[event_mask])) if np.any(event_mask) else 0.0
    pi_Tc = float(np.max(pi_hat[~event_mask])) if np.any(~event_mask) else 0.0
    n_T = 1.0 - pi_Tc
    w_T = pi_T - n_T

    if f_vals is not None:
        c_low, c_high = paired_choquet_integral(pi_hat, f_vals)
    else:
        c_low, c_high = n_T, pi_T

    return {
        "raw_peak": raw_peak,
        "Pi": pi_T,
        "N": n_T,
        "W": w_T,
        "choquet_low": c_low,
        "choquet_high": c_high,
        "high_conflict": bool(raw_peak < conflict_threshold),
        "withheld": False,
        "active_roots": active_roots,
        "deduplicated": deduplicated_count,
    }


# ---------------------------------------------------------------------------
# External Baselines
# ---------------------------------------------------------------------------

def _dempster_combine_joint(
    m1: list[tuple[frozenset[int], float]],
    m2: list[tuple[frozenset[int], float]],
) -> tuple[list[tuple[frozenset[int], float]], float]:
    """Exact Dempster's rule of combination on focal sets over J_B."""
    accum: dict[frozenset[int], float] = {}
    K = 0.0
    for A, w1 in m1:
        for B, w2 in m2:
            w = w1 * w2
            if w <= 0.0:
                continue
            inter = A & B
            if not inter:
                K += w
            else:
                accum[inter] = accum.get(inter, 0.0) + w
    if K >= 1.0 - 1e-12:
        return [(frozenset(range(len(JOINT_DOMAIN))), 1.0)], 1.0
    norm = 1.0 - K
    combined = [(fs, w / norm) for fs, w in accum.items() if w > 1e-15]
    return combined, float(K)


def make_joint_bba_from_subset(
    support_mask: np.ndarray,
    mass_support: float,
    mass_complement: float = 0.0,
) -> list[tuple[frozenset[int], float]]:
    """Construct a valid BBA over J_B with focal sets {A, A^c, J_B}."""
    all_idx = frozenset(range(len(JOINT_DOMAIN)))
    pos = frozenset(int(i) for i in np.where(support_mask)[0])
    neg = all_idx - pos
    mass_u = max(0.0, 1.0 - mass_support - mass_complement)
    out = []
    if mass_support > 0.0 and pos:
        out.append((pos, float(mass_support)))
    if mass_complement > 0.0 and neg:
        out.append((neg, float(mass_complement)))
    if mass_u > 0.0:
        out.append((all_idx, float(mass_u)))
    return out


def make_orbital_partition_bba(
    probs_o: dict[str, float],
    reliability: float = 0.95,
) -> list[tuple[frozenset[int], float]]:
    """
    Construct a fair orbital BBA directly from the empirical MC probability
    partition over the four mutually exclusive Opportunity states, discounted
    only by declared sensor reliability (no ad-hoc 0.85 multiplier).
    """
    all_idx = frozenset(range(len(JOINT_DOMAIN)))
    out = []
    for o_st, p in probs_o.items():
        m = float(reliability * p)
        if m > 1e-12:
            fs = frozenset(idx for idx, h in enumerate(JOINT_DOMAIN) if h[0] == o_st)
            out.append((fs, m))
    vac = max(0.0, 1.0 - sum(w for _, w in out))
    if vac > 1e-12:
        out.append((all_idx, float(vac)))
    return out


def run_dempster_shafer_baseline(
    bbas: list[list[tuple[frozenset[int], float]]],
    event_mask: np.ndarray,
) -> dict:
    """
    Baseline B2: Vanilla 32-state joint-frame Dempster-Shafer evidential fusion
    over J_B (sequential Dempster's rule without shared-root deduplication).
    """
    all_idx = frozenset(range(len(JOINT_DOMAIN)))
    target_set = frozenset(int(i) for i in np.where(event_mask)[0])

    cur: list[tuple[frozenset[int], float]] = [(all_idx, 1.0)]
    max_K = 0.0
    for bba in bbas:
        cur, K = _dempster_combine_joint(cur, bba)
        max_K = max(max_K, K)

    bel_T = sum(w for fs, w in cur if fs.issubset(target_set))
    pl_T = sum(w for fs, w in cur if not fs.isdisjoint(target_set))
    return {
        "Bel": float(bel_T),
        "Pl": float(pl_T),
        "W": float(pl_T - bel_T),
        "max_K": float(max_K),
    }


def run_bayesian_baselines(
    o_likelihoods: list[dict[str, float]],
    c_probs: dict[str, float],
    i_likelihoods: list[dict[str, float]],
    joint_mask: np.ndarray,
    flat_mask: np.ndarray,
) -> dict:
    """
    Exact Bayesian baselines on J_B with uniform prior over unobserved channels,
    properly ingesting ALL sensors (including S5 faulty optical sensor and 3x
    duplicated intent reports via standard Bayes updating without deduplication):
      - P_flat:  Factorized Flat-IOC posterior P(O != none, C != none, I = harmful)
      - P_joint: Pathway-coupled Joint Bayesian posterior P(T) on J_B
    """
    # Posterior over O from sequential Bayes updates starting from uniform prior
    p_o = {k: 1.0 / len(O_STATES) for k in O_STATES}
    for lik in o_likelihoods:
        for k in O_STATES:
            p_o[k] *= max(float(lik[k]), 1e-6)
        s = sum(p_o.values())
        p_o = {k: v / s for k, v in p_o.items()}

    # Normalize C posterior
    s_c = sum(max(float(c_probs[k]), 1e-6) for k in C_STATES)
    p_c = {k: max(float(c_probs[k]), 1e-6) / s_c for k in C_STATES}

    # Posterior over I starting from uniform 0.5/0.5 prior
    p_i = {k: 0.5 for k in I_STATES}
    for lik in i_likelihoods:
        for k in I_STATES:
            p_i[k] *= max(float(lik[k]), 1e-6)
        s = sum(p_i.values())
        p_i = {k: v / s for k, v in p_i.items()}

    joint_probs = np.array([p_o[o] * p_c[c] * p_i[i] for (o, c, i) in JOINT_DOMAIN], dtype=float)
    joint_probs /= np.sum(joint_probs)

    return {
        "P_flat": float(np.sum(joint_probs[flat_mask])),
        "P_joint": float(np.sum(joint_probs[joint_mask])),
        "p_o_any": float(1.0 - p_o["O_none"]),
        "p_i_harm": float(p_i["I_harmful"]),
    }
