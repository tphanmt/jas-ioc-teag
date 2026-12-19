# Implement Experiment E2 — TEAG Evidence Contraction and Uncertainty Evaluation

## Research context

I am developing Journal Paper #1 from my PhD dissertation research on TEAG-based hybrid orbital and socio-technical Space Domain Awareness for prospective deliberate co-orbital RPO threat assessment.

Experiment E1 — Joint Pathway Compatibility has been implemented and independently verified under synthetic reference conditions.

Your assignment is to **integrate, implement, execute, independently verify, and document Experiment E2**, covering four approved components:

- E2.1 — Evidence Contraction and Sequential Inference
- E2.2 — Threat Possibility, Necessity, Epistemic Width, and Paired Choquet Evaluation
- E2.3 — Evidence Surprisal, Information Content, and Ignorance Reduction
- E2.4 — Conflict, Normalization, Boundary Conditions, and Sensitivity

E2 is a mathematical and computational verification experiment. It is not an empirical calibration study or operational threat-detection evaluation.

## 1. Authoritative sources

Read the attached materials in this order:

1. `Methodology_Specification_Working_Draft_2026-11-15.pdf`, particularly Chapters 5–6 and Chapter 9.
2. The verified `E1_Joint_Pathway_Compatibility(1).zip` package, including `README.md`, `VERIFICATION_REPORT.md`, reference implementation, tests, and exported results.
3. `COE362_PossibilityTheory (1).pdf`, particularly the sections on joint possibility, minimum contraction, conflict, TEAG information, and Choquet integrals.
4. `Tiffany_Guidance_Nov5.pdf`, for the overarching IOC/TEAG research intent.

The Methodology Specification governs definitions, scientific interpretation, and reporting conventions.

If any expected numerical result conflicts with the authoritative mathematical definitions, independently derive the correct result and report the discrepancy. Do not hardcode an expected answer or silently alter the methodology.

## 2. Integrate with E1

Inspect and reproduce the existing E1 package before modifying anything.

E1 contains:

- `e1_reference/hypotheses.py`
- `e1_reference/events.py`
- `e1_reference/witnesses.py`
- `e1_reference/inference.py`
- `e1_reference/run.py`
- Independent verification and pytest tests
- Reproducible experiment manifests and exported results

Its scientific verification report records 352 passing tests and an independent rational-arithmetic check of the exported calculations.

Use E1 as the common reference model.

Create a new isolated directory:

`experiments/e2/`

Reuse or extend E1's tested hypothesis, event, inference, and Choquet utilities as appropriate. Avoid duplicated incompatible implementations.

Do not modify the dashboard, production API, database, historical case data, or unrelated research code.

Preserve the E1 acceptance results. If limited corrections to shared utilities are scientifically or technically necessary, explain and test them explicitly.

If the live Replit repository is unavailable, implement E2 against the supplied verified E1 archive and report that integration limitation. Do not claim remote changes or deployment that did not occur.

## 3. Preserve the assessment model

Use the same 32-state hypothesis domain:

`h = (O_A, O_B, C_A, C_B, I)`

Each variable is Boolean.

Retain:

- Assessed mechanism: contact-based interference
- Adverse effect: deliberate degradation of target attitude-pointing performance through mechanical contact
- Pathway A: direct body-interface contact
- Pathway B: appendage capture/manipulation
- Synthetic prospective horizon: 24 hours
- Fixed common assessment frame and version
- E1's coarse functional-Capability interpretation and pathway-compatibility qualifications

For E2's primary reference scenarios, both interaction pathways are stipulated compatible under E1's K1 fixture.

Define the threat event:

`T = I AND ((O_A AND C_A) OR (O_B AND C_B))`

Preserve the full witness-based interpretation of this event. The Boolean formula is the approved shortcut for the fixed compatible-pathway fixture.

Do not substitute minimum-of-separately-aggregated IOC scores.

Do not change the spacecraft state, horizon, pathway catalog, or mechanism midway through an evidence sequence. This experiment concerns accumulating evidence about a fixed assessment, not dynamical propagation.

All numerical compatibility grades are synthetic algebra fixtures.

## 4. Implement E2.1 — Evidence contraction

Start with a vacuous possibility field:

`pi_0(h) = 1` for every configuration.

Synthetic evidence favoring a Boolean assignment assigns:

- Compatibility 1 to matching configurations.
- Compatibility `q = 0.2` to nonmatching configurations.

Unconstrained variables contribute no restriction.

Apply canonical raw minimum contraction:

`r_k(h) = min(r_(k-1)(h), kappa_k(h))`

Retain:

- Every accepted evidence kernel
- Complete raw field after each step
- Raw consistency peak
- Normalized reporting field when authorized
- Threat and complement maximizing configurations
- Event possibility, necessity, and width
- Evidence order and identifiers

Implement these sequences.

### Sequence A — Compatible IOC evidence

1. Initially vacuous.
2. Evidence favors `O_A = 1`.
3. Evidence favors `C_A = 1`.
4. Evidence favors `I = 1`.

Expected threat results `(Pi, N, W)`:

| Stage | Expected |
|---|---|
| Initial | (1, 0, 1) |
| After O | (1, 0, 1) |
| After C | (1, 0, 1) |
| After I | (1, 0.8, 0.2) |

### Sequence B — Pathway mismatch

Accumulate:

1. `O_A = 1`, `C_B = 1`, `I = 1`.
2. Add `C_A = 0`.
3. Add `O_B = 0`.

Expected flat IOC results at all three stages:

`(1, 0.8, 0.2)`

Expected pathway-compatible joint results:

| Stage | Expected |
|---|---|
| Initial three observations | (1, 0, 1) |
| Add `C_A = 0` | (1, 0, 1) |
| Add `O_B = 0` | (0.2, 0, 0.2) |

### Sequence C — Non-harmful Intent favored

Evidence favors:

`O_A = 1`, `C_A = 1`, `I = 0`

Expected:

`(0.2, 0, 0.2)`

### Sequence D — Contradictory graded evidence

Process two observations:

`O_A = 1`, followed by `O_A = 0`

Both have disagreement grade 0.2.

Expected:

- Raw peak `K = 0.2`
- Normalized field uniformly 1
- Threat results `(1, 0, 1)`

Preserve the raw conflict record. The vacuous normalized field does not erase the evidential disagreement.

### E2.1 verification

Test:

- Pointwise raw contraction monotonicity
- Commutativity, associativity, and idempotence of raw minimum
- Batch versus incremental equality
- Evidence-permutation invariance of the terminal raw field
- Alpha-cut intersection
- Preservation of zero support
- Retention of the raw consistency peak
- Correct threat/complement witnesses
- Reproducibility

Distinguish mathematical idempotence of a kernel from scientific provenance and source independence, which will be examined more fully in E3.

## 5. Implement E2.2 — Event bounds and paired Choquet evaluation

For each normalized field, evaluate:

`Pi(T) = max(pi(h) for h in T)`

`N(T) = 1 - max(pi(h) for h outside T)`

`W(T) = Pi(T) - N(T)`

Use the correct empty-set conventions.

Verify:

`0 <= N(T) <= Pi(T) <= 1`

Positive necessity must imply possibility 1.

Implement the paired Choquet integrals for a bounded nonnegative function:

`C_N(f) = integral N({h : f(h) >= t}) dt`

`C_Pi(f) = integral Pi({h : f(h) >= t}) dt`

Use finite level-set summation, with an independent verification procedure.

### Indicator function

For `f(h) = 1_T(h)`, verify:

`C_N(f) = N(T)`

`C_Pi(f) = Pi(T)`

### Nonbinary pathway-count verification function

Define:

`f_paths(h) = I*(O_A*C_A + O_B*C_B)`

It counts how many of the two modeled pathways satisfy the prospective threat conditions under the fixed compatible-pathway fixture.

This is a verification-only cardinal count. It is **not an operational danger, severity, or expected-loss score**.

Expected results:

| Evidence condition | Threat pair [N, Pi] | Pathway-count Choquet pair [lower, upper] |
|---|---|---|
| Complete ignorance | [0, 1] | [0, 2] |
| Sequence A complete | [0.8, 1] | [0.8, 2] |
| Sequence B complete | [0, 0.2] | [0, 0.4] |
| Sequence C complete | [0, 0.2] | [0, 0.4] |
| Sequence D complete | [0, 1] | [0, 2] |

The pathway-count function has thresholds:

- `f_paths >= 1`: at least one compatible threat pathway.
- `f_paths >= 2`: both compatible threat pathways.

Verify the paired integrals from these level sets.

Also test:

- Constant functions
- Zero-valued functions
- Tied function levels
- Monotonicity of the Choquet pair
- Lower integral never exceeding upper integral
- Indicator recovery
- Correct interpretation and units of the generalized integral gap

Do not introduce an empirically unvalidated operational-concern function.

## 6. Implement E2.3 — Surprisal and event-specific information

For positive evidence compatibility:

`psi_k(h) = -ln(kappa_k(h))`

For positive raw possibility:

`Phi_k(h) = -ln(r_k(h))`

Verify:

`Phi_k(h) = max(Phi_(k-1)(h), psi_k(h))`

Actual incremental raw deformation is:

`max(0, psi_k(h) - Phi_(k-1)(h))`

Implement TEAG v13 upper aggregate surprisal:

`S_k = integral Pi_prior({h : psi_k(h) >= t}) dt`

The capacity must be formed from the **prior normalized field**.

Information content is:

`I_k = 1 - exp(-S_k)`

Event-specific signed width reduction is:

`DeltaW_k = W_(k-1)(T) - W_k(T)`

Do not treat these three quantities as interchangeable.

### Surprisal test A — Equal information, differing resolution

For each of the three observations in Sequence A:

- `S_k = ln(5)`, approximately 1.609438
- `I_k = 0.8`

Expected event-width reductions:

- Opportunity observation: 0
- Capability observation: 0
- Intent observation: 0.8

This demonstrates that information content and threat-event resolution differ.

### Surprisal test B — Opposite Intent observations

Compare two sequences with `O_A = 1` and `C_A = 1`, differing only in final Intent evidence:

- `I = 1`: `(Pi, N, W) = (1, 0.8, 0.2)`
- `I = 0`: `(Pi, N, W) = (0.2, 0, 0.2)`

Both final observations have:

`S = ln(5)`, `I = 0.8`, and `DeltaW = 0.8`.

They yield different threat assessments despite equal aggregate information.

### Surprisal test C — Nonbinding evidence

After completing Sequence A, introduce a distinct synthetic kernel:

- Compatibility 1 when `O_A = 1`.
- Compatibility 0.5 when `O_A = 0`.

The existing raw field already caps `O_A = 0` states at 0.2.

Expected:

- Raw field unchanged
- Incremental deformation zero everywhere
- Aggregate surprisal `S = 0.2*ln(2)`, approximately 0.138629
- Information content approximately 0.129449
- Threat width unchanged at 0.2

This is an algebraic distinction between incoming surprisal and additional contraction.

### Surprisal test D — Information with increased normalized width

After Sequence A, introduce a uniform compatibility kernel of 0.2.

Expected:

- Raw peak decreases from 1 to 0.2
- Final normalized field is vacuous
- Threat width increases from 0.2 to 1
- `DeltaW = -0.8`
- `S = ln(5)`
- `I = 0.8`

This verifies that incoming evidence can produce positive aggregate surprisal while the normalized threat event becomes less discriminating.

Do not add per-step information-content values to claim a validated cumulative information quantity. Per-step surprisal may depend on the evolving prior capacity and evidence order.

## 7. Implement E2.4 — Boundary conditions and sensitivity

Build explicit boundary fixtures.

| Fixture | Description | Expected `(K, Pi, N, W)` |
|---|---|---|
| B0 | Vacuous field | (1, 1, 0, 1) |
| B1 | Uniform compatibility cap 0.2 | (0.2, 1, 0, 1) |
| B2 | Opposing graded observations about `O_A` | (0.2, 1, 0, 1) |
| B3 | Contradictory hard restrictions `O_A=1` and `O_A=0` | K=0; normalized results withheld |
| B4 | Hard restriction `I=0` | (1, 0, 0, 0) |
| B5 | Hard restrictions `I=1, O_A=1, C_A=1` | (1, 1, 1, 0) |
| B6 | Sequence A plus uniform cap 0.5 | (0.5, 1, 0.6, 0.4) |
| B7 | Sequence A plus uniform cap 0.2 | (0.2, 1, 0, 1) |
| B8 | Unknown Intent, with tied threat and non-threat maximizers | (1, 1, 0, 1) |

Treat hard restrictions separately from ordinary graded evidence. Their exact-exclusion meaning is stipulated in these synthetic scenarios; do not infer real-world exclusion rules from arbitrary grades.

When `K = 0`, withhold normalized possibility, necessity, width, and posterior Choquet integrals. Do not report zero as a substitute for an undefined quantity.

### Raw-equivalent normalization regression

Use two synthetic kernels over the fixed threat event:

| Kernel | Threat configurations | Non-threat configurations |
|---|---|---|
| kappa_1 | 0.5 | 0.25 |
| kappa_2 | 0.4 | 1 |

The correct raw conjunction is:

- Threat raw grade 0.4
- Non-threat raw grade 0.25
- Raw peak 0.4

Expected normalized event result:

`(Pi, N, W) = (1, 0.375, 0.625)`

The correct result must be independent of evidence order.

If only normalized state is stored, reconstruct the raw scale using the previous raw peak before the next minimum operation.

Include a negative regression test showing that an incorrectly implemented normalize-after-each-step procedure can give:

- Forward order: `(0.8, 0, 0.8)`
- Reverse order: `(1, 0.375, 0.625)`

The production evaluator must use the raw-equivalent implementation and pass both order tests.

### Synthetic compatibility sensitivity

Vary:

`q in {0, 0.01, 0.1, 0.2, 0.5, 0.8, 1}`

For the complete compatible-Pathway-A fixture:

- Threat possibility = 1
- Necessity = 1 − q
- Width = q

For the complete pathway-mismatch fixture:

- Threat possibility = q
- Necessity = 0
- Width = q

Treat `q=0` as an exact synthetic boundary, not justification for zeroing real evidence grades.

Also vary uniform compatibility caps and verify:

- Raw peak and normalized results are separately reported.
- Uniform raw scaling preserves the normalized field when scaling is mathematically valid.
- Changing the compatibility calibration of individual channels does not automatically preserve numerical widths or information measures.
- Small positive grades are not silently truncated to zero.

### Additional edge cases

Test:

- Empty and universal events
- Positive subnormal raw fields
- Total contradiction
- Multiple maximizing configurations and deterministic tie handling
- Positive support versus the zero alpha-cut
- Near-zero positive values
- Valid hard masks and auditable exclusions
- Explicitly unavailable numerical calibration
- Incomplete pathway coverage
- Inconclusive compatibility evaluation

Do not collapse these conditions into a generic conflict flag.

## 8. Independent verification

The primary evaluator and the independent mathematical oracle must be separately implemented.

Use exact rational arithmetic where applicable and independently calculate:

- Raw fields
- Evidence and event maxima
- Normalization peaks
- Possibility, necessity, and width
- Finite Choquet sums
- Sensitivity formulas

For logarithmic information calculations, use independently derived analytical formulas and appropriate floating-point comparisons.

Use a nominal absolute numerical tolerance of `1e-12` for elementary finite calculations, with zero relative tolerance where appropriate. Document justified exceptions.

The independent verifier must not obtain its expected outputs by calling the same inference functions being tested.

Run all E1 tests again and confirm regression compatibility.

## 9. Required outputs

Deliver the following.

### A. Executable E2 implementation

An isolated Python experiment in `experiments/e2/` using the existing E1 foundation.

### B. Automated test suite

Full pytest coverage of E2.1–E2.4, including correct handling of intentionally failing negative-control implementations.

### C. Independent verification

A separate reference calculation and export-verification script, with numerical discrepancy reports.

### D. Reproducible experiment results

Provide machine-readable exports for:

- Per-stage raw and normalized fields
- Threat possibility, necessity, and width
- Raw peak and conflict status
- Evidence kernels and identifiers
- Surprisal and information-content values
- Choquet function definitions and threshold sets
- Paired Choquet outputs
- Maximizing threat and non-threat configurations
- Sensitivity sweep results
- Boundary-test outcomes
- Withheld quantities and reasons

### E. Scientific verification report

Include:

1. Experimental objectives and scientific hypotheses.
2. Implementation design and reuse of E1.
3. Tests actually executed and their outcomes.
4. Analytical expectations versus actual results.
5. Independent verification and discrepancies.
6. Figures and tables suitable for later journal-manuscript development.
7. Interpretation of what E2 mathematically demonstrates.
8. Explicit limitations concerning measurement and evidence calibration.
9. Unresolved scientific decisions or implementation limitations.
10. Recommendations for E3 without implementing E3.

### F. Reproducibility package

Provide:

- README and execution commands
- Test dependencies
- Exact input manifests
- Version information and hashes
- Test logs
- Result exports
- Scientific verification report

Package E2 with everything needed to rerun it alongside E1.

Do not modify the existing E1 archive in place or silently overwrite its original verification outputs.

## 10. Scientific boundaries

Do not:

- Implement E3, E4, or E5.
- Introduce actual orbital case evidence.
- Assign numerical compatibility values to real Capability or Intent claims.
- Claim possibility values are probabilities of future harmful action.
- Interpret the pathway-count function as threat severity.
- Invent operational concern weights or decision thresholds.
- Introduce an unsupported geometric entropy or basin-exit threshold.
- Treat missing evidence as falsification.
- Treat total contradiction as a no-threat assessment.
- Treat normalized width as universally decreasing under evidence accumulation.
- Assume compatibility grades from different channels are empirically commensurate merely because each lies in [0,1].
- Require preparation, execution, or realized harmful effects for prospective threat recognition.
- Modify E1's accepted scientific interpretation or the dissertation's definition of the threat event.
- Build a dashboard or refactor the existing research application.

E2 must remain focused on mathematical correctness and computational reproducibility.

## 11. Completion criteria

Consider the assignment complete only when:

- The verified E1 implementation remains reproducible.
- E2.1–E2.4 are implemented and executed.
- The numerical and logical fixtures have been independently checked.
- All acceptance tests have been run and failures explained.
- The raw consistency ledger and normalized reporting are demonstrably correct.
- Scientific limitations are documented.
- A complete reproducibility package has been produced.

Do not claim completion for tests that were not run or code that was only generated.

Finish with a concise research handoff that distinguishes:

**Verified mathematical findings; implementation findings; unresolved scientific assumptions; and recommended next actions before E3.**