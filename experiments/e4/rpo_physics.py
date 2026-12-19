"""
Physics-grounded co-orbital RPO dynamics and contact-attitude disturbance model
for the E4 JAS benchmark (remediated audit-verified version).

Coordinate frame: Rotating Radial-In-Track-Cross-Track (RIC) frame centered on
the target spacecraft in a circular GEO reference orbit.
  x: Radial (R, outward from Earth center)
  y: In-track (I, along target velocity vector)
  z: Cross-track (C, along target orbital angular momentum)

Units: meters (m), seconds (s), kilograms (kg), Newtons (N), radians (rad).
"""

from dataclasses import dataclass
from functools import lru_cache
import numpy as np
from scipy.stats import chi2

# Earth gravitational parameter (m^3/s^2) and GEO reference orbit
MU_EARTH = 3.986004418e14
R_GEO = 42_164_000.0  # m
N_GEO = float(np.sqrt(MU_EARTH / (R_GEO ** 3)))  # ~7.292115e-5 rad/s
T_GEO = float(2.0 * np.pi / N_GEO)  # ~86,164 s


@dataclass(frozen=True)
class TargetSpacecraft:
    """Representative 3-axis stabilized GEO communications satellite."""
    mass_kg: float = 2500.0
    inertia_kgm2: float = 3200.0           # Effective transverse principal inertia J_T
    rw_max_torque_nm: float = 0.20         # Reaction wheel control torque authority (N*m)
    rw_momentum_margin_nms: float = 15.0   # Reaction wheel momentum margin (N*m*s)
    pointing_crit_deg: float = 0.10        # Mission pointing requirement threshold (deg)
    pointing_loss_deg: float = 5.0         # Severe mission-loss pointing excursion (deg)
    contact_lever_arm_m: float = 2.0       # Effective contact moment arm (m)
    target_radius_m: float = 3.0           # Effective structural cross-section radius (m)
    restitution_e: float = 0.30            # Coefficient of restitution for grazing contact

    @property
    def pointing_crit_rad(self) -> float:
        return float(np.deg2rad(self.pointing_crit_deg))

    @property
    def pointing_loss_rad(self) -> float:
        return float(np.deg2rad(self.pointing_loss_deg))


@dataclass(frozen=True)
class ChaserProfile:
    """
    Physical and functional properties of a candidate chaser configuration.

    Separates cooperative low-velocity grappling/docking terminal guidance
    (grapple_guidance_sigma_m, pathway lambda_1) from uncooperative high-speed
    intercept terminal guidance (intercept_guidance_sigma_m, pathway lambda_2).
    """
    mass_kg: float
    dv_budget_mps: float
    has_grapple: bool
    control_torque_nm: float               # Attitude torque chaser can exert when grappled
    grapple_guidance_sigma_m: float        # 1-sigma terminal guidance for lambda_1 soft docking (m)
    intercept_guidance_sigma_m: float      # 1-sigma terminal guidance for lambda_2 uncooperative intercept (m)


def hcw_stm(t: float, n: float = N_GEO) -> np.ndarray:
    """
    Exact 6x6 Hill-Clohessy-Wiltshire state-transition matrix Phi(t) in RIC frame.
    State ordering: [x, y, z, vx, vy, vz].
    """
    nt = n * t
    c = np.cos(nt)
    s = np.sin(nt)

    phi_rr = np.array([
        [4.0 - 3.0 * c,       0.0, 0.0],
        [6.0 * (s - nt),      1.0, 0.0],
        [0.0,                 0.0, c],
    ])
    phi_rv = np.array([
        [s / n,                2.0 * (1.0 - c) / n,            0.0],
        [2.0 * (c - 1.0) / n,  (4.0 * s - 3.0 * nt) / n,       0.0],
        [0.0,                  0.0,                            s / n],
    ])
    phi_vr = np.array([
        [3.0 * n * s,          0.0, 0.0],
        [6.0 * n * (c - 1.0),  0.0, 0.0],
        [0.0,                  0.0, -n * s],
    ])
    phi_vv = np.array([
        [c,                    2.0 * s,       0.0],
        [-2.0 * s,             4.0 * c - 3.0, 0.0],
        [0.0,                  0.0,           c],
    ])
    return np.block([[phi_rr, phi_rv], [phi_vr, phi_vv]])


@lru_cache(maxsize=32)
def _precompute_hcw_operators(
    horizon_s: float,
    n_grid: int,
    n: float,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Precompute linear HCW targeting operators over non-singular transfer times
    tf in [1800 s, horizon_s]:
      v0_plus(tf) = A(tf) @ r0,  where A(tf) = -Phi_rv(tf)^{-1} Phi_rr(tf)
      v_f(tf)     = B(tf) @ r0,  where B(tf) = Phi_vr(tf) + Phi_vv(tf) @ A(tf)
    """
    t_grid = np.linspace(1800.0, horizon_s, n_grid)
    t_valid = []
    A_list = []
    B_list = []
    for tf in t_grid:
        phi = hcw_stm(float(tf), n=n)
        phi_rr = phi[:3, :3]
        phi_rv = phi[:3, 3:]
        phi_vr = phi[3:, :3]
        phi_vv = phi[3:, 3:]
        if abs(np.linalg.det(phi_rv)) < 1e-6:
            continue
        A = np.linalg.solve(phi_rv, -phi_rr)
        B = phi_vr + phi_vv @ A
        t_valid.append(float(tf))
        A_list.append(A)
        B_list.append(B)
    return np.array(t_valid), np.array(A_list), np.array(B_list)


def solve_hcw_contact_transfers(
    x0: np.ndarray,
    horizon_s: float = 86_400.0,
    n_grid: int = 36,
    n: float = N_GEO,
) -> dict:
    """
    Compute minimum-delta-v HCW transfers from initial RIC state x0 to contact (r_f = 0)
    within the prospective horizon [1800 s, horizon_s].
    """
    t_valid, A_ops, B_ops = _precompute_hcw_operators(float(horizon_s), int(n_grid), float(n))
    r0 = x0[:3]
    v0 = x0[3:]

    v0_plus = np.einsum("tij,j->ti", A_ops, r0)
    dv1 = v0_plus - v0[None, :]
    dv1_norms = np.linalg.norm(dv1, axis=1)

    vf = np.einsum("tij,j->ti", B_ops, r0)
    vimp_norms = np.linalg.norm(vf, axis=1)

    dv_l1_all = dv1_norms + vimp_norms
    idx1 = int(np.argmin(dv_l1_all))
    idx2 = int(np.argmin(dv1_norms))

    return {
        "dv_l1_mps": float(dv_l1_all[idx1]),
        "tf_l1_s": float(t_valid[idx1]),
        "dv_l2_mps": float(dv1_norms[idx2]),
        "vimp_l2_mps": float(vimp_norms[idx2]),
        "tf_l2_s": float(t_valid[idx2]),
    }


def solve_hcw_contact_transfers_batch(
    X: np.ndarray,
    horizon_s: float = 86_400.0,
    n_grid: int = 36,
    n: float = N_GEO,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Vectorized batch HCW contact transfer solver for array X of shape (M, 6).
    Returns (dv_l1, dv_l2, vimp_l2), each of shape (M,).
    """
    _, A_ops, B_ops = _precompute_hcw_operators(float(horizon_s), int(n_grid), float(n))
    R0 = X[:, :3]  # (M, 3)
    V0 = X[:, 3:]  # (M, 3)

    # (M, T, 3)
    v0_plus = np.einsum("tij,mj->mti", A_ops, R0)
    dv1 = v0_plus - V0[:, None, :]
    dv1_norms = np.linalg.norm(dv1, axis=2)  # (M, T)

    vf = np.einsum("tij,mj->mti", B_ops, R0)
    vimp_norms = np.linalg.norm(vf, axis=2)  # (M, T)

    dv_l1_all = dv1_norms + vimp_norms
    dv_l1 = np.min(dv_l1_all, axis=1)
    idx2 = np.argmin(dv1_norms, axis=1)
    rows = np.arange(X.shape[0])
    dv_l2 = dv1_norms[rows, idx2]
    vimp_l2 = vimp_norms[rows, idx2]
    return dv_l1, dv_l2, vimp_l2


def evaluate_contact_attitude_effect(
    pathway: str,
    chaser: ChaserProfile,
    target: TargetSpacecraft,
    v_imp_mps: float = 0.0,
) -> dict:
    """
    Evaluate physical-functional witness for deliberate attitude-pointing degradation
    via mechanical contact on pathway lambda_1 or lambda_2.
    """
    if pathway == "lambda_1":
        guidance_ok = chaser.grapple_guidance_sigma_m <= target.target_radius_m
        torque_margin = chaser.control_torque_nm - target.rw_max_torque_nm
        feasible = bool(chaser.has_grapple and guidance_ok and torque_margin > 0.0)
        if not feasible:
            return {
                "feasible": False,
                "pointing_peak_deg": 0.0,
                "severity": 0.0,
                "delta_L_nms": 0.0,
            }
        severity = float(np.clip(torque_margin / (2.0 * target.rw_max_torque_nm), 0.25, 1.0))
        return {
            "feasible": True,
            "pointing_peak_deg": target.pointing_loss_deg * severity,
            "severity": severity,
            "delta_L_nms": float(np.inf),
        }

    elif pathway == "lambda_2":
        guidance_ok = chaser.intercept_guidance_sigma_m <= target.target_radius_m
        m_eff = (chaser.mass_kg * target.mass_kg) / (chaser.mass_kg + target.mass_kg)
        delta_p = (1.0 + target.restitution_e) * m_eff * max(float(v_imp_mps), 0.0)
        delta_L = target.contact_lever_arm_m * delta_p

        theta_peak_rad = (delta_L ** 2) / (2.0 * target.inertia_kgm2 * target.rw_max_torque_nm)
        theta_peak_deg = float(np.rad2deg(theta_peak_rad))
        rw_saturated = delta_L > target.rw_momentum_margin_nms

        feasible = bool(
            guidance_ok and (rw_saturated or theta_peak_rad > target.pointing_crit_rad)
        )
        if not feasible:
            severity = 0.0
        elif rw_saturated:
            severity = 1.0
        else:
            severity = float(np.clip(theta_peak_rad / target.pointing_loss_rad, 0.0, 1.0))

        return {
            "feasible": feasible,
            "pointing_peak_deg": theta_peak_deg,
            "severity": severity,
            "delta_L_nms": float(delta_L),
        }

    raise ValueError(f"Unknown pathway: {pathway}")


def chi2_possibility_from_mahalanobis(d2: float, dof: int = 6) -> float:
    """
    Exact Dubois-Prade / chi-square probability-to-possibility transform for a
    d-dimensional Gaussian state estimate:
      pi(x) = 1 - F_{chi^2_d}(d^2(x))
    Guarantees P(A) <= Pi(A) = sup_{x in A} pi(x) for every measurable set A.
    """
    return float(np.clip(chi2.sf(max(float(d2), 0.0), df=dof), 0.0, 1.0))


def compute_orbital_opportunity_kernels(
    x_hat: np.ndarray,
    P0: np.ndarray,
    dv_budget_mps: float,
    horizon_s: float = 86_400.0,
    n_samples: int = 200,
    n_grid: int = 36,
    rng: np.random.Generator | None = None,
) -> dict:
    """
    Derive physical Opportunity compatibility kernels (for TEAG) and Monte Carlo
    reachability probabilities (for Bayesian / Reachable-Domain / DST baselines)
    directly from the noisy RIC state estimate (x_hat, P0) via HCW transfers.
    """
    if rng is None:
        rng = np.random.default_rng(0)

    P0_inv = np.linalg.inv(P0)
    mc_draws = rng.multivariate_normal(x_hat, P0, size=n_samples)
    samples = np.vstack([x_hat[None, :], mc_draws])

    dv_l1_arr, dv_l2_arr, vimp_l2_arr = solve_hcw_contact_transfers_batch(
        samples, horizon_s=horizon_s, n_grid=n_grid
    )

    l1_ok = dv_l1_arr <= dv_budget_mps
    l2_ok = dv_l2_arr <= dv_budget_mps

    diffs = samples - x_hat[None, :]
    d2_all = np.einsum("mi,ij,mj->m", diffs, P0_inv, diffs)

    # Map each draw to discrete Opportunity state
    states = np.where(
        l1_ok & l2_ok,
        "O_both",
        np.where(l1_ok, "O_l1_only", np.where(l2_ok, "O_l2_only", "O_none")),
    )

    # Conservative tail floor from maximum observed Mahalanobis distance (no arbitrary 0.01 cap)
    max_observed_d2 = float(np.max(d2_all[1:])) if n_samples > 0 else 12.0
    tail_floor = chi2_possibility_from_mahalanobis(max_observed_d2, dof=6)

    kappa_o = {}
    probs_o = {}
    median_vimp = {}
    for st in ("O_none", "O_l1_only", "O_l2_only", "O_both"):
        mask_all = states == st
        mask_mc = states[1:] == st
        if np.any(mask_all):
            kappa_o[st] = chi2_possibility_from_mahalanobis(float(np.min(d2_all[mask_all])), dof=6)
            median_vimp[st] = float(np.median(vimp_l2_arr[mask_all]))
        else:
            kappa_o[st] = tail_floor
            median_vimp[st] = 0.0
        probs_o[st] = float(np.mean(mask_mc))

    # Normalize so nominal-compatible state achieves 1.0 (exact at x_hat where d2 = 0)
    peak = max(kappa_o.values())
    if peak > 0.0:
        kappa_o = {k: v / peak for k, v in kappa_o.items()}

    l1_mc = l1_ok[1:]
    l2_mc = l2_ok[1:]
    vimp_reachable = vimp_l2_arr[1:][l2_mc]
    vimp_est = float(np.median(vimp_reachable)) if len(vimp_reachable) > 0 else float(np.median(vimp_l2_arr[1:]))

    return {
        "kappa_o": kappa_o,
        "probs_o": probs_o,
        "p_l1": float(np.mean(l1_mc)),
        "p_l2": float(np.mean(l2_mc)),
        "p_any": float(np.mean(l1_mc | l2_mc)),
        "dv_l1_median": float(np.median(dv_l1_arr[1:])),
        "dv_l2_median": float(np.median(dv_l2_arr[1:])),
        "vimp_l2_est": vimp_est,
        "median_vimp": median_vimp,
        "tail_floor": tail_floor,
    }
