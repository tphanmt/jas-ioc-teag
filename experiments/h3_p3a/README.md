# Historical Case H3 (Phase P3A): Retrospective Creation-Date-Gated O-1 Ballistic Characterization

**Release Mode:** Executable SGP4/Vallado validation + two-tier Space-Track replication (no raw Space-Track GP/TLE rows redistributed).

## Scope & Retrospective Design Clarification
- Evaluates **only** nominal ballistic separation and RIC relative speed (`O-1`) for NORAD 59103 (reference) and NORAD 68762 (assessed) over October 2026 windows.
- Protocol `H3-frozen-design/0.4.2-final` (effective freeze seal `2026-12-17T06:03:36Z`) was a **retrospective pre-execution parameter freeze**, not a prospective October 2026 preregistration.
- Maneuvered physical accessibility (`O-2`), spacecraft Capability (`C-2`), complete O/C compatibility (`K-1`), harmful Intent, and numerical IOC–TEAG fusion are **not evaluated** for H3.

## Executed Code, Fixtures, and Archived Outputs (Unchanged from `v0.7.3`)
- `p3a_workflow.py` (`v0.6.7-rc2`, SHA-256 `2eef8acf...`)
- `validation/run_p3a_validation.py` (11/11 passing validation suite, SHA-256 `0f735fc5...`)
- `external_references/SGP4-VER.TLE` & `external_references/tcppver.out` (68/68 Vallado SGP4 reference states)
- `provenance/` & `references/` (separated pre-freeze protocol, freeze seal, and signed `v0.7.0`/`v0.7.1` authorization manifests)
- `archived_outputs/p3a_results_v0_7_0.json` & `archived_outputs/p3a_results_v0_7_1.json` (aggregate outputs only; zero raw TLE lines)

## Executable Validation Command (No Space-Track Credentials Required)

```bash
python3 experiments/h3_p3a/validation/run_p3a_validation.py
```

## Two-Tier Space-Track Replication
1. **Exact replay:** Requires original frozen input CSV `SRC-ST-GP-HISTORY-20261217` (SHA-256 in `manifests/RESTRICTED_INPUTS.md`) under `Python 3.13.11`, `sgp4==2.27`, `numpy==2.5.5`.
2. **Independent reconstruction:** Query Space-Track `gp_history` with your own credentials for `NORAD_CAT_ID` in `{59103, 68762}` (`2026-04-01` to `2026-10-20` UTC; fields `GP_ID`, `NORAD_CAT_ID`, `EPOCH`, `CREATION_DATE`, `TLE_LINE1`, `TLE_LINE2`) and verify reproduction of all 8 principal `GP_ID` selections in `supplementary/H3_P3A_SUPPLEMENTARY_MATERIAL.md` (Table S2) and Table 4 metrics.
