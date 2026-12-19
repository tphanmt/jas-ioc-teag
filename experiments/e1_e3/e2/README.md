# Experiment E2: TEAG Evidence Contraction and Uncertainty Evaluation

E2-1.0.1 is a finite mathematical verification experiment for Journal Paper #1. It uses the unchanged E1 foundation in the sibling `../e1/` directory. The common 32-state assessment, K1 witness model, actor, target, effect, pathway catalog and 24-hour prospective horizon remain fixed. No historical evidence, dashboard, API, database or remote deployment is involved.

## Run from this directory

Python 3.10 or newer is required; verified with Python 3.12.14. Inference and the separate verifier use only the standard library. Test dependency: pytest 9.2.0. Optional figure dependency: Matplotlib 3.10.8.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-test.txt
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest -q
python -m e2_reference.run --output reproduced
python tests/verify_exports.py reproduced
# Optional manuscript figures:
python -m pip install -r requirements-figures.txt
python -m e2_reference.figures --results reproduced
```

On Windows, use the appropriate virtual-environment activation and set `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1` using your shell's syntax. No credentials or running Replit app are needed. Package installation requires registry access once.

From the bundle root, `python reproduce.py --output reproduced --figures` reruns E1 tests, E1 export verification, E2 tests, E2 export verification, and optional figures. It writes new reproduction outputs rather than replacing the original E1 verification files. Omit `--figures` when Matplotlib is unavailable. `python verify_integrity.py` checks the delivered hashes before a rerun.

## Source map

| File | Role |
|---|---|
| `e2_reference/model.py` | Fixed E1 domain, witness-derived threat and flat events; indicator/count functions |
| `e2_reference/kernels.py` | Explicit finite kernels; hard masks separated from positive graded evidence |
| `e2_reference/engine.py` | Sequential raw-state ledger, prior-capacity information, status gates and certificates |
| `e2_reference/fixtures.py` | Approved sequences, boundaries, sensitivity and additional edge cases |
| `e2_reference/run.py` | Deterministic JSON/CSV export and manifests |
| `e2_reference/negative_controls.py` | Clearly labeled intentionally wrong normalization algorithm; never production inference |
| `e2_reference/figures.py` | Figures from executed exports, with no new inference |
| `tests/e2_oracle.py` | Independent integer truth tables, rational fields, capacity-increment Choquet sums and Decimal logs |
| `tests/verify_exports.py` | Separate-process audit without primary evaluator imports |
| `tests/test_e2.py` | Acceptance tests and analytical expectations |
| `SCIENTIFIC_VERIFICATION_REPORT.md` | Verified findings, limitations, source register and E3 recommendations |
| `MANUSCRIPT_TABLES.md`, `manuscript_tables.tex` | Compact tables for subsequent manuscript development |

E1 supplies hypothesis enumeration, witness evaluation, minimum contraction, max normalization, event/complement bounds and finite Choquet integration. None of its source files was changed. The E2 import bootstrap resolves the sibling E1 path; keep the two experiment directories together.

## Outputs

The delivered `results/` records an executed run, not proposed results.

- `inputs.json`: every kernel, evidence ID, hard-mask authorization, frame version, full domain, function values and event membership. Human-readable decimal grades and exact represented binary-rational grades are both retained.
- `stages.json`: 187 stage records across 44 declared cases; complete raw/normalized fields, raw peaks, distinct statuses, local surprisal, raw impossibility, deformation, prior-capacity aggregate information, signed width changes, all tied threat/complement maximizers and hard-exclusion ledgers.
- `stage_summary.csv`, `boundary_outcomes.csv`, `sensitivity.csv`: compact tables. Empty CSV cells correspond to JSON null/withheld values, not zeros.
- `raw_scaling.json`: valid uniform raw-scaling diagnostics, separate from uniform evidence caps.
- `negative_controls.json`: intentionally wrong forward/reverse outcomes, explicitly labeled.
- `independent_reference.csv`, `independent_verification.json`: separate exact-rational reference and numerical discrepancy report.
- `pytest_e2.xml`, `test_run_e2.txt`, `pytest_e1_regression.xml`, `test_run_e1_regression.txt`: executed test evidence. Fresh E1 exports are in `e1_regression_artifacts/`; original E1 results remain in `../e1/results/`.
- `manifest.json`, `environment.json`: source/output hashes, versions, environment and deterministic case counts.
- `figures/`: three reviewed figures in PNG, PDF and SVG, plus plot data.

## Reporting conventions

All grades are synthetic algebra fixtures. Positive graded kernels use raw minimum; hard restrictions are separate Boolean masks with auditable exclusions. q=0 is a stipulated synthetic hard boundary. Raw fields are never reinflated before a subsequent minimum. Prior information capacities use the prior max-normalized field, not the posterior.

The information quantity is `S = C_Pi_prior(-ln(kappa))`, `I = 1-exp(-S)`. Surprisal is in nats; information and signed event-width reduction are dimensionless and distinct. Pathway-count integrals and their gap have units of modeled threat-pathway count, with no severity or expected-loss meaning. Per-step information is not summed into a validated cumulative quantity.

Hard masks do not receive the positive-kernel information functional in this reference. Their exact exclusions are recorded separately. Hard-zero local/raw logarithms are serialized as `positive_infinity`; no JSON NaN or nonstandard infinity is emitted. Already excluded support has zero additional deformation when both old and new grades are zero; no infinity-minus-infinity operation is performed.

At total contradiction, normalized fields, ordinary event bounds and posterior Choquet integrals are null. Unavailable calibration withholds numerical kernel evaluation. Incomplete coverage retains explicitly scoped modeled-pathway bounds but withholds mechanism-wide conclusions. Inconclusive compatibility retains the numerical field when authorized but withholds event-dependent quantities. These states are not labeled as generic conflict or as no threat.

Near-zero positive raw grades are preserved, including the smallest positive binary64 value. Exact binary input records let the independent verifier resolve its logarithm without treating the rounded decimal text `5e-324` as a different exact value. At very large finite surprisal, binary64 information content rounds to 1; `information_rounding` labels this and `information_content_complement = exp(-S)` remains positive. Diagnostic scaling rejects loss of positive support and normalized-coordinate distortion greater than 1e-12, including severe support-preserving subnormal rounding. These are representation limits, not scientific hard exclusions.

The original E1 temporal, coarse Capability/control and pathway-coverage qualifications remain in force. E2 does not revise them or implement E3.

## v1.0.1 correction and exact audit scope

The original verifier checked the mathematical quantities but did not validate all semantic reporting or summary CSVs. That limited pass was described too broadly. `PATCH_VALIDATION_REPORT.md` records the reproduced gaps and repairs. The E2 scientific definitions and all six original primary result artifacts are unchanged.

`tests/reporting_oracle.py` independently reconstructs the complete expected stage record from declared inputs. `tests/verify_exports.py` checks all keys, fields, list lengths, status precedence, withholding reasons/nulls, exclusion authorizations and ledgers, identity/order records, tied certificates and threshold records in `stages.json`, `raw_scaling.json` and `negative_controls.json`. It also checks all rows/columns of `stage_summary.csv`, `boundary_outcomes.csv` and `sensitivity.csv` against independent expectations. Missing files or malformed outputs fail closed with a nonzero CLI exit. The semantic audit does not rely on the checksum manifest.

The audit does not certify the scientific truth/calibration of the declared inputs, rendered plot pixels, free-form prose, execution logs, environment records, or source/archive integrity. Hash verification remains a separate check. The verifier's generated reference and audit report are its outputs rather than additional independently certified inputs. Reporting contracts are versioned; changing the contract requires updating its independent oracle deliberately.

The acceptance suite now passes 416 E2 tests, including 36 separately corrupted export scenarios, a nonzero-exit CLI corruption test, and a 128-factor subnormal scaling sweep. The reported `3e-323` distortion is rejected even though all products remain positive. Shape-preserving subnormal scaling is still allowed within the declared 1e-12 normalized-coordinate tolerance.
