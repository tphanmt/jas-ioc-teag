"""Complete executable Phase P3A O-1 ballistic kinematic characterization workflow (v0.6.6).

Enforces:
- Dual investigator approval (source-specific permission + P3A execution) + passed validation gate
- Mandatory investigator-manifest SHA-256 bindings for GP CSV, frozen registry, and sealed protocol
  (caller-supplied expected hashes may only add redundant checks, never override manifest bindings)
- Executable protocol contract check against sealed base_freeze_protocol_v0_4_1.json
- Complete frozen coverage: Primary 96h P1 + Secondary 96h S1 & S2, Secondary 72h
  H3-FIXED-17-20-candidate-v1 (4 cutoffs + 6 within-event pairs), matched-cutoff H1-H3,
  separate conditional authorization for H3-SUB24-1..4, Test S1 diagnostic, and catalog consistency.
Never evaluates O-2 contact feasibility, C-2, K-1, Intent, or numerical TEAG.
"""
import csv
from datetime import datetime, timedelta, timezone
from hashlib import sha256
from itertools import combinations
import json
import math
from pathlib import Path
import sys

import numpy as np
import sgp4
from sgp4.api import Satrec, WGS72, jday

MU_KM3_S2 = 398600.4418
LEADS_DAYS = [0.25, 0.5, 1.0, 2.0, 3.0, 5.0, 7.0, 10.0, 14.0]
THRESHOLDS_KM = [1.0, 5.0, 25.0]
REQUIRED_CSV_COLUMNS = {"NORAD_CAT_ID", "GP_ID", "EPOCH", "CREATION_DATE", "TLE_LINE1", "TLE_LINE2"}
WORKFLOW_VERSION = "H3-p3a-exec-ready/0.6.7-rc2"
REAL_H3_CSV_SHA256 = "6b9d572e15e7425665b79e78050478faa437f19af610082080515a7947bc4fe4"

NON_EVALUATED_DOWNSTREAM = {
    "phase": "P3A_O1_kinematic_characterization_only",
    "o2_status": "not_evaluated_in_P3A",
    "c2_status": "not_evaluated_in_P3A",
    "k1_status": "not_evaluated_in_P3A",
    "intent_status": "not_evaluated_in_P3A",
    "numerical_teag_status": "not_evaluated_in_P3A",
    "review_independence": "author_adjudicated_non_independent",
    "independent_human_review_performed": False,
    "strict_independent_capture_branch_S_B": "not_executable_unresolved_availability",
}


def parse_utc(s):
    if isinstance(s, datetime):
        return s.astimezone(timezone.utc)
    s = s.strip().replace(" ", "T")
    if s.endswith("Z"):
        s = s[:-1] + "+00:00"
    d = datetime.fromisoformat(s)
    return (d.replace(tzinfo=timezone.utc) if d.tzinfo is None else d).astimezone(timezone.utc)


def iso_z(d):
    return d.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


def dt_to_jd_fr(dt_list):
    jds = np.empty(len(dt_list), dtype=np.float64)
    frs = np.empty(len(dt_list), dtype=np.float64)
    for i, d in enumerate(dt_list):
        sec = d.second + d.microsecond * 1e-6
        jds[i], frs[i] = jday(d.year, d.month, d.day, d.hour, d.minute, sec)
    return jds, frs


def make_satrec(rec):
    if rec.get("TLE_LINE1") and rec.get("TLE_LINE2"):
        return Satrec.twoline2rv(rec["TLE_LINE1"].strip(), rec["TLE_LINE2"].strip(), WGS72)
    if rec.get("satrec") is not None:
        return rec["satrec"]
    raise ValueError("Record lacks TLE_LINE1/TLE_LINE2 or synthetic satrec")


def select_snapshot(rows, cutoff_utc, norad_id, naive_epoch_only=False):
    cut = parse_utc(cutoff_utc)
    eligible, leaked = [], []
    for r in rows:
        if int(r["NORAD_CAT_ID"]) != int(norad_id):
            continue
        ep = parse_utc(r["EPOCH"])
        cr = parse_utc(r["CREATION_DATE"])
        if ep <= cut:
            if naive_epoch_only or cr <= cut:
                eligible.append((ep, cr, r))
            else:
                leaked.append((ep, cr, r))
    by_ep = {}
    for ep, cr, r in eligible:
        if ep not in by_ep or cr > by_ep[ep][0]:
            by_ep[ep] = (cr, r)
    deduped = [(ep, cr, r) for ep, (cr, r) in sorted(by_ep.items(), key=lambda kv: kv[0])]
    sel = deduped[-1] if deduped else None
    return {
        "norad_cat_id": int(norad_id),
        "cutoff_utc": iso_z(cut),
        "naive_epoch_only": bool(naive_epoch_only),
        "snapshot_status": "valid" if sel is not None else "invalid_or_withheld_no_eligible_record",
        "eligible_row_count": len(eligible),
        "eligible_unique_epoch_count": len(deduped),
        "leaked_post_cutoff_creation_count": len(leaked),
        "selected_gp_id": str(sel[2]["GP_ID"]) if sel else None,
        "selected_epoch_utc": iso_z(sel[0]) if sel else None,
        "selected_creation_utc": iso_z(sel[1]) if sel else None,
        "selected_record": sel[2] if sel else None,
    }


def public_snapshot_summary(snap):
    return {k: v for k, v in snap.items() if k != "selected_record"}


def compute_teme_ric_kinematics(ra, va, rb, vb):
    """Pure analytical TEME separation and rotating-RIC relative-velocity kinematics."""
    ra = np.asarray(ra, dtype=np.float64)
    va = np.asarray(va, dtype=np.float64)
    rb = np.asarray(rb, dtype=np.float64)
    vb = np.asarray(vb, dtype=np.float64)
    dr = rb - ra
    dv = vb - va
    dist_km = np.linalg.norm(dr, axis=1)
    v_inert_m_s = 1000.0 * np.linalg.norm(dv, axis=1)
    h_vec = np.cross(ra, va)
    r_norm2 = np.sum(ra * ra, axis=1)[:, None]
    omega = h_vec / np.where(r_norm2 > 0, r_norm2, np.nan)
    v_local_m_s = 1000.0 * np.linalg.norm(dv - np.cross(omega, dr), axis=1)
    return dist_km, v_local_m_s, v_inert_m_s


def propagate_pair_teme_ric(sat_a, sat_b, dt_list):
    jds, frs = dt_to_jd_fr(dt_list)
    ea, ra, va = sat_a.sgp4_array(jds, frs)
    eb, rb, vb = sat_b.sgp4_array(jds, frs)
    valid = (ea == 0) & (eb == 0)
    ra = np.where(valid[:, None], ra, np.nan)
    va = np.where(valid[:, None], va, np.nan)
    rb = np.where(valid[:, None], rb, np.nan)
    vb = np.where(valid[:, None], vb, np.nan)
    dist_km, v_local_m_s, v_inert_m_s = compute_teme_ric_kinematics(ra, va, rb, vb)
    return {
        "dist_km": dist_km,
        "v_local_m_s": v_local_m_s,
        "v_inert_m_s": v_inert_m_s,
        "sgp4_error_count_a": int(np.sum(ea != 0)),
        "sgp4_error_count_b": int(np.sum(eb != 0)),
        "valid_samples": int(np.sum(valid)),
    }


def find_all_local_minima_indices(values):
    arr = np.asarray(values, dtype=np.float64)
    n = len(arr)
    if n == 0:
        return []
    if n == 1:
        return [0] if np.isfinite(arr[0]) else []
    mins = []
    if np.isfinite(arr[0]) and np.isfinite(arr[1]) and arr[0] < arr[1]:
        mins.append(0)
    for i in range(1, n - 1):
        if np.isfinite(arr[i]) and np.isfinite(arr[i - 1]) and np.isfinite(arr[i + 1]):
            if arr[i] <= arr[i - 1] and arr[i] < arr[i + 1]:
                mins.append(i)
    if np.isfinite(arr[-1]) and np.isfinite(arr[-2]) and arr[-1] < arr[-2]:
        mins.append(n - 1)
    if not mins and np.any(np.isfinite(arr)):
        mins.append(int(np.nanargmin(arr)))
    return mins


def uniform_time_grid(start_dt, end_dt, step_s):
    """Return every sample start_dt + k*step_s strictly inside half-open [start_dt, end_dt)."""
    if step_s <= 0:
        raise ValueError(f"step_s must be positive, got {step_s}")
    total_s = (end_dt - start_dt).total_seconds()
    if total_s <= 0:
        return []
    n_max = int(math.floor(total_s / step_s))
    pts = []
    for k in range(n_max + 1):
        t = start_dt + timedelta(seconds=k * step_s)
        if t < end_dt:
            pts.append(t)
    return pts


def evaluate_ballistic_window(sat_a, ep_a, sat_b, ep_b, start_utc, end_utc,
                              grid_step_s=60.0, refine_step_s=1.0, refine_half_min=30.0,
                              conv_grid_step_s=10.0, conv_refine_step_s=0.1,
                              thresholds_km=THRESHOLDS_KM):
    t0, t1 = parse_utc(start_utc), parse_utc(end_utc)
    grid = uniform_time_grid(t0, t1, grid_step_s)
    if not grid:
        return {
            "evaluation_status": "invalid_or_withheld_empty_time_grid",
            "interval_utc": [iso_z(t0), iso_z(t1)],
            "endpoint_convention": "[start,end)",
        }
    res = propagate_pair_teme_ric(sat_a, sat_b, grid)
    d_grid = res["dist_km"]
    if res["valid_samples"] == 0 or not np.any(np.isfinite(d_grid)):
        return {
            "evaluation_status": "invalid_or_withheld_sgp4_propagation_error",
            "interval_utc": [iso_z(t0), iso_z(t1)],
            "endpoint_convention": "[start,end)",
            "sgp4_error_counts": {"a": res["sgp4_error_count_a"], "b": res["sgp4_error_count_b"]},
            "samples_evaluated": len(grid),
            "valid_samples": res["valid_samples"],
        }

    min_idxs = find_all_local_minima_indices(d_grid)
    local_minima = []
    refine_err_a, refine_err_b, refine_zero_valid = 0, 0, 0
    for idx in min_idxs:
        t_c = grid[idx]
        r_start = max(t0, t_c - timedelta(minutes=refine_half_min))
        r_end = min(t1, t_c + timedelta(minutes=refine_half_min))
        fine_t = uniform_time_grid(r_start, r_end, refine_step_s)
        if not fine_t:
            fine_t = [t_c]
        rf = propagate_pair_teme_ric(sat_a, sat_b, fine_t)
        refine_err_a += rf["sgp4_error_count_a"]
        refine_err_b += rf["sgp4_error_count_b"]
        if rf["valid_samples"] == 0 or not np.any(np.isfinite(rf["dist_km"])):
            refine_zero_valid += 1
            continue
        kf = int(np.nanargmin(rf["dist_km"]))
        t_min = fine_t[kf]
        local_minima.append({
            "grid_index": int(idx),
            "grid_time_utc": iso_z(t_c),
            "grid_dist_km": round(float(d_grid[idx]), 6),
            "refined_time_utc": iso_z(t_min),
            "refined_dist_km": round(float(rf["dist_km"][kf]), 6),
            "v_rel_local_m_s": round(float(rf["v_local_m_s"][kf]), 6),
            "v_rel_inertial_m_s": round(float(rf["v_inert_m_s"][kf]), 6),
            "tle_age_a_hours": round((t_min - ep_a).total_seconds() / 3600.0, 4),
            "tle_age_b_hours": round((t_min - ep_b).total_seconds() / 3600.0, 4),
        })
    local_minima.sort(key=lambda m: m["refined_time_utc"])
    dedup_minima = []
    for m in local_minima:
        if dedup_minima and abs((parse_utc(m["refined_time_utc"]) - parse_utc(dedup_minima[-1]["refined_time_utc"])).total_seconds()) < 60.0:
            if m["refined_dist_km"] < dedup_minima[-1]["refined_dist_km"]:
                dedup_minima[-1] = m
        else:
            dedup_minima.append(m)

    if not dedup_minima:
        return {
            "evaluation_status": "withheld_partial_sgp4_errors",
            "interval_utc": [iso_z(t0), iso_z(t1)],
            "endpoint_convention": "[start,end)",
            "sgp4_error_counts": {
                "primary_grid": {"a": res["sgp4_error_count_a"], "b": res["sgp4_error_count_b"]},
                "local_refinement": {"a": refine_err_a, "b": refine_err_b, "zero_valid_passes": refine_zero_valid},
            },
            "samples_evaluated": len(grid),
            "valid_samples": res["valid_samples"],
            "global_minimum": None,
            "local_minima_count": 0,
            "all_local_minima": [],
        }

    global_min = min(dedup_minima, key=lambda m: m["refined_dist_km"])
    hours_60s = {
        str(u): round(float(np.sum(np.isfinite(d_grid) & (d_grid < u))) * (grid_step_s / 3600.0), 6)
        for u in thresholds_km
    }

    fine_full = uniform_time_grid(t0, t1, conv_grid_step_s)
    res_fine = propagate_pair_teme_ric(sat_a, sat_b, fine_full)
    d_fine = res_fine["dist_km"]
    hours_fine = {
        str(u): round(float(np.sum(np.isfinite(d_fine) & (d_fine < u))) * (conv_grid_step_s / 3600.0), 6)
        for u in thresholds_km
    }
    tg = parse_utc(global_min["refined_time_utc"])
    sub_t = uniform_time_grid(max(t0, tg - timedelta(seconds=10)), min(t1, tg + timedelta(seconds=10)), conv_refine_step_s)
    if not sub_t:
        sub_t = [tg]
    sub_res = propagate_pair_teme_ric(sat_a, sat_b, sub_t)
    sub_zero_valid = (sub_res["valid_samples"] == 0 or not np.any(np.isfinite(sub_res["dist_km"])))
    if sub_zero_valid:
        t_sub, d_sub = None, None
        delta_d_min, delta_t_min = None, None
    else:
        ks = int(np.nanargmin(sub_res["dist_km"]))
        t_sub = sub_t[ks]
        d_sub = float(sub_res["dist_km"][ks])
        delta_d_min = round(abs(global_min["refined_dist_km"] - d_sub), 6)
        delta_t_min = round(abs((tg - t_sub).total_seconds()), 4)

    any_err = (
        res["sgp4_error_count_a"] > 0 or res["sgp4_error_count_b"] > 0
        or res_fine["sgp4_error_count_a"] > 0 or res_fine["sgp4_error_count_b"] > 0
        or refine_err_a > 0 or refine_err_b > 0 or refine_zero_valid > 0
        or sub_res["sgp4_error_count_a"] > 0 or sub_res["sgp4_error_count_b"] > 0 or sub_zero_valid
    )
    return {
        "evaluation_status": "withheld_partial_sgp4_errors" if any_err else "valid",
        "interval_utc": [iso_z(t0), iso_z(t1)],
        "endpoint_convention": "[start,end)",
        "frames": {"inertial": "TEME", "local": "RIC_rotating_omega_h_over_r2"},
        "time_system": "UTC_JD_FR",
        "grid_step_seconds": grid_step_s,
        "refine_step_seconds": refine_step_s,
        "samples_evaluated": len(grid),
        "valid_samples": res["valid_samples"],
        "sgp4_error_counts": {
            "a": res["sgp4_error_count_a"],
            "b": res["sgp4_error_count_b"],
            "fine_grid_a": res_fine["sgp4_error_count_a"],
            "fine_grid_b": res_fine["sgp4_error_count_b"],
            "local_refinement_a": refine_err_a,
            "local_refinement_b": refine_err_b,
            "local_refinement_zero_valid_passes": refine_zero_valid,
            "sub_refinement_a": sub_res["sgp4_error_count_a"],
            "sub_refinement_b": sub_res["sgp4_error_count_b"],
            "sub_refinement_zero_valid": bool(sub_zero_valid),
        },
        "global_minimum": global_min,
        "local_minima_count": len(dedup_minima),
        "all_local_minima": dedup_minima,
        "proximity_duration_label": "numerical_sampling_estimate_not_continuous_time_bound",
        "proximity_hours_primary_grid": hours_60s,
        "convergence_check_CONV_1": {
            "fine_grid_step_seconds": conv_grid_step_s,
            "sub_refine_step_seconds": conv_refine_step_s,
            "sub_refine_status": "invalid_zero_valid_samples" if sub_zero_valid else "valid",
            "sub_refined_min_dist_km": round(d_sub, 6) if d_sub is not None else None,
            "sub_refined_min_time_utc": iso_z(t_sub) if t_sub is not None else None,
            "delta_d_min_km": delta_d_min,
            "delta_t_min_seconds": delta_t_min,
            "proximity_hours_fine_grid": hours_fine,
            "delta_proximity_hours": {
                str(u): round(abs(hours_60s[str(u)] - hours_fine[str(u)]), 6) for u in thresholds_km
            },
        },
    }


def quantile_type7(values, q):
    if not values:
        return None
    return float(np.quantile(np.asarray(values, dtype=np.float64), q, method="linear"))


def robust_z_scores(values):
    """Robust z-score with conservative, auditable zero-MAD/zero-IQR handling."""
    xs = [float(v) for v in values]
    if not xs:
        return {
            "scores": [], "median": None, "mad": None, "iqr": None, "scale": None,
            "zero_mad_fallback": False, "z_status": "empty",
            "conservative_flagged_indices": [],
        }
    med = quantile_type7(xs, 0.5)
    mad = quantile_type7([abs(v - med) for v in xs], 0.5)
    iqr = quantile_type7(xs, 0.75) - quantile_type7(xs, 0.25)
    if mad > 1e-12:
        scale = 1.4826 * mad
        return {
            "scores": [(v - med) / scale for v in xs],
            "median": med, "mad": mad, "iqr": iqr, "scale": scale,
            "zero_mad_fallback": False, "z_status": "ok_mad",
            "conservative_flagged_indices": [],
        }
    if iqr > 1e-12:
        scale = iqr / 1.3489795
        return {
            "scores": [(v - med) / scale for v in xs],
            "median": med, "mad": mad, "iqr": iqr, "scale": scale,
            "zero_mad_fallback": True, "z_status": "ok_iqr_fallback",
            "conservative_flagged_indices": [],
        }
    non_med = [i for i, v in enumerate(xs) if abs(v - med) > 1e-15]
    if not non_med:
        return {
            "scores": [0.0 for _ in xs],
            "median": med, "mad": mad, "iqr": iqr, "scale": 0.0,
            "zero_mad_fallback": True, "z_status": "constant_zero_dispersion",
            "conservative_flagged_indices": [],
        }
    return {
        "scores": [float("inf") if abs(v - med) > 1e-15 else 0.0 for v in xs],
        "median": med, "mad": mad, "iqr": iqr, "scale": 0.0,
        "zero_mad_fallback": True,
        "z_status": "degenerate_zero_dispersion_nonconstant_conservative_flag",
        "conservative_flagged_indices": non_med,
    }


def summarize_error_bin(errors_km, unique_base_count):
    n = len(errors_km)
    if n == 0:
        return {
            "n": 0, "n_unique_base": 0, "bin_status": "empty_no_interpolation",
            "p50_km": None, "p95_km": None, "p99_km": None,
        }
    status = "very_sparse_tail_unreliable" if n < 5 else ("sparse_n_lt_20" if n < 20 else "populated")
    return {
        "n": n,
        "n_unique_base": int(unique_base_count),
        "bin_status": status,
        "p50_km": round(quantile_type7(errors_km, 0.50), 6),
        "p95_km": round(quantile_type7(errors_km, 0.95), 6),
        "p99_km": round(quantile_type7(errors_km, 0.99), 6),
    }


def compute_catalog_consistency(rows, norad_ids, cal_start_utc="2026-04-01T00:00:00Z",
                                cal_end_utc="2026-09-01T00:00:00Z",
                                z_threshold=5.0, cluster_gap_days=1.5,
                                match_tol_days=0.25, leads_days=LEADS_DAYS):
    """Empirical catalog-to-catalog consistency residuals (NOT validated physical uncertainty bounds)."""
    t0, t1 = parse_utc(cal_start_utc), parse_utc(cal_end_utc)
    per_object = {}
    for nid in norad_ids:
        eligible = []
        for r in rows:
            if int(r["NORAD_CAT_ID"]) != int(nid):
                continue
            ep, cr = parse_utc(r["EPOCH"]), parse_utc(r["CREATION_DATE"])
            if t0 <= ep < t1 and cr < t1:
                eligible.append((ep, cr, r))
        by_ep = {}
        for ep, cr, r in eligible:
            if ep not in by_ep or cr > by_ep[ep][0]:
                by_ep[ep] = (cr, r)
        seq = [(ep, cr, r, make_satrec(r)) for ep, (cr, r) in sorted(by_ep.items(), key=lambda kv: kv[0])]

        da_list, di_list, rho_list, pair_meta = [], [], [], []
        skipped_short_dt, sgp4_pair_errors = 0, 0
        for k in range(1, len(seq)):
            ep_prev, _, _, s_prev = seq[k - 1]
            ep_curr, _, _, s_curr = seq[k]
            dt_days = (ep_curr - ep_prev).total_seconds() / 86400.0
            if dt_days < 1e-4:
                skipped_short_dt += 1
                continue
            a_prev = (MU_KM3_S2 / ((s_prev.no_kozai / 60.0) ** 2)) ** (1.0 / 3.0)
            a_curr = (MU_KM3_S2 / ((s_curr.no_kozai / 60.0) ** 2)) ** (1.0 / 3.0)
            da = a_curr - a_prev
            di = math.degrees(s_curr.inclo - s_prev.inclo)
            sec = ep_curr.second + ep_curr.microsecond * 1e-6
            jd, fr = jday(ep_curr.year, ep_curr.month, ep_curr.day, ep_curr.hour, ep_curr.minute, sec)
            e1, r1, _ = s_prev.sgp4(jd, fr)
            e2, r2, _ = s_curr.sgp4(jd, fr)
            if e1 != 0 or e2 != 0:
                sgp4_pair_errors += 1
                continue
            rho_norm = math.sqrt(sum((r1[m] - r2[m]) ** 2 for m in range(3))) / dt_days
            da_list.append(da)
            di_list.append(di)
            rho_list.append(rho_norm)
            pair_meta.append((ep_prev, ep_curr))

        z_da = robust_z_scores(da_list)
        z_di = robust_z_scores(di_list)
        z_rho = robust_z_scores(rho_list)

        flagged = []
        flag_counts = {"da": 0, "di": 0, "rho_norm": 0}
        cons_flags = {
            "da": len(z_da["conservative_flagged_indices"]),
            "di": len(z_di["conservative_flagged_indices"]),
            "rho_norm": len(z_rho["conservative_flagged_indices"]),
        }
        for i, (ep_p, ep_c) in enumerate(pair_meta):
            fda = abs(z_da["scores"][i]) > z_threshold
            fdi = abs(z_di["scores"][i]) > z_threshold
            frh = abs(z_rho["scores"][i]) > z_threshold
            if fda: flag_counts["da"] += 1
            if fdi: flag_counts["di"] += 1
            if frh: flag_counts["rho_norm"] += 1
            if fda or fdi or frh:
                flagged.append((ep_p, ep_c))

        clusters = []
        for s_dt, e_dt in flagged:
            if clusters and (s_dt - clusters[-1][1]).total_seconds() / 86400.0 <= cluster_gap_days:
                clusters[-1] = (clusters[-1][0], max(clusters[-1][1], e_dt))
            else:
                clusters.append((s_dt, e_dt))

        ep_secs = np.array([x[0].timestamp() for x in seq], dtype=np.float64)
        bins = {}
        diag = {
            "calibration_unique_epochs": len(seq),
            "consecutive_pairs_evaluated": len(pair_meta),
            "consecutive_pairs_skipped_short_dt": skipped_short_dt,
            "consecutive_pairs_sgp4_errors": sgp4_pair_errors,
            "z_status": {"da": z_da["z_status"], "di": z_di["z_status"], "rho_norm": z_rho["z_status"]},
            "zero_mad_fallbacks": {"da": z_da["zero_mad_fallback"], "di": z_di["zero_mad_fallback"], "rho_norm": z_rho["zero_mad_fallback"]},
            "conservative_zero_dispersion_flags_by_metric": cons_flags,
            "flagged_pairs_by_metric": flag_counts,
            "maneuver_cluster_count": len(clusters),
            "lead_pair_exclusions": {"tolerance_rejected": 0, "maneuver_overlap_excluded": 0, "sgp4_error_excluded": 0},
        }
        for L in leads_days:
            errs, bases = [], set()
            for k in range(len(seq)):
                target_s = ep_secs[k] + L * 86400.0
                j = int(np.searchsorted(ep_secs, target_s))
                if j >= len(seq):
                    j = len(seq) - 1
                if j > 0 and abs(ep_secs[j - 1] - target_s) < abs(ep_secs[j] - target_s):
                    j -= 1
                if j <= k or abs(ep_secs[j] - target_s) > match_tol_days * 86400.0:
                    diag["lead_pair_exclusions"]["tolerance_rejected"] += 1
                    continue
                t_k, t_j = seq[k][0], seq[j][0]
                if any(ce > t_k and cs < t_j for cs, ce in clusters):
                    diag["lead_pair_exclusions"]["maneuver_overlap_excluded"] += 1
                    continue
                sec = t_j.second + t_j.microsecond * 1e-6
                jd, fr = jday(t_j.year, t_j.month, t_j.day, t_j.hour, t_j.minute, sec)
                e1, r1, _ = seq[k][3].sgp4(jd, fr)
                e2, r2, _ = seq[j][3].sgp4(jd, fr)
                if e1 != 0 or e2 != 0:
                    diag["lead_pair_exclusions"]["sgp4_error_excluded"] += 1
                    continue
                errs.append(math.sqrt(sum((r1[m] - r2[m]) ** 2 for m in range(3))))
                bases.add(k)
            bins[str(L)] = summarize_error_bin(errs, len(bases))
        per_object[str(nid)] = {"bins": bins, "exclusion_diagnostics": diag}

    combined = {}
    if len(norad_ids) == 2:
        a, b = str(norad_ids[0]), str(norad_ids[1])
        for L in leads_days:
            ba, bb = per_object[a]["bins"][str(L)], per_object[b]["bins"][str(L)]
            row = {"n_a": ba["n"], "n_b": bb["n"], "status_a": ba["bin_status"], "status_b": bb["bin_status"]}
            for qk in ("p50_km", "p95_km", "p99_km"):
                va, vb = ba[qk], bb[qk]
                row[f"quadrature_{qk}"] = round(math.hypot(va, vb), 6) if (va is not None and vb is not None) else None
                row[f"linear_sum_{qk}"] = round(va + vb, 6) if (va is not None and vb is not None) else None
            combined[str(L)] = row

    return {
        "interpretation": "empirical_catalog_consistency_measure_not_validated_physical_uncertainty_bound",
        "zero_dispersion_policy": "conservative_nonconstant_flag_and_audit",
        "quantile_method": "Hyndman_Fan_Type_7_linear",
        "calibration_window_utc": [iso_z(t0), iso_z(t1)],
        "match_tolerance_days": match_tol_days,
        "maneuver_filter": {"z_threshold": z_threshold, "cluster_gap_days": cluster_gap_days},
        "per_object": per_object,
        "pairwise_combinations": combined,
    }


def check_p3a_contract(record, forbidden_tokens=None):
    for k, expected in NON_EVALUATED_DOWNSTREAM.items():
        if record.get(k) != expected:
            raise AssertionError(f"Contract mismatch on {k}: {record.get(k)!r} != {expected!r}")
    blob = json.dumps(record, sort_keys=True)
    for tok in (forbidden_tokens or []):
        if tok in blob:
            raise AssertionError(f"Forbidden token {tok!r} in P3A output")
    return True


def verify_sealed_protocol_contract(protocol, registry):
    """Executable contract check verifying exact frozen event IDs, bounds, cutoffs, and H1-H3 from sealed protocol."""
    ev_by_id = {e["id"]: e for e in protocol.get("event_definitions_preserved", [])}
    if "H3-FIXED-16-20-candidate-v1" not in ev_by_id or "H3-FIXED-17-20-candidate-v1" not in ev_by_id:
        raise ValueError("Sealed protocol missing required frozen event IDs")
    ev96 = ev_by_id["H3-FIXED-16-20-candidate-v1"]
    ev72 = ev_by_id["H3-FIXED-17-20-candidate-v1"]
    reg96 = registry.get("fixed_primary_event", {})
    if (reg96.get("id") != ev96["id"] or reg96.get("start") != ev96["start"] or reg96.get("end") != ev96["end"]):
        raise ValueError("Registry primary 96h event does not match sealed protocol")
    if ev72["start"] != "2026-10-17T00:00:00Z" or ev72["end"] != "2026-10-20T00:00:00Z":
        raise ValueError(f"Unexpected 72h event bounds: {ev72['start']}..{ev72['end']}")
    if len(ev96["cutoffs"]) != 3 or len(ev72["cutoffs"]) != 4:
        raise ValueError("Unexpected pre-window cutoff counts in sealed protocol")
    same_96 = [c for c in protocol.get("same_event_comparisons", []) if c["event_id"] == ev96["id"]]
    same_72 = [c for c in protocol.get("same_event_comparisons", []) if c["event_id"] == ev72["id"]]
    cross = protocol.get("cross_event_comparisons", [])
    if len(same_96) != 3 or len(same_72) != 6 or len(cross) != 3:
        raise ValueError(f"Protocol comparison counts mismatch: 96h={len(same_96)}, 72h={len(same_72)}, cross={len(cross)}")
    for c in cross:
        if c["events"] != [ev96["id"], ev72["id"]]:
            raise ValueError(f"Unexpected H1-H3 event pair in sealed protocol: {c['events']}")
    return {"ev96": ev96, "ev72": ev72, "same_96": same_96, "same_72": same_72, "cross": cross}


def _verify_bound_hash(label, actual_sha, manifest_sha, caller_sha=None):
    if not manifest_sha or not isinstance(manifest_sha, str) or len(manifest_sha) != 64:
        raise ValueError(f"Approval manifest missing valid 64-char SHA-256 binding for {label}")
    if actual_sha != manifest_sha:
        raise ValueError(f"{label} SHA-256 mismatch vs approved manifest: expected {manifest_sha}, got {actual_sha}")
    if caller_sha is not None and caller_sha != manifest_sha:
        raise ValueError(f"Caller-supplied {label} SHA-256 ({caller_sha}) conflicts with approved manifest ({manifest_sha})")


def _eval_cutoff_window(rows, norad_a, norad_b, cutoff_utc, start_utc, end_utc,
                        naive_epoch_only=False, grid_step_s=60.0, refine_step_s=1.0,
                        conv_grid_step_s=10.0, conv_refine_step_s=0.1):
    sa = select_snapshot(rows, cutoff_utc, norad_a, naive_epoch_only=naive_epoch_only)
    sb = select_snapshot(rows, cutoff_utc, norad_b, naive_epoch_only=naive_epoch_only)
    entry = {
        "cutoff_utc": iso_z(parse_utc(cutoff_utc)),
        "naive_epoch_only": bool(naive_epoch_only),
        "snapshot_a": public_snapshot_summary(sa),
        "snapshot_b": public_snapshot_summary(sb),
    }
    if sa["selected_record"] is None or sb["selected_record"] is None:
        entry["evaluation_status"] = "invalid_or_withheld_missing_snapshot"
        entry["kinematic"] = None
        return entry
    try:
        sat_a = make_satrec(sa["selected_record"])
        sat_b = make_satrec(sb["selected_record"])
    except Exception as exc:
        entry["evaluation_status"] = f"invalid_or_withheld_satrec_parse_error:{type(exc).__name__}"
        entry["kinematic"] = None
        return entry
    kin = evaluate_ballistic_window(
        sat_a, parse_utc(sa["selected_epoch_utc"]),
        sat_b, parse_utc(sb["selected_epoch_utc"]),
        start_utc, end_utc,
        grid_step_s=grid_step_s, refine_step_s=refine_step_s,
        conv_grid_step_s=conv_grid_step_s, conv_refine_step_s=conv_refine_step_s,
    )
    entry["evaluation_status"] = kin["evaluation_status"]
    entry["kinematic"] = kin
    return entry


def _compare_pair(label, comparison_class, run_a, run_b, event_a_id, event_b_id):
    valid = (run_a["kinematic"] is not None and run_b["kinematic"] is not None
             and run_a["evaluation_status"] == "valid"
             and run_b["evaluation_status"] == "valid")
    out = {
        "comparison_id": label,
        "comparison_class": comparison_class,
        "event_a_id": event_a_id,
        "event_b_id": event_b_id,
        "cutoff_a_utc": run_a["cutoff_utc"],
        "cutoff_b_utc": run_b["cutoff_utc"],
        "operand_status_a": run_a["evaluation_status"],
        "operand_status_b": run_b["evaluation_status"],
        "gp_id_a_changed": run_a["snapshot_a"]["selected_gp_id"] != run_b["snapshot_a"]["selected_gp_id"],
        "gp_id_b_changed": run_a["snapshot_b"]["selected_gp_id"] != run_b["snapshot_b"]["selected_gp_id"],
        "comparison_status": "valid" if valid else "withheld_partial_or_invalid_operand",
    }
    if valid:
        da = run_a["kinematic"]["global_minimum"]["refined_dist_km"]
        db = run_b["kinematic"]["global_minimum"]["refined_dist_km"]
        out["d_min_a_km"] = da
        out["d_min_b_km"] = db
        out["delta_d_min_b_minus_a_km"] = round(db - da, 6)
        out["delta_proximity_hours_b_minus_a"] = {
            k: round(run_b["kinematic"]["proximity_hours_primary_grid"][k]
                     - run_a["kinematic"]["proximity_hours_primary_grid"][k], 6)
            for k in run_a["kinematic"]["proximity_hours_primary_grid"]
        }
    return out


def run_approved_p3a_on_real_h3(
    csv_path,
    approval_manifest_path,
    frozen_registry_path,
    sealed_protocol_path,
    output_dir,
    norad_pair=(59103, 68762),
    cal_start_utc="2026-04-01T00:00:00Z",
    cal_end_utc="2026-09-01T00:00:00Z",
    grid_step_s=60.0,
    refine_step_s=1.0,
    conv_grid_step_s=10.0,
    conv_refine_step_s=0.1,
    expected_csv_sha256=None,
    expected_registry_sha256=None,
    expected_protocol_sha256=None,
    forbidden_tokens=None,
):
    """Hard-gated Phase P3A O-1 runner bound to investigator approval manifest and sealed protocol."""
    approval_path = Path(approval_manifest_path)
    if not approval_path.is_file():
        raise FileNotFoundError(f"Missing approval manifest: {approval_path}")
    manifest = json.loads(approval_path.read_text(encoding="utf-8"))
    if not (
        manifest.get("source_specific_permission_approved") is True
        and manifest.get("p3a_execution_approved") is True
        and manifest.get("validation_suite_passed") is True
    ):
        raise PermissionError(
            "Refusing to run P3A propagation: requires explicit source_specific_permission_approved, "
            "p3a_execution_approved, and validation_suite_passed in approval manifest."
        )

    csv_p, reg_p, proto_p = Path(csv_path), Path(frozen_registry_path), Path(sealed_protocol_path)
    for lbl, p in [("GP CSV", csv_p), ("frozen comparison registry", reg_p), ("sealed protocol", proto_p)]:
        if not p.is_file():
            raise FileNotFoundError(f"Missing {lbl}: {p}")

    actual_csv_sha = sha256(csv_p.read_bytes()).hexdigest()
    actual_reg_sha = sha256(reg_p.read_bytes()).hexdigest()
    actual_proto_sha = sha256(proto_p.read_bytes()).hexdigest()

    # Enforce investigator-manifest bindings (caller hashes may only add checks, never override)
    _verify_bound_hash("GP CSV", actual_csv_sha, manifest.get("bound_private_spacetrack_csv_sha256"), expected_csv_sha256)
    _verify_bound_hash("frozen comparison registry", actual_reg_sha, manifest.get("bound_frozen_comparison_registry_sha256"), expected_registry_sha256)
    _verify_bound_hash("sealed protocol", actual_proto_sha, manifest.get("bound_sealed_protocol_sha256"), expected_protocol_sha256)

    registry = json.loads(reg_p.read_text(encoding="utf-8"))
    protocol = json.loads(proto_p.read_text(encoding="utf-8"))
    contract = verify_sealed_protocol_contract(protocol, registry)
    ev96, ev72 = contract["ev96"], contract["ev72"]

    # Enforce frozen spacecraft-role mapping (never allow caller parameters to silently change approved case)
    proto_id = protocol.get("provisional_identity", {})
    proto_target = int(proto_id["candidate_target_catalog_object"])
    proto_assessed = int(proto_id["candidate_assessed_catalog_object"])
    man_target = manifest.get("bound_target_norad_id")
    man_assessed = manifest.get("bound_assessed_norad_id")
    man_ref = manifest.get("bound_local_frame_reference_norad_id")
    if man_target is None or man_assessed is None or man_ref is None:
        raise ValueError("Approval manifest missing required spacecraft-role bindings (target/assessed/local_frame_reference)")
    man_target, man_assessed, man_ref = int(man_target), int(man_assessed), int(man_ref)
    if man_ref != man_target:
        raise ValueError(f"Local-frame reference ({man_ref}) must equal target spacecraft ({man_target})")
    if actual_csv_sha == REAL_H3_CSV_SHA256 and manifest.get("synthetic_test_mode") is True:
        raise ValueError("synthetic_test_mode is strictly forbidden when processing the real H3 Space-Track dataset")
    if actual_csv_sha == REAL_H3_CSV_SHA256 or manifest.get("synthetic_test_mode") is not True:
        if man_target != proto_target or man_assessed != proto_assessed:
            raise ValueError(
                f"Manifest spacecraft roles ({man_target}, {man_assessed}) conflict with frozen protocol ({proto_target}, {proto_assessed})"
            )
    if norad_pair is not None and (int(norad_pair[0]), int(norad_pair[1])) != (man_target, man_assessed):
        raise ValueError(
            f"Caller norad_pair {tuple(norad_pair)} conflicts with approved spacecraft roles (target={man_target}, assessed={man_assessed})"
        )
    norad_a, norad_b = man_target, man_assessed
    spacecraft_roles = {
        "target_norad_id": man_target,
        "assessed_norad_id": man_assessed,
        "local_frame_reference_norad_id": man_ref,
        "relative_vector_definition": "r_assessed_minus_r_target_in_target_RIC_frame",
    }

    with csv_p.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames or not REQUIRED_CSV_COLUMNS.issubset(set(reader.fieldnames)):
            missing = sorted(REQUIRED_CSV_COLUMNS - set(reader.fieldnames or []))
            raise ValueError(f"CSV missing required columns: {missing}")
        rows = list(reader)

    # Evaluate primary 96-hour event at all 3 frozen pre-window cutoffs
    runs_96_by_cutoff = {
        c: _eval_cutoff_window(rows, norad_a, norad_b, c, ev96["start"], ev96["end"], False,
                               grid_step_s, refine_step_s, conv_grid_step_s, conv_refine_step_s)
        for c in ev96["cutoffs"]
    }

    # Primary P1 (Option B: Oct 12 00:00 -> Oct 15 00:00) + Secondary S1 (Oct 12 -> Oct 13 12:00) & S2 (Oct 13 12:00 -> Oct 15)
    p_cuts = list(registry["approved_primary_cutoffs"])
    primary_cmp = _compare_pair("P1_Option_B", "same_event_information_change",
                                runs_96_by_cutoff[p_cuts[0]], runs_96_by_cutoff[p_cuts[1]], ev96["id"], ev96["id"])
    secondary_96 = {
        "S1": {
            "cutoffs": ["2026-10-12T00:00:00Z", "2026-10-13T12:00:00Z"],
            "comparison": _compare_pair(
                "S1", "same_event_information_change",
                runs_96_by_cutoff["2026-10-12T00:00:00Z"], runs_96_by_cutoff["2026-10-13T12:00:00Z"],
                ev96["id"], ev96["id"],
            ),
        },
        "S2_Option_A": {
            "cutoffs": ["2026-10-13T12:00:00Z", "2026-10-15T00:00:00Z"],
            "comparison": _compare_pair(
                "S2_Option_A", "same_event_information_change",
                runs_96_by_cutoff["2026-10-13T12:00:00Z"], runs_96_by_cutoff["2026-10-15T00:00:00Z"],
                ev96["id"], ev96["id"],
            ),
        },
    }

    # Secondary 72-hour event (exact frozen ID H3-FIXED-17-20-candidate-v1) at all 4 cutoffs + 6 within-event pairs
    runs_72_by_cutoff = {
        c: _eval_cutoff_window(rows, norad_a, norad_b, c, ev72["start"], ev72["end"], False,
                               grid_step_s, refine_step_s, conv_grid_step_s, conv_refine_step_s)
        for c in ev72["cutoffs"]
    }
    within_72_comparisons = [
        _compare_pair(f"S72_PAIR_{idx}", "same_event_information_change",
                      runs_72_by_cutoff[c["cutoffs"][0]], runs_72_by_cutoff[c["cutoffs"][1]],
                      ev72["id"], ev72["id"])
        for idx, c in enumerate(contract["same_72"], start=1)
    ]

    # Matched-cutoff cross-event horizon sensitivities H1-H3 directly from sealed protocol
    horizon_H1_H3 = [
        _compare_pair(f"H{idx}", "cross_event_horizon_change",
                      runs_96_by_cutoff[c["cutoff"]], runs_72_by_cutoff[c["cutoff"]],
                      ev96["id"], ev72["id"])
        for idx, c in enumerate(contract["cross"], start=1)
    ]

    # Conditional 24-hour subwindows (require separate explicit authorization)
    cond_auth = manifest.get("conditional_24h_subwindows_approved") is True
    subwindow_results = {
        "authorization_required": True,
        "explicit_conditional_authorization_recorded": cond_auth,
        "subwindows": {},
    }
    for sw in registry.get("restored_24h_subwindow_sensitivities", {}).get("subwindows", []):
        if cond_auth:
            subwindow_results["subwindows"][sw["id"]] = {
                "status": "executed_with_explicit_conditional_authorization",
                "interval_utc": [sw["start"], sw["end"]],
                "runs": [
                    _eval_cutoff_window(rows, norad_a, norad_b, c, sw["start"], sw["end"], False,
                                        grid_step_s, refine_step_s, conv_grid_step_s, conv_refine_step_s)
                    for c in sw["eligible_pre_window_cutoffs"]
                ],
            }
        else:
            subwindow_results["subwindows"][sw["id"]] = {
                "status": "not_executed_separate_conditional_authorization_required",
                "interval_utc": [sw["start"], sw["end"]],
                "runs": [],
            }

    test_s1_naive = [
        _eval_cutoff_window(rows, norad_a, norad_b, c, ev96["start"], ev96["end"], True,
                            grid_step_s, refine_step_s, conv_grid_step_s, conv_refine_step_s)
        for c in p_cuts
    ]

    catalog_consistency = compute_catalog_consistency(
        rows, [norad_a, norad_b], cal_start_utc=cal_start_utc, cal_end_utc=cal_end_utc
    )

    payload = dict(NON_EVALUATED_DOWNSTREAM)
    payload.update({
        "workflow_version": WORKFLOW_VERSION,
        "frozen_design_version": registry.get("version"),
        "frozen_registry_sha256": actual_reg_sha,
        "sealed_protocol_sha256": actual_proto_sha,
        "input_csv_sha256": actual_csv_sha,
        "input_csv_row_count": len(rows),
        "norad_pair": [norad_a, norad_b],
        "spacecraft_roles": spacecraft_roles,
        "pinned_runtime": {
            "python": sys.version.split()[0],
            "sgp4": sgp4.__version__,
            "numpy": np.__version__,
        },
        "primary_96h_event": {
            "event": ev96,
            "runs_by_cutoff": runs_96_by_cutoff,
            "primary_comparison_P1": primary_cmp,
            "secondary_comparisons": secondary_96,
        },
        "secondary_72h_event": {
            "event": ev72,
            "runs_by_cutoff": runs_72_by_cutoff,
            "within_event_comparisons": within_72_comparisons,
        },
        "horizon_sensitivities_H1_H3": horizon_H1_H3,
        "conditional_24h_subwindows": subwindow_results,
        "test_S1_naive_epoch_diagnostic": test_s1_naive,
        "catalog_consistency": catalog_consistency,
    })

    default_forbidden = ["TLE_LINE1", "TLE_LINE2", "@"]
    check_p3a_contract(payload, forbidden_tokens=list(forbidden_tokens or default_forbidden))

    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    res_path = out_dir / "p3a_results.json"
    res_bytes = (json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode("utf-8")
    res_path.write_bytes(res_bytes)
    res_sha = sha256(res_bytes).hexdigest()

    export_manifest = {
        "workflow_version": WORKFLOW_VERSION,
        "frozen_registry_sha256": actual_reg_sha,
        "sealed_protocol_sha256": actual_proto_sha,
        "input_csv_sha256": actual_csv_sha,
        "spacecraft_roles": spacecraft_roles,
        "conditional_24h_subwindows_executed": cond_auth,
        "p3a_results_file": res_path.name,
        "p3a_results_sha256": res_sha,
        "downstream_non_evaluation": NON_EVALUATED_DOWNSTREAM,
    }
    man_path = out_dir / "p3a_export_manifest.json"
    man_path.write_text(json.dumps(export_manifest, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    return {"results_path": str(res_path), "results_sha256": res_sha, "manifest_path": str(man_path), "payload": payload}
