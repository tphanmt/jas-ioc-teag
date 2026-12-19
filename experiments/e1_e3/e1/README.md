# Experiment E1: Joint Pathway Compatibility

Finite research reference implementation, version E1-1.0.0. This package is an isolated addition under `Research-Dash/experiments/e1/`; it does not change the dashboard, API, database, or historical case data.

## Reproduce

Use Python 3.10 or newer (verified with Python 3.12.14). Runtime inference uses only the standard library. From this directory:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-test.txt
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest -q --junitxml=results/pytest.xml
python -m e1_reference.run --output results
python tests/verify_exports.py results
```

The environment variable prevents unrelated, globally installed pytest plugins from affecting this bounded suite. On Windows, activate `.venv\Scripts\activate` and set the equivalent environment variable before pytest. No Replit login, API key, database, network service, or Node installation is needed to run inference or the independent verification script. Installing pytest requires package access once.

To integrate, copy this directory to `experiments/e1/` in the existing repository, then run the commands above there. No production module imports this experiment. The original uploaded repository has not been pushed to Replit or any remote.

## Files

| Location | Purpose |
|---|---|
| `e1_reference/hypotheses.py` | 32-state domain; 64-state interface refinement for K5 |
| `e1_reference/events.py` | Flat, pathway-label, full joint event predicates |
| `e1_reference/witnesses.py` | Physical, functional, and coupling checks over every candidate |
| `e1_reference/inference.py` | Raw min-contraction, normalization, dual bounds, paired Choquet integrals |
| `e1_reference/run.py` | Scenario execution and reproducible exports |
| `tests/oracle.py` | Independent integer truth tables and exact rational reference calculations |
| `tests/verify_exports.py` | Separate-process audit of exported fields and results; no production imports |
| `tests/test_e1.py` | Acceptance suite and mathematical boundary checks |
| `VERIFICATION_REPORT.md` | Scientific interpretation, assumptions, source register and review decisions |
| `results/model_comparisons.csv` | 36 comparison rows covering the 12 required scenario/configuration runs |
| `results/results.json` | Bounds, raw peaks, and every tied threat/non-threat maximizing configuration |
| `results/fields.json` | Every configuration, compatibility grade, surprisal, and event membership |
| `results/witness_audit.json` | Exhaustive per-candidate physical, functional and coupling checks for K1–K6 |
| `results/inputs.json` | Versioned frame, evidence and complete pathway specifications |
| `results/independent_reference.csv` | Exact rational reference values |
| `results/independent_verification.json` | Separate-process discrepancies and maximum numerical error |
| `results/manifest.json` | SHA-256 source/input and core output hashes |
| `results/pytest.xml`, `results/test_run.txt` | Executed acceptance evidence |
| `results/environment.json` | Actual execution environment |

`K6_B_favored` explicitly uses `(0,1,0,1,1)`; it is not the S2 assignment. K1 is the common compatibility fixture for S0–S3. S1 q=0.2 appears once and serves both the main scenario table and sensitivity sweep.

## Mathematical conventions

All base configurations remain structurally valid. Threat-event failure does not prune the domain or lower the evidence field. Unconstrained coordinates have compatibility one. Evidence caps are conjoined by minimum on their original raw scale. The raw peak is retained. Only normalized consistent fields receive ordinary possibility, necessity, width and Choquet outputs. Zero peak withholds normalized outputs. The paired integral returns `(necessity integral, possibility integral)`; displayed event triples use `(possibility, necessity, width)`.

Witnesses are exhaustively enumerated on integer hours 0 through 24, two symbolic interfaces, and one reference control mode: 50 candidates per pathway and completion. Intervals are closed and the modeled interaction has zero dwell duration. These are synthetic reference conventions, not physical thresholds or claims about spacecraft performance. Unknown interface characteristics retain both completions; K5 refines the hypothesis domain instead of setting compatibility to zero.

Review the Capability/control interpretation and finite-domain limitations in the report before extending this model. Possibility and necessity describe evidential admissibility within this model, not probabilities of future harmful action.
