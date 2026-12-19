# Implement Experiment E3 — Evidence Provenance, Dependency-Aware Inference, and Historical Replay

## Research context

I am developing Journal Paper #1 for my PhD dissertation on TEAG-based hybrid orbital and socio-technical Space Domain Awareness for prospective deliberate co-orbital rendezvous and proximity operations (RPO) threat assessment.

Experiments E1 and E2 have been implemented and computationally verified using synthetic reference models.

Your assignment is to **integrate, implement, execute, independently verify, and document Experiment E3**, consisting of:

- E3.1 — Evidence Identity and Source-Lineage Representation
- E3.2 — Source Dependencies, Corroboration, and Their Effects on TEAG Inference
- E3.3 — Evidence Revision, Withdrawal, and Historical Replay

The central scientific claim being tested is:

**Correct mathematical contraction does not necessarily imply scientifically justified contraction.**

E3 evaluates whether source identity, provenance, inference authorization, and analytical versioning correctly determine which evidential restrictions may enter the verified TEAG inference engine.

This is a controlled mathematical and provenance-verification experiment, not an empirical demonstration of autonomous intelligence analysis.

## 1. Authoritative sources

Read and follow these sources before implementation:

1. `Methodology_Specification_Working_Draft_2026-11-15.pdf`, especially:
   - Chapter 3.2: Source collection, availability, and evidence snapshots
   - Chapter 3.3: Atomic Evidence Records and Provenance
   - Chapter 5.6: Joint Evidence Provenance and Dependency Representation
   - Chapter 5.7: Joint Constraints, Consistency, and Unresolved Alternatives
   - Sections 6.2–6.4: Evidence compatibility, authorization, contraction, and joint fusion
   - Section 6.9: Sequential Inference, Temporal Revision, and Computational Methods
   - Section 6.10: Inference Interfaces and Validation Requirements
   - Chapter 9: Experimental Evaluation and Reproducibility
2. `E2_TEAG_Verified_Reproducibility_Bundle (1).zip`, which contains the verified E1 and E2 implementations.
3. `COE362_PossibilityTheory (1).pdf`, as a supporting source for canonical minimum contraction, possibilistic inference, and conflict handling.
4. `Tiffany_Guidance_Nov5.pdf`, for broader research objectives if needed.

The Methodology Specification is authoritative for definitions, terminology, and scientific interpretation.

The accepted E3.1–E3.3 designs below define the experiments to implement.

If an expected numerical value conflicts with the mathematical definitions or an existing verified implementation, independently derive the correct result and report the discrepancy. Do not silently modify the scientific design or hardcode the expected result.

## 2. Integration requirements

The E2 v1.0.1 reproducibility bundle contains:

- `experiments/e1/` — verified joint IOC hypothesis and pathway-compatibility model
- `experiments/e2/` — verified TEAG contraction, event evaluation, Choquet, surprisal, and conflict handling
- Independent mathematical and reporting verifiers
- Reproducibility scripts and integrity manifests

Inspect the package and reproduce its relevant verification results before implementing E3.

The previously reported baseline was:

- E1: 352 passing tests
- E2: 416 passing tests
- Independent export verification passed

Treat these as baseline claims to verify in the supplied package, not as substitutes for running tests.

Create:

`experiments/e3/`

Keep E1 and E2 intact. Reuse their reference implementations through stable interfaces.

Do not build a separate IOC threat engine, rewrite the TEAG mathematics, modify the research dashboard, or introduce operational integrations.

The E2 v1.0.1 package includes corrections to its reporting verifier and extreme-subnormal scaling safeguard. Preserve these corrections and their verification coverage.

If the live Replit research repository is available, inspect it before deciding how to integrate E3. If it is unavailable, work from the supplied reproducibility bundle. Report precisely what was or was not integrated remotely.

## 3. Fixed reference assessment

Use the same 32-state domain:

`h = (O_A, O_B, C_A, C_B, I)`

with each variable Boolean.

Preserve the E1 reference mechanism:

- Mechanism: contact-based interference
- Specified adverse effect: deliberate degradation of target attitude-pointing performance through mechanical contact
- Pathway A: direct body-interface contact
- Pathway B: appendage capture/manipulation
- Fixed actor, spacecraft, target, attribution assumptions, and assessment horizon
- Compatible Pathway A and B witness conditions under the E1 K1 fixture

The reference prospective threat event is:

`T = I AND ((O_A AND C_A) OR (O_B AND C_B))`

This Boolean expression is valid for the stipulated compatible-pathway fixture. The underlying witness-based definition remains authoritative.

Use the E2 reference convention for synthetic positive compatibility kernels:

- Matching configurations: 1
- Nonmatching configurations: `q = 0.2`

Keep hard constraints distinct from graded compatibility kernels.

All such values are synthetic mathematical fixtures. No real observational channel is being calibrated.

For historical-cutoff experiments, keep the assessment event and its absolute temporal scope fixed when comparing evidence snapshots. Do not inadvertently change the prospective threat horizon merely because the information cutoff advances.

## 4. E3.1 — Evidence Identity and Source-Lineage Representation

### 4.1 Scientific objective

Verify that the methodology represents the distinction among source records, underlying observations, derived analytical products, scoped propositions, qualified inferences, and authorized compatibility constraints.

Implement the atomic evidence representation established in Chapter 3.3:

`e_k = (id_k, d_k, r_k, t_event, t_available, mu_k, y_k, ell_k, b_k, P_k, A_k)`

Preserve the established meanings:

- `id_k`: atomic evidence identifier
- `d_k`: source or document reference
- `r_k`: underlying observation/reporting root
- `t_event`: event time or interval
- `t_available`: information availability under the declared access conditions
- `mu_k`: evidence modality and measurement level
- `y_k`: preserved observation or assertion
- `ell_k`: transformation and interpretation lineage
- `b_k`: evidence-codebook categories
- `P_k`: candidate scoped propositions
- `A_k`: assumptions, limitations, and alternative explanations

Retain publication, acquisition, retrieval, and processing times where relevant through linked source-manifest or provenance records.

The representation may use typed Python objects, records, and graph structures. No database is required.

### 4.2 Versioned provenance graph

Implement a typed, directed, versioned provenance graph consistent with:

`G_prov(B,v) = (V,E)`

Represent, as applicable:

- Original sources and source versions
- Observation and reporting roots
- Atomic evidence records
- Derived physical or contextual products
- Transformation activities
- Analytical model identities and versions
- Inference rules
- Scoped IOC propositions
- Authorized and withheld constraints
- Assessment outputs

Use typed relationships for derivation, source dependence, attribution, transformation, and hypothesis targeting.

Preserve the distinction between a reporting root and a document identifier.

For every constraint `c`, support:

- `Anc(c)`: all relevant upstream provenance objects
- `Roots(c)`: upstream observation/reporting roots
- `Desc(u)`: downstream objects affected by a changed upstream object `u`

Within a fixed analytical version, the dependency structure must support acyclic derivation and deterministic downstream traversal.

Record shared analytical models and assumptions even when two constraints have distinct observation roots.

Disjoint root sets must not automatically be interpreted as proof of statistical or epistemic independence.

### 4.3 Constraint qualification

Every proposed constraint must identify:

- Target IOC proposition or joint relation
- Assessment frame and temporal scope
- Underlying evidence roots
- Derivation path
- Inference-rule identity and version
- Relevant modeling assumptions
- Calibration and scientific authorization status
- Whether logical restriction, graded numerical contraction, or qualitative interpretation is permitted

Distinguish proposed, authorized, withheld, superseded, and revoked constraints.

Only constraints authorized for the applicable inference operation may enter the numerical TEAG calculation.

For these controlled synthetic scenarios, authorization decisions are stipulated in the fixture manifest. Do not invent an autonomous evidence-quality classifier or assert empirical validation of the authorization rules.

### 4.4 E3.1 reference fixtures

Implement:

| ID | Fixture | Required behavior |
|---|---|---|
| P1 | Same atomic evidence record submitted repeatedly | Retain one evidentiary act and duplicate-ingestion records |
| P2 | Three publications repeat one underlying operator announcement | Three source records, shared reporting root |
| P3 | One document contains two distinct original observations | Preserve separate atomic observations and their respective origins |
| P4 | One maneuver observation supports justified Opportunity and limited Capability propositions | Preserve both inference routes and one shared observational root |
| P5 | Multiple physical findings share one orbital state solution | Preserve common analytical dependency |
| P6 | Two reports have unresolved source relationship | Record unresolved dependence rather than assuming independence |

Add an assertion-semantics check:

An authenticated operator statement declaring a cooperative objective is not automatically evidence that the declared objective is complete, truthful, or exclusive of every harmful purpose.

The assertion and the underlying-world proposition must remain distinct.

### E3.1 acceptance

Verify:

- Correct source and root identity
- Deterministic graph construction
- Correct ancestor, root, and descendant queries
- Complete source-to-constraint lineage
- Correct typed dependency relationships
- Multiple observations per document
- Multiple documents per reporting root
- Legitimate multiple inference routes from one observation
- Preservation of unresolved dependencies
- Explicit constraint authorization
- Version-specific graph reproducibility

These tests establish structural provenance correctness, not source truth.

## 5. E3.2 — Dependency-Aware TEAG Inference

### 5.1 Scientific objective

Determine how correct and incorrect source qualification affect TEAG results.

Use the existing E2 contraction and event-evaluation engine.

For the active authorized constraint set:

`r(h) = min(pi_0(h), min_c kappa_c(h))`

Do not change minimum contraction or introduce a source-count multiplier.

The new scientific requirement concerns which constraints are eligible for inclusion in this expression.

Implement D1–D7 and the additional joint-constraint fixture D8.

### D1 — Exact duplicate

One observation favors `O_A=1` with disagreement grade 0.2.

Submit the same atomic evidence object multiple times.

Expected:

- One underlying evidentiary act
- One accepted constraint
- No additional raw contraction after the first ingestion
- No repeated information-bearing update for the duplicated object
- Duplicate attempts retained in the audit

### D2 — Repeated reporting

Three documents repeat the same source assertion.

Expected:

- Distinct document records
- Common reporting root
- No artificial increase in independent corroboration
- No additional numerical contraction when the same authorized constraint is merely reproduced
- Any genuinely new observations contained in those publications remain separately representable

### D3 — Independent observations with identical kernels

Construct two independently generated synthetic observations that favor the same proposition and produce identical compatibility kernels.

Expected:

- Two distinct observational roots
- Documented separation of the evidentiary acts
- Same final raw field as a single application of the identical kernel
- No fabricated numerical strengthening from source count

Do not discard the second observation merely because its kernel is identical.

Distinguish its provenance significance from its lack of additional raw contraction. Any per-observation information diagnostic must follow the established E2 convention rather than being automatically interpreted as cumulative threat knowledge.

### D4 — Legitimate shared-source inference

A qualified maneuver observation supports two different scientifically authorized routes:

1. Opportunity-related physical reconstruction.
2. Limited demonstrated-maneuvering Capability.

Both routes share the observation root but have distinct inference rules and target propositions.

Expected:

- Both legitimate constraints may be retained
- Shared provenance remains visible
- No claim of two independent observations
- No rule limiting the system to one constraint per root

Demonstrated maneuvering Capability must not automatically be treated as the complete contact-effect Capability represented by `C_A`.

### D5 — Unsupported Capability inference

This is a central numerical test.

Start with the stipulated synthetic hard restrictions:

`I=1, O_B=0, C_B=0`

The resulting threat event reduces to:

`T = O_A AND C_A`

Initially, `O_A` and `C_A` remain unresolved.

Expected initial:

`(Pi,N,W) = (1,0,1)`

Introduce one authorized observation favoring `O_A=1` with `q=0.2`.

Expected:

`(Pi,N,W) = (1,0,1)`

Now construct an intentionally invalid inference that takes the same physical-access observation and unjustifiably asserts `C_A=1`.

If accepted numerically, this yields:

`(Pi,N,W) = (1,0.8,0.2)`

Compare:

| Treatment | Expected result |
|---|---|
| Authorized Opportunity evidence only | (1,0,1) |
| Opportunity plus unsupported Capability inference | (1,0.8,0.2) |

The provenance-aware evaluator must withhold the unsupported Capability constraint.

The second treatment is a deliberately defective negative control, not a legitimate scientific alternative.

The experiment must demonstrate that an incorrect inference rule can produce unjustified necessity even when the TEAG arithmetic is correct.

### D6 — Conflicting distinct observations

Two separate observations favor:

`O_A=1` and `O_A=0`

with `q=0.2`.

Expected:

- Distinct observational roots
- Raw peak `K=0.2`
- With no other constraints, normalized threat bounds `(1,0,1)`
- Both source histories retained
- Conflict explanation preserved
- No automatic source deletion or winner selection

The raw peak does not identify which observation is incorrect.

### D7 — Unresolved dependency

Construct two reports with ambiguous shared origins.

Implement alternative admissible dependency interpretations or explicit numerical withholding, depending on whether a unique authorized joint compatibility representation exists.

Expected:

- No fabricated independence
- No arbitrary source-confidence multiplier
- No silent combination of incompatible model alternatives
- Explicit explanation of the unresolved dependency and its inferential consequences

### D8 — Genuinely joint Opportunity–Capability constraint

Construct a synthetic authorized joint kernel:

`kappa_OC(h) = 0.2 if O_A=1 and C_A=0; otherwise 1`

Expected:

- The joint field retains its restriction on the combination `(O_A=1,C_A=0)`.
- Marginal possibility fields for `O_A` and `C_A` remain individually vacuous.
- Reconstructing the joint field using only the minimum of those marginals loses the relation.
- The original constraint preserves its provenance and authorization.

This tests the scientific and numerical importance of preserving a genuinely cross-dimensional proposition.

Do not replace the joint factor automatically with independently favorable Opportunity and Capability scores.

### E3.2 verification

Compare the complete raw fields and event outputs for authorized and intentionally invalid evidence treatments.

Retain:

- Accepted and rejected constraints
- Their source roots
- Their scientific authorization reasons
- Raw consistency peak
- Normalized possibility field
- Threat and complement extrema
- `(Pi,N,W)`
- Binding constraints
- Withholding reasons
- Source-to-result explanations

Use independent exhaustive calculations for every specified numerical fixture.

## 6. E3.3 — Revision, Withdrawal, and Historical Replay

### 6.1 Scientific objective

Verify that source, observation, attribution, and inference-rule revisions reconstruct the applicable assessment without rewriting prior history.

The method must distinguish:

1. New evidence becoming available.
2. Withdrawal or correction of an existing evidentiary object.
3. Revision of an inference rule or analytical model.
4. Retrospective application of a new model to a historical evidence snapshot.

These operations have different scientific meanings.

### Core replay requirement

For an active evidence set `E`, withdrawal of observation `e` requires recomputing:

`r_(E without e)(h) = min(pi_0(h), all remaining authorized kernels)`

Minimum contraction is not invertible.

Do not divide by the withdrawn kernel, subtract accumulated surprisal, or try to reverse the previous minimum.

A revised assessment may restore configurations previously restricted or excluded.

The original result must remain recoverable as a historical artifact.

### R1 — Single observation withdrawal

Begin with the complete E2 Sequence A:

`O_A=1, C_A=1, I=1`

with `q=0.2`.

Original:

`(Pi,N,W) = (1,0.8,0.2)`

Withdraw the `C_A=1` observation.

Revised:

`(Pi,N,W) = (1,0,1)`

Expected:

- The revised field equals independent fresh recomputation.
- The original assessment remains preserved.
- The withdrawn constraint and its downstream effects are identified.
- Configurations whose raw admissibility increases are identified.

### R2 — Shared-root withdrawal

One synthetic observation root supports two separately authorized constraints:

`O_A=1` and `C_A=1`

An independent source supports `I=1`.

Original:

`(Pi,N,W) = (1,0.8,0.2)`

Withdraw the shared observational root and its dependent constraints.

Revised:

`(Pi,N,W) = (1,0,1)`

Verify that both affected IOC branches are reconsidered.

The independent Intent source must remain active.

If an affected derived object also has a separate valid derivation, the remaining support must be reevaluated rather than blindly discarded.

### R3 — Corrected source assertion

Original evidence favors:

`O_A=1, C_A=1, I=1`

Original result:

`(1,0.8,0.2)`

An explicit correction supersedes the original Intent assertion with an assertion favoring `I=0`.

Correct revised result:

`(0.2,0,0.2)`

Incorrectly treating both source versions as concurrently active produces:

`K=0.2` and `(Pi,N,W)=(1,0,1)`.

The experiment must distinguish correction/supersession from a genuinely new contradictory observation.

Never assume that the newest report automatically supersedes earlier evidence without an explicit revision relationship.

### R4 — Withdrawal of a hard restriction

Apply a stipulated synthetic hard restriction:

`I=0`

With no other constraints:

`(Pi,N,W) = (0,0,0)`

Withdraw that restriction.

Expected:

`(Pi,N,W) = (1,0,1)`

All previously excluded configurations not excluded by other active constraints must regain admissibility.

Retain original exclusion reasons and the reasons for their withdrawal.

### R5 — Inference-rule correction

Reuse D5's defective rule interpreting a physical observation as proof of contact-effect Capability.

Before correction, the intentionally invalid treatment yields:

`(Pi,N,W) = (1,0.8,0.2)`

After revoking the unsupported Capability inference while preserving justified Opportunity evidence:

`(Pi,N,W) = (1,0,1)`

The original source remains unchanged.

The analytical rule and its resulting active constraint change.

Preserve this difference in the revision history.

### R6 — Historical information cutoffs

Implement a synthetic timeline:

- Hour 8: Underlying event occurs
- Hour 12: First assessment cutoff
- Hour 14: Intent-related report becomes publicly available
- Hour 16: The specified analyst acquires the report
- Hour 17: Later assessment cutoff

Opportunity and Capability evidence favoring `O_A=1` and `C_A=1` is eligible before hour 12.

The later report favors `I=1`.

Use `q=0.2` for synthetic compatibility grades.

Keep the reference threat event and absolute assessment horizon fixed across these comparisons. Only evidence eligibility changes.

Expected:

| Cutoff | Public-information reconstruction | Actual-acquisition reconstruction |
|---|---|---|
| Hour 12 | (1,0,1) | (1,0,1) |
| Hour 15 | (1,0.8,0.2) | (1,0,1) |
| Hour 17 | (1,0.8,0.2) | (1,0.8,0.2) |

The event's occurrence at hour 8 does not make its later report eligible at hour 12.

Also test retrospective discovery of information demonstrably published before a historical cutoff but acquired by the researcher afterward.

Distinguish what was publicly knowable from what an actual historical analyst acquired or processed.

Do not use later source material to create an earlier warning claim.

### R7 — Revised analytical model on an unchanged historical snapshot

Hold the eligible source snapshot fixed.

Run the original analytical version `v1`.

Then run a revised analytical version `v2`, changing a specified inference rule or model.

Preserve:

- The original historical `v1` assessment
- The retrospective `v2` reanalysis
- The unchanged evidence snapshot
- The model-version difference
- The reason for the resulting assessment change

A result produced by `v2` must not be presented as one actually generated by the historical `v1` system.

If the event definition, hypothesis frame, or pathway catalog changes, label the comparison as a changed-model or changed-question comparison rather than ordinary fixed-event evidence accumulation.

### R8 — Conflict-resolution replay

Begin with two synthetic observations favoring contradictory `O_A` assignments with `q=0.2`.

Original:

`K=0.2`, `(Pi,N,W)=(1,0,1)`

Withdraw the observation favoring `O_A=0`.

Revised:

`K=1`, `(Pi,N,W)=(1,0,1)`

This demonstrates that a scientifically meaningful revision can change raw consistency without changing the normalized event pair.

The verifier must compare complete fields and diagnostic ledgers, not just `(Pi,N,W)`.

## 7. Revision and dependency requirements

Implement immutable versioned assessment records.

For each assessment, preserve:

- Assessment frame and event predicate
- Information cutoff
- Evidence-access policy
- Eligible evidence snapshot
- Source and observation versions
- Active and inactive constraints
- Inference-rule and analytical-model versions
- Provenance graph identity
- Raw and normalized fields
- Threat and non-threat extrema
- Exclusion and conflict ledgers
- Withholding reasons
- Revision relationships
- Reproducibility identifiers

Support changed-source, changed-model, and changed-rule dependency traversal.

A changed upstream object must identify all potentially affected descendants.

Do not assume that every descendant must be deleted: some may retain a valid alternative derivation.

Implement full replay as the reference behavior.

Incremental caching or partial recomputation is optional and permissible only when its results are checked against complete replay.

Do not overwrite old results to make revisions appear historically available.

## 8. Independent verification

E3 must have an independent verifier separate from the production provenance and inference implementation.

For the controlled fixtures, the oracle must independently establish:

- Expected source/root identities
- Expected dependency and derivation edges
- Expected authorized/withheld constraints
- Expected active source versions
- Expected historical evidence eligibility
- Expected graph descendants
- Expected revision impact
- Expected raw fields and threat bounds

For mathematical outputs, use exact rational arithmetic where applicable.

Use the E1/E2 verified numerical definitions without using their primary evaluator as the oracle for E3's expected results.

The primary implementation may reuse E1/E2. The independent E3 acceptance oracle should calculate its own reference outcomes.

Use an appropriate numerical tolerance, nominally `1e-12` for simple finite calculations.

### Negative controls

Include intentionally defective implementations or corrupted outputs for:

- Duplicating one evidentiary act as multiple independent confirmations
- Treating an unsupported Opportunity-to-Capability inference as authorized
- Dropping a shared dependency edge
- Retaining a withdrawn constraint after source-root withdrawal
- Combining superseded and current source versions as independent observations
- Admitting a report before its eligible information cutoff
- Rewriting a historical analytical version with later conclusions
- Failing to propagate a revision through an affected IOC branch

The verifier must detect these failures.

Test the reporting verifier itself against corrupted output files.

A passing test suite is not sufficient if the exported source-lineage, exclusion, withholding, or revision reports are incorrect.

## 9. Required outputs

### A. Executable E3 package

Create:

`experiments/e3/`

Use Python and the existing E1/E2 reference implementations.

Organize modules by scientific responsibility: evidence objects, provenance graph, constraint authorization, dependency-aware fusion, versioned replay, fixtures, and reporting.

Do not overengineer a production data platform.

### B. Complete controlled scenario suite

Implement and execute:

- E3.1: P1–P6 and assertion-semantics test
- E3.2: D1–D8
- E3.3: R1–R8

Preserve a manifest identifying every stipulated assumption and expected reference result.

### C. Independent test suite

Provide pytest tests and independent semantic/numerical reference checks.

Verify all E1/E2 regression tests still pass.

### D. Machine-readable results

Export:

- Source and atomic evidence manifests
- Observation/reporting-root relationships
- Versioned provenance graph
- Constraint authorization decisions
- Cross-dimensional routing records
- Dependency assessments
- Numerical contraction comparisons
- Threat possibility–necessity–width outputs
- Binding constraint and witness certificates
- Revision and withdrawal histories
- Historical cutoff eligibility tables
- Full replay comparisons
- Unresolved and withheld-result records
- Test and verifier results

Preserve stable identifiers across JSON/CSV exports.

Empty or withheld values must not be silently converted to zero.

### E. Scientific verification report

Include:

1. E3's scientific objectives and hypotheses.
2. Relationship to the E1 and E2 results.
3. Evidence and provenance representation.
4. Controlled fixture definitions.
5. Results from all E3.1–E3.3 scenarios.
6. Independent verification outcomes.
7. Evidence-qualification and dependency findings.
8. Numerical consequences of intentionally invalid inference.
9. Revision and historical-replay findings.
10. Limitations and remaining scientific assumptions.
11. Results suitable for later journal-manuscript tables.
12. Specific recommendations for E4, without implementing E4.

Explain which findings concern provenance-graph correctness, numerical inference correctness, and scientific evidence interpretation.

These are separate validation levels.

### F. Reproducibility bundle

Deliver a complete E1+E2+E3 research package including:

- README
- Dependencies
- Exact execution commands
- Inputs and versioned manifests
- Source-code versions
- Independent verification scripts
- Tests and executed logs
- Result exports
- Scientific verification report
- File integrity hashes

Keep original E1/E2 result files unchanged.

A clean reproduction should write new outputs to a separate destination.

## 10. Scientific boundaries

Do not:

- Implement E4 or E5.
- Add real historical RPO evidence.
- Introduce autonomous source-truth classifiers.
- Assume different documents are independent observations.
- Assume distinct observation roots prove statistical independence.
- Limit a source to one IOC inference when multiple routes are justified.
- Treat a reported objective as verified actual Intent.
- Infer harmful Intent from physical proximity or maneuvering alone.
- Interpret demonstrated maneuvering functionality as complete contact-effect Capability without a justified rule.
- Invent numerical evidence credibility or independence weights.
- Multiply compatibility grades to reward corroboration.
- Modify canonical TEAG minimum contraction.
- Treat revised evidence as ordinary cumulative evidence.
- Preserve unsupported hard exclusions following withdrawal.
- Use post-cutoff information in historical prospective assessments.
- Claim later reanalysis was an assessment actually produced at the earlier date.
- Treat smaller epistemic width as inherently better scientific performance.
- Claim synthetic verification establishes empirical calibration or operational validity.
- Add a dashboard, API, or unrelated repository refactor.

All numerical results remain conditional on the stipulated synthetic evidence and authorization models.

## 11. Completion and research handoff

Consider E3 complete only when:

1. Every E3.1–E3.3 fixture has been executed.
2. All required provenance and authorization behaviors have passed their tests.
3. Every specified analytical numerical result has been independently reproduced.
4. Revisions and withdrawals correctly reconstruct active assessments.
5. Historical information cutoffs are enforced.
6. Negative controls are detected.
7. Reporting exports pass independent semantic verification.
8. E1 and E2 regression tests remain passing.
9. Reproducibility artifacts are complete.
10. Scientific limitations are explicit.

Do not claim completion for tests that were not run.

End with a research handoff organized around four questions:

**What provenance and revision properties were verified?**

**What numerical consequences of incorrect evidence handling were demonstrated?**

**What evidence-authorization and calibration assumptions remain scientifically unvalidated?**

**What should be carried into E4's comparative and ablation experiments?**