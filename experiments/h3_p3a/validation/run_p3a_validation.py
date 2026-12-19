"""Self-contained numerical P3A validation & integration suite (v0.6.6).

Runs directly from the delivered package using bundled references/frozen_comparison_registry_v0_4_2.json
and references/sealed_base_protocol_v0_4_1.json.
"""
import csv
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json
import math
from pathlib import Path
import sys
import tempfile
import unittest

import numpy as np
import sgp4
from sgp4.api import Satrec, WGS72
from sgp4.exporter import export_tle

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import p3a_workflow as wf

EXPECTED_VALLADO_COUNTS = {"00005": 13, "06251": 25, "28057": 25, "33333": 5}
BUNDLED_REGISTRY = ROOT / "references/frozen_comparison_registry_v0_4_2.json"
BUNDLED_PROTOCOL = ROOT / "references/sealed_base_protocol_v0_4_1.json"


def default_vallado_paths():
    base = Path(sgp4.__file__).parent
    return base / "SGP4-VER.TLE", base / "tcppver.out"


def run_val1_external_vallado(tle_path=None, out_path=None):
    """VAL-1: Strict external Vallado AIAA 2006-6753 verification across all 4 required satellites & 68 points."""
    if tle_path is None or out_path is None:
        tle_path, out_path = default_vallado_paths()
    tle_path, out_path = Path(tle_path), Path(out_path)
    if not tle_path.is_file() or not out_path.is_file():
        raise FileNotFoundError("Missing external Vallado reference files (SGP4-VER.TLE / tcppver.out)")

    tles = {}
    lines = [ln.rstrip("\r\n") for ln in tle_path.read_text(encoding="utf-8", errors="ignore").splitlines()]
    i = 0
    while i < len(lines) - 1:
        if lines[i].startswith("1 ") and lines[i + 1].startswith("2 "):
            sn = lines[i][2:7].strip().zfill(5)
            tles[sn] = (lines[i][:69], lines[i + 1][:69])
            i += 2
        else:
            i += 1

    refs = {s: [] for s in EXPECTED_VALLADO_COUNTS}
    cur = None
    for ln in out_path.read_text(encoding="utf-8", errors="ignore").splitlines():
        s = ln.strip()
        if not s:
            continue
        if "xx" in s:
            tok = s.split()[0].zfill(5)
            cur = tok if tok in refs else None
            continue
        if cur:
            parts = s.split()
            if len(parts) >= 7:
                try:
                    refs[cur].append((
                        float(parts[0]),
                        [float(parts[1]), float(parts[2]), float(parts[3])],
                        [float(parts[4]), float(parts[5]), float(parts[6])],
                    ))
                except ValueError:
                    pass

    report = {
        "sgp4_version": sgp4.__version__,
        "numpy_version": np.__version__,
        "tle_file": tle_path.name,
        "tle_sha256": sha256(tle_path.read_bytes()).hexdigest(),
        "out_file": out_path.name,
        "out_sha256": sha256(out_path.read_bytes()).hexdigest(),
        "total_points_required": sum(EXPECTED_VALLADO_COUNTS.values()),
        "total_points_verified": 0,
        "satellites": {},
    }
    for satnum, expected_n in EXPECTED_VALLADO_COUNTS.items():
        if satnum not in tles:
            raise AssertionError(f"VAL-1 missing required TLE for satellite {satnum}")
        vectors = refs[satnum]
        if len(vectors) != expected_n:
            raise AssertionError(f"VAL-1 coverage mismatch for {satnum}: got {len(vectors)}, expected {expected_n}")
        sat = Satrec.twoline2rv(tles[satnum][0], tles[satnum][1], WGS72)
        max_r, max_v = 0.0, 0.0
        for t_min, rr, vv in vectors:
            e, r, v = sat.sgp4_tsince(t_min)
            if e != 0:
                raise AssertionError(f"VAL-1 unexpected SGP4 error {e} for {satnum} at t={t_min}")
            r_err = math.sqrt(sum((r[k] - rr[k]) ** 2 for k in range(3)))
            v_err = math.sqrt(sum((v[k] - vv[k]) ** 2 for k in range(3)))
            max_r, max_v = max(max_r, r_err), max(max_v, v_err)
        if max_r >= 1e-5 or max_v >= 1e-7:
            raise AssertionError(f"VAL-1 tolerance failed for {satnum}: max_r={max_r}, max_v={max_v}")
        report["total_points_verified"] += len(vectors)
        report["satellites"][satnum] = {
            "points_verified": len(vectors),
            "sgp4_errors": 0,
            "max_pos_err_km": max_r,
            "max_vel_err_km_s": max_v,
            "t_min_range": [vectors[0][0], vectors[-1][0]],
        }
    return report


def synth_sat(satnum, epoch_dt, a_km=6920.0, ecco=1e-4, inc_deg=97.5, raan_deg=10.0, argp_deg=0.0, mo_deg=0.0):
    sat = Satrec()
    epoch_days = (epoch_dt - datetime(1949, 12, 31, tzinfo=timezone.utc)).total_seconds() / 86400.0
    no_kozai = math.sqrt(wf.MU_KM3_S2 / (a_km ** 3)) * 60.0
    sat.sgp4init(
        WGS72, "i", int(satnum), epoch_days,
        0.0, 0.0, 0.0,
        ecco, math.radians(argp_deg), math.radians(inc_deg),
        math.radians(mo_deg), no_kozai, math.radians(raan_deg),
    )
    sat.classification = "U"
    sat.intldesg = "26001A  "
    sat.ephtype = 0
    sat.elnum = 1
    sat.revnum = 100
    return sat


class P3AFullValidationSuite(unittest.TestCase):
    def test_val1_external_vallado_complete_coverage(self):
        rep = run_val1_external_vallado()
        self.assertEqual(rep["total_points_verified"], 68)
        self.assertEqual(set(rep["satellites"]), set(EXPECTED_VALLADO_COUNTS))
        with self.assertRaises(FileNotFoundError):
            run_val1_external_vallado("/nonexistent/SGP4-VER.TLE", "/nonexistent/tcppver.out")

    def test_val2_exact_analytical_tolerances_and_sgp4_multiminimum(self):
        # Part A: Exact 2-body circular co-orbital analytical geometry at strict < 0.001 km & < 0.001 m/s
        a_km = 6920.0
        v_circ = math.sqrt(wf.MU_KM3_S2 / a_km)  # km/s
        dtheta = math.radians(0.05)
        expected_chord_km = 2.0 * a_km * math.sin(dtheta / 2.0)
        ra = np.array([[a_km, 0.0, 0.0]])
        va = np.array([[0.0, v_circ, 0.0]])
        rb = np.array([[a_km * math.cos(dtheta), a_km * math.sin(dtheta), 0.0]])
        vb = np.array([[-v_circ * math.sin(dtheta), v_circ * math.cos(dtheta), 0.0]])
        dist_km, v_local_m_s, _ = wf.compute_teme_ric_kinematics(ra, va, rb, vb)
        self.assertLess(abs(float(dist_km[0]) - expected_chord_km), 0.001)
        self.assertLess(abs(float(v_local_m_s[0]) - 0.0), 0.001)

        # Part B: SGP4 multi-minimum scenario, CONV-1 convergence, and boundary clamping
        ep = datetime(2026, 10, 15, 0, 0, 0, tzinfo=timezone.utc)
        sc = synth_sat(90003, ep, a_km=6920.0, ecco=1e-6, inc_deg=97.50, raan_deg=10.0, mo_deg=0.0)
        sd = synth_sat(90004, ep, a_km=6920.0, ecco=1e-6, inc_deg=97.55, raan_deg=10.0, mo_deg=0.005)
        out = wf.evaluate_ballistic_window(
            sc, ep, sd, ep,
            "2026-10-15T00:00:00Z", "2026-10-15T03:00:00Z",
            grid_step_s=60.0, refine_step_s=1.0, refine_half_min=10.0,
            conv_grid_step_s=10.0, conv_refine_step_s=0.1,
        )
        self.assertEqual(out["evaluation_status"], "valid")
        self.assertGreaterEqual(out["local_minima_count"], 3)
        self.assertEqual(out["proximity_duration_label"], "numerical_sampling_estimate_not_continuous_time_bound")
        conv = out["convergence_check_CONV_1"]
        self.assertLess(conv["delta_d_min_km"], 0.05)
        self.assertLess(conv["delta_t_min_seconds"], 1.5)
        self.assertLess(conv["delta_proximity_hours"]["5.0"], 0.1)

        se = synth_sat(90005, ep, a_km=6920.0, ecco=1e-6, mo_deg=0.0)
        sf = synth_sat(90006, ep, a_km=6925.0, ecco=1e-6, mo_deg=-0.05)
        bout = wf.evaluate_ballistic_window(
            se, ep, sf, ep,
            "2026-10-15T00:00:00Z", "2026-10-15T00:20:00Z",
            grid_step_s=60.0, refine_step_s=1.0, refine_half_min=5.0,
            conv_grid_step_s=10.0, conv_refine_step_s=0.1,
        )
        self.assertEqual(bout["global_minimum"]["refined_time_utc"], "2026-10-15T00:00:00Z")

    def test_val3_strict_creation_date_and_duplicate_epoch_guard(self):
        rows = [
            {"NORAD_CAT_ID": "68762", "GP_ID": "100", "EPOCH": "2026-10-11T17:00:00Z", "CREATION_DATE": "2026-10-11T19:00:00Z"},
            {"NORAD_CAT_ID": "68762", "GP_ID": "101", "EPOCH": "2026-10-11T17:00:00Z", "CREATION_DATE": "2026-10-12T03:00:00Z"},
            {"NORAD_CAT_ID": "68762", "GP_ID": "102", "EPOCH": "2026-10-11T22:43:00Z", "CREATION_DATE": "2026-10-12T02:45:09Z"},
        ]
        strict = wf.select_snapshot(rows, "2026-10-12T00:00:00Z", 68762, naive_epoch_only=False)
        naive = wf.select_snapshot(rows, "2026-10-12T00:00:00Z", 68762, naive_epoch_only=True)
        self.assertEqual(strict["selected_gp_id"], "100")
        self.assertEqual(strict["leaked_post_cutoff_creation_count"], 2)
        self.assertEqual(naive["selected_gp_id"], "102")

    def test_val4_deterministic_replay(self):
        def run_once():
            rows = []
            base = datetime(2026, 8, 1, 0, 0, 0, tzinfo=timezone.utc)
            for day in range(10):
                ep = base + timedelta(days=day)
                cr = ep + timedelta(hours=3)
                a_b = 6920.0 if day < 5 else 6922.5
                rows.append({"NORAD_CAT_ID": "91001", "GP_ID": f"A{day}", "EPOCH": wf.iso_z(ep),
                             "CREATION_DATE": wf.iso_z(cr), "satrec": synth_sat(91001, ep, a_km=6920.0, mo_deg=0.0)})
                rows.append({"NORAD_CAT_ID": "91002", "GP_ID": f"B{day}", "EPOCH": wf.iso_z(ep),
                             "CREATION_DATE": wf.iso_z(cr), "satrec": synth_sat(91002, ep, a_km=a_b, mo_deg=0.02)})
            cc = wf.compute_catalog_consistency(rows, [91001, 91002], "2026-08-01T00:00:00Z", "2026-08-15T00:00:00Z",
                                                leads_days=[1.0, 2.0, 14.0])
            snap_a = wf.select_snapshot(rows, "2026-08-11T00:00:00Z", 91001)
            snap_b = wf.select_snapshot(rows, "2026-08-11T00:00:00Z", 91002)
            kin = wf.evaluate_ballistic_window(
                snap_a["selected_record"]["satrec"], wf.parse_utc(snap_a["selected_epoch_utc"]),
                snap_b["selected_record"]["satrec"], wf.parse_utc(snap_b["selected_epoch_utc"]),
                "2026-08-11T00:00:00Z", "2026-08-11T02:00:00Z",
            )
            payload = dict(wf.NON_EVALUATED_DOWNSTREAM, catalog_consistency=cc, kinematic=kin)
            wf.check_p3a_contract(payload)
            return json.dumps(payload, sort_keys=True)

        self.assertEqual(sha256(run_once().encode()).hexdigest(), sha256(run_once().encode()).hexdigest())

    def test_val5_o2_non_evaluation_privacy_and_sealed_protocol_contract(self):
        good = dict(wf.NON_EVALUATED_DOWNSTREAM)
        self.assertTrue(wf.check_p3a_contract(good, forbidden_tokens=["TLE_LINE1", "@"]))
        with self.assertRaises(AssertionError):
            wf.check_p3a_contract(dict(good, o2_status="conditionally_feasible"))
        proto = json.loads(BUNDLED_PROTOCOL.read_text(encoding="utf-8"))
        reg = json.loads(BUNDLED_REGISTRY.read_text(encoding="utf-8"))
        c = wf.verify_sealed_protocol_contract(proto, reg)
        self.assertEqual(c["ev72"]["id"], "H3-FIXED-17-20-candidate-v1")
        self.assertEqual(len(c["same_96"]), 3)
        self.assertEqual(len(c["same_72"]), 6)
        self.assertEqual(len(c["cross"]), 3)

    def test_uniform_time_grid_boundary_nondivisible_and_fractional(self):
        t0 = datetime(2026, 10, 16, 0, 0, 0, tzinfo=timezone.utc)
        self.assertEqual([(t - t0).total_seconds() for t in wf.uniform_time_grid(t0, t0 + timedelta(seconds=10), 2.0)], [0.0, 2.0, 4.0, 6.0, 8.0])
        self.assertEqual([(t - t0).total_seconds() for t in wf.uniform_time_grid(t0, t0 + timedelta(seconds=10.5), 3.0)], [0.0, 3.0, 6.0, 9.0])
        self.assertEqual([round((t - t0).total_seconds(), 6) for t in wf.uniform_time_grid(t0, t0 + timedelta(seconds=1.0), 0.3)], [0.0, 0.3, 0.6, 0.9])
        g_tenth = wf.uniform_time_grid(t0, t0 + timedelta(seconds=1.0), 0.1)
        self.assertEqual(len(g_tenth), 10)
        self.assertEqual(round((g_tenth[-1] - t0).total_seconds(), 6), 0.9)
        self.assertEqual(wf.uniform_time_grid(t0, t0, 1.0), [])
        with self.assertRaises(ValueError):
            wf.uniform_time_grid(t0, t0 + timedelta(seconds=5), 0.0)

    def test_conservative_zero_mad_zero_iqr_maneuver_screening(self):
        z_const = wf.robust_z_scores([2.0] * 8)
        self.assertEqual(z_const["z_status"], "constant_zero_dispersion")
        self.assertEqual(z_const["conservative_flagged_indices"], [])
        z_nonconst = wf.robust_z_scores([0.0] * 7 + [50.0])
        self.assertEqual(z_nonconst["z_status"], "degenerate_zero_dispersion_nonconstant_conservative_flag")
        self.assertEqual(z_nonconst["conservative_flagged_indices"], [7])
        rows = []
        base = datetime(2026, 8, 1, 0, 0, 0, tzinfo=timezone.utc)
        for day in range(10):
            ep = base + timedelta(days=day)
            cr = ep + timedelta(hours=2)
            a_km = 6920.0 if day < 8 else 6945.0
            rows.append({"NORAD_CAT_ID": "92001", "GP_ID": f"Z{day}", "EPOCH": wf.iso_z(ep),
                         "CREATION_DATE": wf.iso_z(cr), "satrec": synth_sat(92001, ep, a_km=a_km, mo_deg=0.0)})
        cc = wf.compute_catalog_consistency(rows, [92001], "2026-08-01T00:00:00Z", "2026-08-15T00:00:00Z", leads_days=[1.0])
        diag = cc["per_object"]["92001"]["exclusion_diagnostics"]
        self.assertEqual(diag["z_status"]["da"], "degenerate_zero_dispersion_nonconstant_conservative_flag")
        self.assertEqual(diag["conservative_zero_dispersion_flags_by_metric"]["da"], 1)
        self.assertGreaterEqual(diag["maneuver_cluster_count"], 1)
        self.assertGreaterEqual(diag["lead_pair_exclusions"]["maneuver_overlap_excluded"], 1)

    def test_end_to_end_full_coverage_no_caller_override_and_conditional_subwindows(self):
        reg_sha = sha256(BUNDLED_REGISTRY.read_bytes()).hexdigest()
        proto_sha = sha256(BUNDLED_PROTOCOL.read_bytes()).hexdigest()
        with tempfile.TemporaryDirectory() as tmp:
            tmp_p = Path(tmp)
            csv_p = tmp_p / "synthetic_gp.csv"
            rows = []
            cal_base = datetime(2026, 8, 1, 0, 0, 0, tzinfo=timezone.utc)
            for day in range(8):
                ep = cal_base + timedelta(days=day)
                cr = ep + timedelta(hours=2)
                for nid, mo in [(95001, 0.0), (95002, 0.03)]:
                    l1, l2 = export_tle(synth_sat(nid, ep, a_km=6920.0, mo_deg=mo))
                    rows.append({"NORAD_CAT_ID": str(nid), "GP_ID": f"CAL_{nid}_{day}", "EPOCH": wf.iso_z(ep),
                                 "CREATION_DATE": wf.iso_z(cr), "TLE_LINE1": l1, "TLE_LINE2": l2})
            for tag, ep_s, cr_s in [
                ("OCT11_STRICT", "2026-10-11T18:00:00Z", "2026-10-11T21:00:00Z"),
                ("OCT11_LEAK", "2026-10-11T23:00:00Z", "2026-10-12T03:00:00Z"),
                ("OCT13", "2026-10-13T06:00:00Z", "2026-10-13T09:00:00Z"),
                ("OCT14", "2026-10-14T18:00:00Z", "2026-10-14T21:00:00Z"),
                ("OCT16", "2026-10-16T06:00:00Z", "2026-10-16T09:00:00Z"),
            ]:
                ep = wf.parse_utc(ep_s)
                for nid, mo in [(95001, 0.0), (95002, 0.02)]:
                    l1, l2 = export_tle(synth_sat(nid, ep, a_km=6920.0, inc_deg=97.5 + (0.04 if nid == 95002 else 0.0), mo_deg=mo))
                    rows.append({"NORAD_CAT_ID": str(nid), "GP_ID": f"{tag}_{nid}", "EPOCH": ep_s,
                                 "CREATION_DATE": cr_s, "TLE_LINE1": l1, "TLE_LINE2": l2})
            with csv_p.open("w", encoding="utf-8", newline="") as f:
                w = csv.DictWriter(f, fieldnames=["NORAD_CAT_ID", "GP_ID", "EPOCH", "CREATION_DATE", "TLE_LINE1", "TLE_LINE2"])
                w.writeheader()
                w.writerows(rows)
            csv_sha = sha256(csv_p.read_bytes()).hexdigest()

            # A. Attempted caller override of manifest-bound CSV or registry hash MUST fail loudly
            man_wrong_csv = tmp_p / "man_wrong_csv.json"
            man_wrong_csv.write_text(json.dumps({
                "source_specific_permission_approved": True,
                "p3a_execution_approved": True,
                "validation_suite_passed": True,
                "bound_private_spacetrack_csv_sha256": "0" * 64,
                "bound_frozen_comparison_registry_sha256": reg_sha,
                "bound_sealed_protocol_sha256": proto_sha,
            }))
            with self.assertRaises(ValueError):
                wf.run_approved_p3a_on_real_h3(
                    csv_p, man_wrong_csv, BUNDLED_REGISTRY, BUNDLED_PROTOCOL, tmp_p / "out_override1",
                    norad_pair=(95001, 95002), expected_csv_sha256=csv_sha,
                )

            man_valid = tmp_p / "man_valid.json"
            man_valid.write_text(json.dumps({
                "source_specific_permission_approved": True,
                "p3a_execution_approved": True,
                "validation_suite_passed": True,
                "conditional_24h_subwindows_approved": False,
                "synthetic_test_mode": True,
                "bound_target_norad_id": 95001,
                "bound_assessed_norad_id": 95002,
                "bound_local_frame_reference_norad_id": 95001,
                "bound_private_spacetrack_csv_sha256": csv_sha,
                "bound_frozen_comparison_registry_sha256": reg_sha,
                "bound_sealed_protocol_sha256": proto_sha,
            }))
            # Conflicting caller-supplied hash MUST also fail loudly
            with self.assertRaises(ValueError):
                wf.run_approved_p3a_on_real_h3(
                    csv_p, man_valid, BUNDLED_REGISTRY, BUNDLED_PROTOCOL, tmp_p / "out_override2",
                    norad_pair=(95001, 95002), expected_registry_sha256="a" * 64,
                )
            # Swapped or altered caller norad_pair MUST fail loudly
            with self.assertRaises(ValueError):
                wf.run_approved_p3a_on_real_h3(
                    csv_p, man_valid, BUNDLED_REGISTRY, BUNDLED_PROTOCOL, tmp_p / "out_swap",
                    norad_pair=(95002, 95001),
                )
            # Non-synthetic manifest with non-frozen spacecraft IDs MUST fail loudly
            man_bad_roles = tmp_p / "man_bad_roles.json"
            man_bad_roles.write_text(json.dumps({
                "source_specific_permission_approved": True,
                "p3a_execution_approved": True,
                "validation_suite_passed": True,
                "bound_target_norad_id": 95001,
                "bound_assessed_norad_id": 95002,
                "bound_local_frame_reference_norad_id": 95001,
                "bound_private_spacetrack_csv_sha256": csv_sha,
                "bound_frozen_comparison_registry_sha256": reg_sha,
                "bound_sealed_protocol_sha256": proto_sha,
            }))
            with self.assertRaises(ValueError):
                wf.run_approved_p3a_on_real_h3(
                    csv_p, man_bad_roles, BUNDLED_REGISTRY, BUNDLED_PROTOCOL, tmp_p / "out_badroles",
                    norad_pair=(95001, 95002),
                )

            # B. Valid approved run -> verifies P1, S1, S2, H3-FIXED-17-20-candidate-v1 (4 cutoffs, 6 pairs), H1-H3, roles, no SUB24
            r1 = wf.run_approved_p3a_on_real_h3(
                csv_p, man_valid, BUNDLED_REGISTRY, BUNDLED_PROTOCOL, tmp_p / "out1",
                norad_pair=(95001, 95002), grid_step_s=300.0, refine_step_s=10.0,
                conv_grid_step_s=60.0, conv_refine_step_s=1.0,
            )
            r2 = wf.run_approved_p3a_on_real_h3(
                csv_p, man_valid, BUNDLED_REGISTRY, BUNDLED_PROTOCOL, tmp_p / "out2",
                norad_pair=(95001, 95002), grid_step_s=300.0, refine_step_s=10.0,
                conv_grid_step_s=60.0, conv_refine_step_s=1.0,
            )
            self.assertEqual(r1["results_sha256"], r2["results_sha256"])
            p = r1["payload"]
            self.assertEqual(p["spacecraft_roles"]["target_norad_id"], 95001)
            self.assertEqual(p["spacecraft_roles"]["assessed_norad_id"], 95002)
            self.assertEqual(p["spacecraft_roles"]["local_frame_reference_norad_id"], 95001)
            # Check restored S1 + preserved P1 and S2 on 96h event
            self.assertEqual(p["primary_96h_event"]["primary_comparison_P1"]["comparison_id"], "P1_Option_B")
            self.assertEqual(p["primary_96h_event"]["secondary_comparisons"]["S1"]["cutoffs"],
                             ["2026-10-12T00:00:00Z", "2026-10-13T12:00:00Z"])
            self.assertEqual(p["primary_96h_event"]["secondary_comparisons"]["S2_Option_A"]["cutoffs"],
                             ["2026-10-13T12:00:00Z", "2026-10-15T00:00:00Z"])
            # Check exact frozen 72h ID & 6 within-event pairs + H1-H3
            self.assertEqual(p["secondary_72h_event"]["event"]["id"], "H3-FIXED-17-20-candidate-v1")
            self.assertEqual(len(p["secondary_72h_event"]["runs_by_cutoff"]), 4)
            self.assertEqual(len(p["secondary_72h_event"]["within_event_comparisons"]), 6)
            self.assertEqual([c["event_b_id"] for c in p["horizon_sensitivities_H1_H3"]],
                             ["H3-FIXED-17-20-candidate-v1"] * 3)
            self.assertFalse(p["conditional_24h_subwindows"]["explicit_conditional_authorization_recorded"])

    def test_partial_sgp4_errors_withhold_complete_window_comparisons(self):
        # Construct a decaying orbit that produces SGP4 errors mid-window while valid at window start
        ep = datetime(2026, 10, 15, 0, 0, 0, tzinfo=timezone.utc)
        good_sat = synth_sat(96001, ep, a_km=6920.0, ecco=1e-6, mo_deg=0.0)
        decay_sat = Satrec()
        epoch_days = (ep - datetime(1949, 12, 31, tzinfo=timezone.utc)).total_seconds() / 86400.0
        # High drag (bstar=0.5) on very low orbit (~180 km altitude, a=6558 km) -> decays into SGP4 error mid-window
        no_kozai = math.sqrt(wf.MU_KM3_S2 / (6558.0 ** 3)) * 60.0
        decay_sat.sgp4init(WGS72, "i", 96002, epoch_days, 0.5, 0.0, 0.0, 0.001, 0.0, math.radians(97.5), 0.0, no_kozai, 0.0)
        partial = wf.evaluate_ballistic_window(
            good_sat, ep, decay_sat, ep,
            "2026-10-15T00:00:00Z", "2026-10-17T00:00:00Z",
            grid_step_s=600.0, refine_step_s=60.0, refine_half_min=10.0,
            conv_grid_step_s=300.0, conv_refine_step_s=10.0,
        )
        self.assertEqual(partial["evaluation_status"], "withheld_partial_sgp4_errors")
        self.assertGreater(partial["sgp4_error_counts"]["b"], 0)
        self.assertGreater(partial["valid_samples"], 0)
        # Complete-window comparison MUST be withheld when either operand is partial
        run_valid = {
            "cutoff_utc": "2026-10-12T00:00:00Z",
            "evaluation_status": "valid",
            "snapshot_a": {"selected_gp_id": "1"},
            "snapshot_b": {"selected_gp_id": "2"},
            "kinematic": {"global_minimum": {"refined_dist_km": 10.0}, "proximity_hours_primary_grid": {"5.0": 0.0}},
        }
        run_partial = {
            "cutoff_utc": "2026-10-15T00:00:00Z",
            "evaluation_status": partial["evaluation_status"],
            "snapshot_a": {"selected_gp_id": "1"},
            "snapshot_b": {"selected_gp_id": "3"},
            "kinematic": partial,
        }
        cmp_res = wf._compare_pair("TEST_PARTIAL", "same_event_information_change",
                                   run_valid, run_partial, "H3-FIXED-16-20-candidate-v1", "H3-FIXED-16-20-candidate-v1")
        self.assertEqual(cmp_res["comparison_status"], "withheld_partial_or_invalid_operand")
        self.assertNotIn("delta_d_min_b_minus_a_km", cmp_res)

    def test_refinement_only_sgp4_errors_and_zero_valid_samples_withheld(self):
        ep = datetime(2026, 10, 15, 0, 0, 0, tzinfo=timezone.utc)
        sa = synth_sat(96101, ep, a_km=6920.0, ecco=1e-6, mo_deg=0.0)
        sb = synth_sat(96102, ep, a_km=6920.0, ecco=1e-6, inc_deg=97.54, mo_deg=0.01)
        orig_prop = wf.propagate_pair_teme_ric

        # Case 1: 60s grid & 10s grid & 1s refinement succeed, ONLY 0.1s sub-refinement returns zero valid samples
        call_n = {"n": 0}
        def fail_sub_refine(a, b, dt_list):
            call_n["n"] += 1
            if len(dt_list) > 1 and (dt_list[1] - dt_list[0]).total_seconds() < 0.5:
                n = len(dt_list)
                return {"dist_km": np.full(n, np.nan), "v_local_m_s": np.full(n, np.nan),
                        "v_inert_m_s": np.full(n, np.nan), "sgp4_error_count_a": 0,
                        "sgp4_error_count_b": n, "valid_samples": 0}
            return orig_prop(a, b, dt_list)

        wf.propagate_pair_teme_ric = fail_sub_refine
        try:
            res_sub = wf.evaluate_ballistic_window(
                sa, ep, sb, ep, "2026-10-15T00:00:00Z", "2026-10-15T00:30:00Z",
                grid_step_s=60.0, refine_step_s=1.0, refine_half_min=5.0,
                conv_grid_step_s=10.0, conv_refine_step_s=0.1,
            )
        finally:
            wf.propagate_pair_teme_ric = orig_prop

        self.assertEqual(res_sub["evaluation_status"], "withheld_partial_sgp4_errors")
        self.assertTrue(res_sub["sgp4_error_counts"]["sub_refinement_zero_valid"])
        self.assertEqual(res_sub["convergence_check_CONV_1"]["sub_refine_status"], "invalid_zero_valid_samples")
        self.assertIsNone(res_sub["convergence_check_CONV_1"]["sub_refined_min_dist_km"])

        # Case 2: 60s grid succeeds, ALL 1s local refinements return zero valid samples -> handled cleanly, withheld
        def fail_local_refine(a, b, dt_list):
            if len(dt_list) > 1 and abs((dt_list[1] - dt_list[0]).total_seconds() - 1.0) < 1e-6:
                n = len(dt_list)
                return {"dist_km": np.full(n, np.nan), "v_local_m_s": np.full(n, np.nan),
                        "v_inert_m_s": np.full(n, np.nan), "sgp4_error_count_a": n,
                        "sgp4_error_count_b": 0, "valid_samples": 0}
            return orig_prop(a, b, dt_list)

        wf.propagate_pair_teme_ric = fail_local_refine
        try:
            res_loc = wf.evaluate_ballistic_window(
                sa, ep, sb, ep, "2026-10-15T00:00:00Z", "2026-10-15T00:30:00Z",
                grid_step_s=60.0, refine_step_s=1.0, refine_half_min=5.0,
                conv_grid_step_s=10.0, conv_refine_step_s=0.1,
            )
        finally:
            wf.propagate_pair_teme_ric = orig_prop

        self.assertEqual(res_loc["evaluation_status"], "withheld_partial_sgp4_errors")
        self.assertIsNone(res_loc["global_minimum"])
        run_ok = {"cutoff_utc": "2026-10-12T00:00:00Z", "evaluation_status": "valid",
                  "snapshot_a": {"selected_gp_id": "1"}, "snapshot_b": {"selected_gp_id": "2"},
                  "kinematic": {"global_minimum": {"refined_dist_km": 5.0}, "proximity_hours_primary_grid": {"5.0": 0.0}}}
        run_bad = {"cutoff_utc": "2026-10-15T00:00:00Z", "evaluation_status": res_sub["evaluation_status"],
                   "snapshot_a": {"selected_gp_id": "1"}, "snapshot_b": {"selected_gp_id": "3"}, "kinematic": res_sub}
        cmp_sub = wf._compare_pair("TEST_REFINE_ONLY", "same_event_information_change",
                                   run_ok, run_bad, "H3-FIXED-16-20-candidate-v1", "H3-FIXED-16-20-candidate-v1")
        self.assertEqual(cmp_sub["comparison_status"], "withheld_partial_or_invalid_operand")

    def test_synthetic_test_mode_blocked_on_real_h3_csv_hash(self):
        reg_sha = sha256(BUNDLED_REGISTRY.read_bytes()).hexdigest()
        proto_sha = sha256(BUNDLED_PROTOCOL.read_bytes()).hexdigest()
        with tempfile.TemporaryDirectory() as tmp:
            tmp_p = Path(tmp)
            csv_p = tmp_p / "fake_real_h3.csv"
            csv_p.write_text("NORAD_CAT_ID,GP_ID,EPOCH,CREATION_DATE,TLE_LINE1,TLE_LINE2\n")
            csv_sha = sha256(csv_p.read_bytes()).hexdigest()
            man_p = tmp_p / "man_synth_on_real.json"
            man_p.write_text(json.dumps({
                "source_specific_permission_approved": True,
                "p3a_execution_approved": True,
                "validation_suite_passed": True,
                "synthetic_test_mode": True,
                "bound_target_norad_id": 95001,
                "bound_assessed_norad_id": 95002,
                "bound_local_frame_reference_norad_id": 95001,
                "bound_private_spacetrack_csv_sha256": csv_sha,
                "bound_frozen_comparison_registry_sha256": reg_sha,
                "bound_sealed_protocol_sha256": proto_sha,
            }))
            orig_real_sha = wf.REAL_H3_CSV_SHA256
            wf.REAL_H3_CSV_SHA256 = csv_sha
            try:
                with self.assertRaises(ValueError):
                    wf.run_approved_p3a_on_real_h3(
                        csv_p, man_p, BUNDLED_REGISTRY, BUNDLED_PROTOCOL, tmp_p / "out_blocked",
                        norad_pair=(95001, 95002),
                    )
            finally:
                wf.REAL_H3_CSV_SHA256 = orig_real_sha


if __name__ == "__main__":
    unittest.main(verbosity=2)
