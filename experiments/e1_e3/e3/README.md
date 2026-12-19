# Experiment E3: Provenance, Dependency-Aware Inference and Historical Replay

E3-1.0.0 adds an isolated provenance/authorization/replay layer to the unchanged E1 and corrected E2 v1.0.1 packages. It implements P1–P6, assertion semantics, D1–D8 and R1–R8, plus alternative-support and retrospective-discovery checks. It is a synthetic research-verification package, with no operational integrations or source-truth classifier.

## Reproduce

Python 3.10 or newer (executed with Python 3.12.14). Inference and independent verification use the standard library. Tests require pytest 9.2.0.

From the bundle root:

```bash
python -m pip install -r experiments/e3/requirements-test.txt
python verify_integrity.py
python reproduce.py --output reproduced
```

This runs E1, E2 and E3 in separate processes, including their tests and independent export audits. It writes new outputs under `reproduced/` without overwriting original experiment results. Optional `--figures` regenerates E2 figures if its Matplotlib dependency is installed.

From `experiments/e3/` alone:

```bash
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest -q
python -m e3_reference.run --output reproduced
python tests/verify_exports.py reproduced
```

On Windows, set the environment variable with your shell's syntax. Keep sibling `experiments/e1/` and `experiments/e2/` directories present; the bootstrap imports their stable reference interfaces. No database, API key, account, Replit session or network service is needed after installing test dependencies.

## Modules

| File | Responsibility |
|---|---|
| `evidence.py` | Frozen atomic evidence schema, duplicate-ingestion ledger and source-time policy |
| `graph.py` | Typed immutable DAG, deterministic ancestors/roots/descendants and versioned graph identity |
| `authorization.py` | Fixture-stipulated qualification, eligibility, revocation and alternative-route reevaluation |
| `validation.py` | Structural identity/scope/operation validation, separate from source truth |
| `fusion.py` | Authorized constraints enter unchanged E2; withheld and defective-control paths are explicit |
| `replay.py` | Immutable serialized assessment records and full recomputation from the vacuous field |
| `fixtures.py` | Exact controlled source, observation, rule, model and revision inputs |
| `reporting.py`, `run.py` | Stable JSON/CSV exports and reproducibility manifests |
| `tests/oracle.py` | Independent relational graph closure, qualification and rational/Decimal inference |
| `tests/reference_checks.py` | Separately transcribed protocol anchors |
| `tests/verify_exports.py` | Independent full-field semantic audit of eight declared result files |
| `tests/test_negative_controls.py` | Corrupted-output and intentionally defective-treatment detection |

## Executed results

The delivered results contain 25 cases and 45 immutable assessment snapshots. E3 passes 154 tests, including 40 corruption/negative-control scenarios and a failing-CLI check. E1's 352 and E2's 416 tests remain passing. Test counts describe executed checks, not independent scientific findings.

Start with `SCIENTIFIC_VERIFICATION_REPORT.md` and `MANUSCRIPT_TABLES.md`. `PROTOCOL_E3.md` preserves the supplied work order, and `REFERENCE_EXPECTATIONS.json` records approved/independently derived fixture references. These expectations are checked independently and never determine primary inference outputs.

## Primary exports and exact audit scope

| Result file | Content |
|---|---|
| `inputs.json` | Full source/evidence/constraint/step manifests, stipulations, fixed frame and protocol references |
| `assessments.json` | Every immutable snapshot, raw/normalized fields, numerical and conflict/exclusion ledgers, bindings, graph, eligibility, revision and explanations |
| `evidence_manifest.json` | Sources/versions, observation roots, eleven-field atomic evidence and limitations |
| `graphs.json` | Typed, version-specific provenance graphs |
| `authorization.json` | Decisions, active derivations, lineage queries, dependencies, eligibility and routing explanations |
| `revisions.json` | Changed upstream objects, affected descendants, retained/removed constraints and restored raw states |
| `numerical_comparisons.csv` | Full assessment-level comparison table |
| `historical_eligibility.csv` | Historical cutoffs, access policy, analytical version and result |
| `constraint_routing.csv` | Source-root/target/authorization projection with stable IDs |

The independent semantic audit checks every field in the five listed result JSONs after `inputs.json`, plus every row/column/null in the three listed CSVs. Expected results come from declared input manifests, independent graph closure/qualification, exact rational arithmetic, Decimal information diagnostics and protocol anchors. It does not import primary experiment code or use file hashes as a substitute for semantic checking. Record and graph hashes have separate consistency checks; adversarial tests rehash corrupted records to ensure semantic detection still works.

The audit does not establish the scientific truth/calibration of stipulated inputs, source authenticity, real independence, operational validity, prose correctness, rendered figures, runtime-log truth or source/archive integrity. Integrity is checked separately. The verifier's own report and reference CSV are audit outputs rather than additional data certified by themselves.

Ancillary outputs include `independent_verification.json`, `independent_reference.csv`, `mutation_audit.json`, `pytest_e3.xml`, `test_run_e3.txt`, `manifest.json`, `environment.json`, and the bundle-level reproduction validation. Original E1/E2 source and result files remain unchanged.

## Scientific and reporting conventions

The five Boolean coordinates, K1 witness semantics and absolute time interval [0,24] remain fixed. Advancing the information cutoff does not restart a 24-hour horizon. Public, actual-acquisition and actual-processing policies have distinct time gates. The atomic public-availability field is also enforced. Retrospectively discovered pre-cutoff public material is distinguished from what an analyst acquired. Reconstruction timestamps and record kinds prevent later analysis from being presented as an earlier warning.

IDs are stable within a case; cross-case identity is the pair `(case_id, object_id)`. Graphs are audit registries: inactive/ineligible source objects remain visible with their timestamps, but only eligible active derivations enter inference. Graphs include only the selected analytical rule/model versions (and models of retained upstream products). Later v2 analytical definitions do not appear in the original v1 graph. R6's ordered records are comparison snapshots across cutoffs/policies, not a claim that one historical analyst changed access policy in that order.

Each alternative route requires all its declared evidence/products, but a constraint can remain supported by another valid route. Changed upstream objects identify potentially affected descendants, not a blanket deletion list. Root withdrawal does not delete the source document or claim it false. Active source-version status and active atomic-observation status are distinct.

Repeated atomic ingestion records duplicate attempts without another evidentiary act. Repeated publications can share one canonical constraint. Distinct observations with identical kernels remain separate; canonical minimum still gives no extra raw contraction. Different legitimate routes from one root remain permitted. Shared analytical models and assumptions are retained even when observation roots differ.

Limited maneuvering Capability in P4/D4 stays qualitative because the fixed 32-state domain has no separate limited-function coordinate; it is not silently mapped to complete C_A. R2 instead expressly stipulates a synthetic observation qualified for both access and complete contact-effect functionality. This is not a maneuver-only inference.

D7 chooses numerical withholding because its fixture provides no unique authorized joint compatibility representation. Unknown dependence does not universally prohibit minimum contraction; this is an operation-authorization gate, not a new independence requirement or source-weighting rule. Unavailable values remain null/empty CSV cells, not zero.

Information diagnostics are deterministic per-constraint replay diagnostics inherited from E2, not counts of independent observations and not a validated cumulative information total. When one root supports multiple constraints, the diagnostic list must not be interpreted as multiple independent evidentiary acts. Full replay recomputes earlier diagnostics without claiming that duplicate ingestion is new information.

All source-quality, rule-authorization and independence-of-generation judgments are fixture stipulations. No source-count multiplier, credibility weight, probability-of-harm interpretation, entropy threshold, observed-execution prerequisite or E4 implementation is introduced.
