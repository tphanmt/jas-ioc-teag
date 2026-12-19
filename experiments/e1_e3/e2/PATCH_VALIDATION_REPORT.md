# E2 v1.0.1 correction and verification scope

The external check identified two genuine gaps. They concern the coverage of verification and an extreme numerical safeguard; neither changes E2's scientific definitions or the reported synthetic findings.

## Reproduced failures

A disposable copy of the v1.0.0 exports was modified: every stage status became `INVALID`, all exclusion ledgers and withholding reasons became empty lists, and the stage-summary CSV was replaced by corrupted text. The original independent verifier returned exit code 0 and `passed`. The corrected verifier, run on that same disposable copy, returned exit code 1 and `failed`, with 216 discrepancies. This reproduction uses the semantic verifier directly; it does not depend on an archive-hash mismatch. See `results/checker_gap_reproduction.json`.

For the scaling counterexample, the completed Sequence A raw field was multiplied by the represented binary64 factor `3e-323`. Every product remained positive, but the unchecked normalized width changed from 0.19999999999999996 to 0.16666666666666663. The original guard accepted this because it checked only complete support loss. The revised guard rejects it explicitly as normalized-grade distortion.

## Repairs

The independent reporting oracle reconstructs expected records from the declared input kernels and context, using independent rational/Decimal calculations. It does not import primary E1/E2 evaluator modules or use the output hash manifest as its source of truth. Exact-key and array-length comparisons prevent a missing field or shortened threshold list from being silently ignored.

The semantic audit now checks every field of `stages.json`, `raw_scaling.json` and `negative_controls.json`, plus every row and column of `stage_summary.csv`, `boundary_outcomes.csv` and `sensitivity.csv`. This includes status precedence, withholding reasons and nulls, information-availability reasons, mechanism-wide scope, accepted/retained evidence identities, incoming identities, hard-mask authorizations, exact excluded/newly-excluded state IDs, all tied maximizers, and full Choquet threshold records. CSV expectations are reconstructed independently, rather than copied from potentially corrupted stage JSON. Missing files and malformed JSON/CSV fail closed with a failed audit report and nonzero CLI exit.

The scaling safeguard separately checks (1) preservation of positive support, and (2) the normalized shape of the represented products. For each coordinate it computes the before/after normalized ratios using exact `Fraction` values of the binary64 numbers and rejects a difference greater than 1e-12. This is a declared absolute normalized-coordinate tolerance, consistent with E2's numerical comparison policy; it is not a claim of exact invariance under every representable scale. Positive-support underflow and shape distortion have distinct rejection messages. Scaling a uniform field into the subnormal range can still be accepted when its normalized shape is preserved. Callers needing stronger precision should use a higher-precision or log-domain representation; this patch rejects unsuitable diagnostic scaling rather than implementing a new arithmetic backend.

## Executed regression evidence

The revised E2 suite passes 416 tests. It contains the original 248 tests plus 36 individually corrupted export scenarios, one combined-probe CLI failure test, and 131 scaling-guard tests. The latter include the reported counterexample, 128 consecutive positive-subnormal factors, a shape-preserving uniform subnormal field, and ordinary-scale/total-contradiction cases. All 36 semantic mutations are rejected. `results/mutation_audit.json` lists the actual executed scenarios and references their JUnit evidence.

The independent semantic/mathematical audit passes all 187 original stage records and six primary result artifacts, with 34,181 numerical comparisons, 14,482 reporting checks, and maximum absolute numerical discrepancy 4.440892098500626e-16. The original six primary artifacts are byte-identical to v1.0.0: `stages.json`, `stage_summary.csv`, `boundary_outcomes.csv`, `sensitivity.csv`, `raw_scaling.json`, and `negative_controls.json`. Source/version manifests and verification reports are regenerated.

E1 is unchanged and its 352-test regression suite is rerun separately. The bundle reproduction script reruns E1 and E2 tests and both independent export audits into a separate output directory. Test logs, independent-audit reports and refreshed reproduction records accompany this correction.

## Limits of certification

A passing semantic audit certifies the listed primary result JSON/CSV files against the declared inputs, the independent mathematical oracle, the versioned reporting contract and the stated numerical tolerance. It does not certify empirical calibration, source truth, operational validity, rendered plot pixels, free-form scientific prose, execution logs, environment metadata, or source/archive integrity. Integrity is checked separately by hashes. The verifier's own generated reference CSV and audit report are outputs of the audit, not additional data independently checked by that same audit.

The appropriate claim is that E2's declared mathematical and reporting contracts pass their explicit acceptance and adversarial tests. A blanket claim that every aspect of the package is fully verified is not warranted. No scientific-definition change is required by either correction.
