# Companion Supplementary Material — Historical Case H3 (Phase P3A, Retrospective O-1 Characterization)

**Status:** `JAS_V3_COMPANION_SUPPLEMENT` — Companion to Section 6 (`\subsection{Retrospective Creation-Date-Gated Ballistic Characterization of Historical Case H3 (Phase~P3A)}`, `\label{tab:h3-p3a-summary}` in `sn-article.tex`).

- **Retrospective Design Clarification:** H3 Phase P3A is a **retrospective historical evaluation** using simulated prospective (creation-date-gated) October 2026 information cutoffs. The protocol freeze (`H3-frozen-design/0.4.2-final`, effective freeze seal `2026-12-17T06:03:36Z`) was a **retrospective pre-execution parameter freeze** sealed immediately before executing the archived December 2026 Space-Track extraction and SGP4 run—not a prospective October 2026 preregistration.
- **Scope Boundary:** Phase P3A evaluates only nominal ballistic Opportunity characterization (`O-1`). Maneuvered physical accessibility (`O-2`), spacecraft Capability (`C-2`), complete O/C witness compatibility (`K-1`), harmful Intent, and numerical IOC--TEAG fusion are **not evaluated** for H3.
- **Archived Companion Packages (bundled untouched in `supplementary/`):**
  1. `Historical_RPO_H3_P3A_Final_Repro_and_Sec6_v0_7_3.zip` (`v0.7.3`, SHA-256 `a7b4f37e6978225c174206941085ca6b9f694318c192dc74ad3976222ed0a5d9`) — frozen reproducibility reference archive containing the executed `v0.6.7-rc2` runner (`p3a_workflow.py`), 11/11 passing validation suite, Vallado SGP4 verification fixtures, separated freeze/authorization manifests, and SHA-256-verified `v0.7.0`/`v0.7.1` JSON outputs.
  2. `Historical_RPO_H3_P3A_Integration_Ready_v0_7_4.zip` (`v0.7.4`, SHA-256 `35dd31ee43c320e7532b50c385672279cda2e8d95e3db30ccff544a939c70da9`) — publication-integration companion archive documenting text refinements, provenance separation, and two-tier Space-Track reproducibility criteria while preserving `v0.7.3` untouched.

---

## Table S1. Separately Authorized Conditional 24-Hour Sensitivity Analyses (`H3-SUB24-1..4`, Secondary Sensitivities Only)

All 15 `(subwindow, cutoff)` evaluations completed with `0` SGP4 errors and `0.0` sampled hours below `1`, `5`, and `25 km` (numerical sampling estimates, not continuous-time bounds). **Nine of the 15** daily minima are **boundary-constrained** on the half-open `[start, end)` UTC interval (8 right-boundary-constrained at `23:59:59Z` on the 1 s grid / `23:59:59.9Z` on the 0.1 s CONV-1 grid, giving `Δt = 0.9 s`; 1 left-boundary-constrained at `00:00:00Z`). All 15 entries are **sampled numerical findings**, and their union does **not** constitute a certified continuous-time 96-hour contact bound.

| Subwindow (`[start, end)` UTC) | Cutoff (UTC) | Sampled `d_min` (km) | Sampled `t_min` (UTC, 1 s) | RIC `v_rel` (m/s) | TLE Age (d, `59103`/`68762`) | CONV-1 `Δd` (km) / `Δt` (s) | Sampling Regime |
|---|---|---:|---|---:|---|---|---|
| **H3-SUB24-1** (Oct 16–17) | 2026-10-12 00:00 | 9,252.379 | 2026-10-16T23:59:59Z | 70.531 | 5.38 / 5.25 | 0.044581 / 0.9 | Right-boundary-constrained |
| | 2026-10-13 12:00 | 377.904 | 2026-10-16T23:59:59Z | 1.369 | 3.72 / 3.72 | 0.001188 / 0.9 | Right-boundary-constrained |
| | 2026-10-15 00:00 | 375.055 | 2026-10-16T23:59:59Z | 1.360 | 2.73 / 2.33 | 0.001184 / 0.9 | Right-boundary-constrained |
| **H3-SUB24-2** (Oct 17–18) | 2026-10-12 00:00 | 3,346.097 | 2026-10-17T23:59:59Z | 71.383 | 6.38 / 6.25 | 0.061313 / 0.9 | Right-boundary-constrained |
| | 2026-10-13 12:00 | 355.628 | 2026-10-17T23:59:59Z | 0.885 | 4.72 / 4.72 | 0.000729 / 0.9 | Right-boundary-constrained |
| | 2026-10-15 00:00 | 351.268 | 2026-10-17T23:59:59Z | 0.915 | 3.73 / 3.33 | 0.000761 / 0.9 | Right-boundary-constrained |
| | 2026-10-16 12:00 | 235.696 | 2026-10-17T00:19:49Z | 1.119 | 0.69 / 0.82 | 0.000000 / 0.0 | Interior sampled minimum |
| **H3-SUB24-3** (Oct 18–19) | 2026-10-12 00:00 | 53.383 | 2026-10-18T12:05:55Z | 91.866 | 6.89 / 6.76 | 0.000002 / 0.2 | Interior sampled minimum |
| | 2026-10-13 12:00 | 335.257 | 2026-10-18T23:59:59Z | 0.338 | 5.72 / 5.72 | 0.000060 / 0.9 | Right-boundary-constrained |
| | 2026-10-15 00:00 | 329.052 | 2026-10-18T23:59:59Z | 0.357 | 4.73 / 4.33 | 0.000125 / 0.9 | Right-boundary-constrained |
| | 2026-10-16 12:00 | 570.462 | 2026-10-18T00:10:52Z | 0.821 | 1.68 / 1.81 | 0.000000 / 0.4 | Interior sampled minimum |
| **H3-SUB24-4** (Oct 19–20) | 2026-10-12 00:00 | 3,337.299 | 2026-10-19T00:00:00Z | 79.486 | 7.38 / 7.25 | 0.000000 / 0.0 | Left-boundary-constrained |
| | 2026-10-13 12:00 | 316.689 | 2026-10-19T23:53:08Z | 0.333 | 6.72 / 6.72 | 0.000000 / 0.5 | Interior sampled minimum |
| | 2026-10-15 00:00 | 308.343 | 2026-10-19T23:53:59Z | 0.321 | 5.73 / 5.33 | 0.000000 / 0.3 | Interior sampled minimum |
| | 2026-10-16 12:00 | 903.282 | 2026-10-19T00:02:10Z | 0.996 | 2.67 / 2.81 | 0.000001 / 0.3 | Interior sampled minimum |

---

## Table S2. Exact Selected Snapshot Ledger and `Test S1` Causal Leakage Diagnostic

Changes across cutoffs reflect changes in **cutoff-conditioned nominal predictions** rather than independently observed maneuvers or verified changes in actual spacecraft behavior.

| Cutoff (UTC) | `59103` `GP_ID` (`EPOCH` / `CREATION_DATE` UTC) | `68762` `GP_ID` (`EPOCH` / `CREATION_DATE` UTC) | Leaked Post-Cutoff Records Blocked (`Test S1`) | Naive Epoch-Only `Δd_min` / `Δv_ric` Shift |
|---|---|---|---|---|
| 2026-10-12 00:00 | `352096476` (`10-11T14:46:54Z` / `10-11T17:22:59Z`) | `352106589` (`10-11T17:53:58Z` / `10-11T19:06:30Z`) | `352131520` (`59103`), `352140877` (`68762`) | `+0.889 km` / `+1.921 m/s` |
| 2026-10-13 12:00 | `352237628` (`10-13T06:36:01Z` / `10-13T10:43:14Z`) | `352246982` (`10-13T06:37:04Z` / `10-13T10:43:14Z`) | None (0 / 0) | `0.000 km` / `0.000 m/s` |
| 2026-10-15 00:00 | `352343906` (`10-14T06:29:29Z` / `10-14T11:10:43Z`) | `352355467` (`10-14T16:03:49Z` / `10-14T19:06:16Z`) | `352380518` (`59103`) + 1 (`68762`) | `+2.059 km` / `~0.000 m/s` |
| 2026-10-16 12:00 | `352522060` (`10-16T07:51:56Z` / `10-16T10:10:41Z`) | `352530412` (`10-16T04:40:53Z` / `10-16T10:10:41Z`) | None (0 / 0) | `0.000 km` / `0.000 m/s` |

---

## Table S3. Apr–Aug 2026 Empirical Catalog-Consistency Residuals

*Diagnostic of non-maneuvering catalog-to-catalog self-consistency only—not certified physical uncertainty bounds or covariance ellipsoids.* (`59103`: 547 epochs, 13 maneuver clusters; `68762`: 412 epochs, 10 maneuver clusters; 0 SGP4 errors; 0 MAD fallbacks.)

| Nominal Lead | `59103` p95 (`n`) | `68762` p95 (`n`) | Pairwise Quadrature p95 | Pairwise Linear-Sum p95 |
|---|---:|---:|---:|---:|
| 1.0 d | 1.175 km (446) | 0.804 km (331) | 1.423 km | 1.978 km |
| 3.0 d | 5.668 km (360) | 3.009 km (271) | 6.417 km | 8.676 km |
| 5.0 d | 19.622 km (305) | 8.985 km (223) | 21.582 km | 28.607 km |
| 7.0 d | 44.875 km (241) | 18.076 km (194) | 48.379 km | 62.951 km |

---

## Table S4. Reproducibility Criteria, Provenance Separation, and Space-Track Replication

- **Runtime pins:** Python `3.13.11`, `sgp4==2.27`, `numpy==2.5.5`.
- **Executed runner, validation suite, and Vallado reference fixtures (`v0.6.7-rc2`, preserved in `Historical_RPO_H3_P3A_Final_Repro_and_Sec6_v0_7_3.zip`):**
  - `p3a_workflow.py` — `2eef8acfe2ac3686fa5167bcb3cb766c284ecc1e732d68f8afc978568dc75a44`
  - `validation/run_p3a_validation.py` — `0f735fc54f9383877c0b1d6092f38564ba8867e1c8b8d90a62ca31faaf349fe9` (11/11 tests passing)
  - `external_references/SGP4-VER.TLE` — `d246d1d9d768ace445a38a965713fa9ba52d80fd8a41a0502ff83d7acffe2881`
  - `external_references/tcppver.out` — `687bf28dbe52df86e8e60ab5cb4a08d1aa3dbcaf4e63b1f7ab95f044fbe3833b` (68/68 points verified)
- **Separated freeze, authorization, and execution provenance:**
  - Archived pre-freeze base protocol (lineage only; legacy `"freeze_status": "not_approved"`): `392fe5482e5a19c4b692f105d9df23ef912c2a7e9dd34ba229e450895e324d20`
  - Effective freeze seal (`H3-frozen-design/0.4.2-final`, 2026-12-17T06:03:36Z): `e2fa7fe6ada6ed974169ecce50b36a037e193cbb722f603b3526c3e5c570894f`
  - Initial P3A signed approval (`v0.7.0`): `db69a35f7d481248c895a3332d50b4409623aa89cbe07b8f15748fd5dd367c7b`
  - Separate conditional 24 h signed authorization (`v0.7.1`): `dc4c8d831cb18d979c39311f25abc0536c3f52d2f4c1f23e89295a0f9abc67d4`
  - Original executed baseline `v0.7.0` `p3a_results.json`: `5e0fbb1fa0659690dce3454a72ec4a01f50795d3245d02327544f546bce3d1b4`
  - Additive secondary-analysis `v0.7.1` `p3a_results.json`: `e497a63d470c67b2193c23dee373d47e1baebfe8218c5a9e5f64018c4e0b4148`
- **Two Separate Reproducibility Criteria (Space-Track User Agreement Compliant):**
  Because the Space-Track User Agreement prohibits redistributing raw GP/TLE rows, replication is governed by two distinct criteria:
  1. **Exact replay:** Given the identical original input CSV bytes (`SRC-ST-GP-HISTORY-20261217`, SHA-256 `6b9d572e15e7425665b79e78050478faa437f19af610082080515a7947bc4fe4`), pinned software versions (`Python 3.13.11`, `sgp4==2.27`, `numpy==2.5.5`), and deterministic `p3a_workflow.py` (`2eef8acf…`), execution reproduces the archived `v0.7.0` (`5e0fbb1f…`) and `v0.7.1` (`e497a63d…`) JSON outputs bit-for-bit.
  2. **Independent reconstruction:** Independent researchers with their own Space-Track accounts query `gp_history` for `NORAD_CAT_ID` in `{59103, 68762}` (`2026-04-01` through `2026-10-20` UTC; fields `GP_ID`, `NORAD_CAT_ID`, `EPOCH`, `CREATION_DATE`, `TLE_LINE1`, `TLE_LINE2`). A newly retrieved export need not match the original CSV SHA-256 (column order, formatting, row order, or later catalog additions may differ); instead, independent reconstruction verifies that the retrieved dataset reproduces all eight principal `GP_ID` selections in Table S2 and the reported kinematic and catalog-consistency findings within declared numerical tolerances.
