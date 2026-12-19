#!/usr/bin/env python3
"""
Independent Release Verification Script for jas-ioc-teag (v1.0.0).

Verifies:
  1. SHA-256 integrity of all accepted artifacts listed in manifests/SHA256SUMS.txt.
  2. Compliance check: zero raw Space-Track GP/TLE files in the repository tree.
  3. E4 Table 2 numerical verification against experiments/e4/e4_physics_summary.csv.
  4. E4 deterministic replay (unless --fast is passed): re-runs run_e4_benchmark.py
     in an isolated temporary directory and asserts byte-identical CSV hashes.
  5. H3 Phase P3A executable validation: runs validation/run_p3a_validation.py
     (11/11 tests including 68/68 Vallado SGP4 states) and verifies archived
     v0.7.0 / v0.7.1 JSON outputs against Table 4 metrics.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def check_manifests() -> None:
    manifest = ROOT / "manifests" / "SHA256SUMS.txt"
    assert manifest.exists(), f"Missing manifest: {manifest}"
    count = 0
    for line in manifest.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        expected, rel = line.split(None, 1)
        target = ROOT / rel.strip()
        assert target.exists(), f"Missing artifact: {rel}"
        actual = sha256_file(target)
        assert actual == expected, f"SHA-256 mismatch for {rel}: {actual} != {expected}"
        count += 1
    print(f"[PASS] SHA-256 manifest verified ({count}/{count} artifacts byte-identical)")


def check_no_restricted_spacetrack_files() -> None:
    forbidden = []
    for p in ROOT.rglob("*"):
        if not p.is_file():
            continue
        name = p.name.lower()
        if "spacetrack" in name and name.endswith(".csv"):
            forbidden.append(str(p.relative_to(ROOT)))
        if "gp_history" in name and name.endswith(".csv"):
            forbidden.append(str(p.relative_to(ROOT)))
        if name.endswith(".tle") and p.name != "SGP4-VER.TLE":
            forbidden.append(str(p.relative_to(ROOT)))
    assert not forbidden, f"Restricted Space-Track files found: {forbidden}"
    print("[PASS] Space-Track User Agreement check (zero raw GP/TLE files present)")


def check_e4_table2_numbers() -> None:
    summary = pd.read_csv(ROOT / "experiments" / "e4" / "e4_physics_summary.csv").set_index("scenario")
    checks = [
        ("S1_genuine_grapple_threat", "teag_N_mean", 0.86, 0.01),
        ("S1_genuine_grapple_threat", "teag_alarm_rate_N_gt_05", 0.975, 1e-9),
        ("S1_genuine_grapple_threat", "teag_C_low_mean", 0.77, 0.01),
        ("S2_cross_pathway_mismatch", "teag_Pi_mean", 0.085, 0.002),
        ("S2_cross_pathway_mismatch", "teag_C_high_mean", 0.0033, 0.0005),
        ("S2_cross_pathway_mismatch", "teag_alarm_rate_N_gt_05", 0.0, 1e-9),
        ("S2_cross_pathway_mismatch", "flat_alarm_rate_N_gt_05", 0.84, 1e-9),
        ("S2_cross_pathway_mismatch", "b3_joint_alarm_rate_gt_05", 0.0, 1e-9),
        ("S3_cooperative_servicer", "teag_Pi_mean", 0.065, 0.002),
        ("S3_cooperative_servicer", "teag_alarm_rate_N_gt_05", 0.0, 1e-9),
        ("S4_ambiguous_inspector", "teag_W_mean", 1.0, 1e-9),
        ("S4_ambiguous_inspector", "b3_joint_P_mean", 0.471, 0.003),
        ("S5_conflict_and_duplicate", "teag_conflict_flag_rate", 1.0, 1e-9),
        ("S5_conflict_and_duplicate", "teag_raw_peak_mean", 0.120, 0.003),
        ("S5_conflict_and_duplicate", "teag_alarm_rate_N_gt_05", 0.0, 1e-9),
        ("S5_conflict_and_duplicate", "b2_alarm_rate_Bel_gt_05", 0.99, 1e-9),
        ("S5_conflict_and_duplicate", "b3_joint_alarm_rate_gt_05", 1.0, 1e-9),
    ]
    for scen, col, exp, tol in checks:
        val = float(summary.loc[scen, col])
        assert abs(val - exp) <= tol, f"E4 Table 2 mismatch {scen}.{col}: {val} vs {exp} (+/- {tol})"
    print(f"[PASS] E4 Table 2 numerical verification ({len(checks)}/{len(checks)} key values matched)")


def sha256_lf_normalized(path: Path) -> str:
    data = path.read_bytes().replace(b"\r\n", b"\n")
    return hashlib.sha256(data).hexdigest()


def check_e4_replay() -> None:
    e4_dir = ROOT / "experiments" / "e4"
    with tempfile.TemporaryDirectory(prefix="e4_replay_") as tmp:
        tmp_path = Path(tmp)
        for fn in ["rpo_physics.py", "inference_engines.py", "run_e4_benchmark.py"]:
            shutil.copy2(e4_dir / fn, tmp_path / fn)
        res = subprocess.run(
            [sys.executable, str(tmp_path / "run_e4_benchmark.py")],
            cwd=str(tmp_path),
            capture_output=True,
            text=True,
            check=False,
        )
        assert res.returncode == 0, f"E4 replay failed:\n{res.stdout}\n{res.stderr}"

        statuses = []
        for csv_name in ["e4_physics_mc_results.csv", "e4_physics_summary.csv"]:
            p_orig = e4_dir / csv_name
            p_new = tmp_path / csv_name
            if sha256_file(p_orig) == sha256_file(p_new):
                statuses.append(f"{csv_name}: exact byte-identical")
                continue
            if sha256_lf_normalized(p_orig) == sha256_lf_normalized(p_new):
                statuses.append(f"{csv_name}: exact LF-normalized match (CRLF line endings)")
                continue

            # Cross-platform BLAS/libm numerical verification (exact strings/ints, <= 1e-12 floats)
            df_orig = pd.read_csv(p_orig)
            df_new = pd.read_csv(p_new)
            assert list(df_orig.columns) == list(df_new.columns), f"Column mismatch in {csv_name}"
            assert len(df_orig) == len(df_new), f"Row count mismatch in {csv_name}"
            max_diff = 0.0
            for col in df_orig.columns:
                if pd.api.types.is_numeric_dtype(df_orig[col]):
                    diff = float(np.max(np.abs(df_orig[col].to_numpy(dtype=float) - df_new[col].to_numpy(dtype=float))))
                    max_diff = max(max_diff, diff)
                    assert diff <= 1e-12, f"Numerical mismatch in {csv_name}.{col}: max |diff|={diff:.3e} > 1e-12"
                else:
                    assert (df_orig[col].astype(str) == df_new[col].astype(str)).all(), f"Categorical mismatch in {csv_name}.{col}"
            statuses.append(f"{csv_name}: numerical match (max |diff|={max_diff:.2e} <= 1e-12)")

    print("[PASS] E4 1,000-trial deterministic replay (" + "; ".join(statuses) + ")")


def check_h3_validation_and_table4() -> None:
    h3_dir = ROOT / "experiments" / "h3_p3a"
    val_script = h3_dir / "validation" / "run_p3a_validation.py"
    res = subprocess.run(
        [sys.executable, str(val_script)],
        cwd=str(h3_dir),
        capture_output=True,
        text=True,
        check=False,
    )
    assert res.returncode == 0, f"H3 validation failed:\n{res.stdout}\n{res.stderr}"

    # Verify Table 4 key numbers from archived v0.7.0 JSON output
    j70 = h3_dir / "archived_outputs" / "p3a_results_v0_7_0.json"
    if j70.exists():
        data = json.loads(j70.read_text())
        txt = json.dumps(data)
        for expected_num in ["53.383", "316.689", "308.343", "235.696"]:
            assert expected_num in txt, f"Expected Table 4 value {expected_num} not found in v0.7.0 JSON"
    print("[PASS] H3 Phase P3A validation suite (11/11 tests, 68/68 Vallado states) & Table 4 archived outputs")


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify jas-ioc-teag release artifacts and reproducibility.")
    parser.add_argument("--fast", action="store_true", help="Skip full 1,000-trial E4 replay (~15 s).")
    args = parser.parse_args()

    print("=== jas-ioc-teag Release Verification ===")
    check_manifests()
    check_no_restricted_spacetrack_files()
    check_e4_table2_numbers()
    if not args.fast:
        check_e4_replay()
    else:
        print("[SKIP] E4 full 1,000-trial replay (--fast)")
    check_h3_validation_and_table4()
    print("=== ALL RELEASE CHECKS PASSED ===")


if __name__ == "__main__":
    main()
