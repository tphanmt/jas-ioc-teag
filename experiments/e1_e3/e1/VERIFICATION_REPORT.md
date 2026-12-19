# E1 scientific verification report

Execution date: 15 November 2026 (America/Denver). Experiment version: E1-1.0.0.

## Implementation and executed verification

The E1 reference evaluator is implemented as an isolated Python package in `experiments/e1/` of the supplied Research-Dash repository. It executes the approved finite experiment without a user interface, real orbital evidence, or changes to unrelated repository code.

The final acceptance suite executed 352 tests, all passing. The suite checks every base truth-table assignment for five compatibility fixtures, every refined K5 assignment, exact configuration counts, approved numerical fixtures, the q sensitivity formulas, exhaustive witness status, unresolved alternatives, event inclusion and corresponding possibility/necessity ordering, normalized dual-bound validity, Choquet indicator recovery, contraction order/duplicate/replay properties, normalization/conflict boundaries, and deterministic output reproduction. Floating comparisons use absolute tolerance 1e-12 and zero relative tolerance. This tolerance is comfortably above elementary floating-point subtraction error and far below any distinction among the stipulated grades.

A separate Python process then checked all 416 exported field rows and all 36 model-comparison rows against integer truth tables and exact `fractions.Fraction` calculations. It imported no primary evaluator modules. Maximum absolute numerical discrepancy was 4e-17; no discrepancy exceeded tolerance. `results/independent_verification.json` records the result. This is computational verification using separately written logic in this work session, not external scientific replication or a review by another researcher.

Execution records, exact reference values, source hashes, raw fields and every tied event/complement maximizer are included. The repeated-run acceptance test compared output bytes across two fresh output directories. Environment information is recorded separately from the deterministic mathematical manifest.

## Repository inspection and reuse

The supplied repository is a React/TypeScript CSV dashboard with an Express API scaffold. `artifacts/sda-dashboard/src/lib/data.ts` loads precomputed fusion, IOC-coding, evidence and orbital-support CSVs. `types.ts` contains hypothesis identifiers, statements and provenance-note fields. The API route index registers a health-check route; it does not expose an inference engine.

Inspection found no implemented joint IOC configuration enumerator, evidence contraction engine, possibility/necessity evaluator, common interaction-witness solver, paired Choquet evaluator, or automated mathematical tests in the active source tree. The nested `attached_assets/amosCaSDA_1786624181325.zip` was also inspected and extracted for review: its Python files derive/plot longitude and plausibility figures; it supplies historical data, manuscript material and a decision log, not the requested E1 engine. Existing source-linked evidence conventions are potentially useful for later integration, but no historical grades or orbital data were imported into this synthetic experiment.

The appropriate reuse is the existing repository structure, with a new isolated experiment directory. No broad refactor was warranted. The delivered archive contains only that addition and its outputs; the existing dashboard and API were not modified. No remote Replit changes or deployment were performed.

## Verified findings

For compatible pathways, the independent truth tables give 9 flat threat configurations, 7 pathway-label configurations and 7 full joint configurations. With A incompatible and B compatible, the full joint event contains 4 configurations. The structural domain remains 32 throughout these cases. Base truth-table identifiers use `16*O_A + 8*O_B + 4*C_A + 2*C_B + I`; the explicit event sets are recorded in `tests/oracle.py`.

All displayed triples below are `(possibility, necessity, width)` at q=0.2.

| Evidence scenario | Flat IOC | Pathway-label IOC | Full joint IOC |
|---|---|---|---|
| S0: ignorance | (1, 0, 1) | (1, 0, 1) | (1, 0, 1) |
| S1: pathway mismatch | (1, 0.8, 0.2) | (0.2, 0, 0.2) | (0.2, 0, 0.2) |
| S2: compatible A | (1, 0.8, 0.2) | (1, 0.8, 0.2) | (1, 0.8, 0.2) |
| S3: unknown Intent | (1, 0, 1) | (1, 0, 1) | (1, 0, 1) |

For S1, q=0, 0.2, 0.5 and 1 reproduce flat possibility 1 and necessity 1-q, and full joint possibility q and necessity 0. The pathway-label model agrees with the full model when both pathways are compatible.

K1 has a satisfying witness. K2 has individually satisfiable physical and functional conditions but no common interaction hour. K3 fails interface matching. K4 fails the required control condition. For K2–K4 with S2 evidence, the full joint triple is (0.2, 0, 0.2), while the pathway-label triple remains (1, 0.8, 0.2). K6 has a witness through B; with B-favored evidence `(0,1,0,1,1)`, the full joint triple is (1, 0.8, 0.2).

K5 preserves both values of an unresolved target-interface characteristic. Refinement produces 64 structurally valid configurations, with 18 flat, 14 pathway-label and 11 full joint threat configurations. Both refinements of the S2-favored base state retain grade one; one satisfies the full event and one does not. The full joint triple is therefore (1, 0, 1). Treating the unknown interface as incompatible would incorrectly remove the fully admissible threat alternative.

Every primary experiment run has raw peak one. Extra acceptance cases exercise positive subnormal fields, raw-equivalent recursive updates, and total contradiction. At zero peak, normalized bounds are withheld. Indicator Choquet integrals recover necessity and possibility within the declared tolerance.

## Interpretation and mathematical discrepancies

There is no discrepancy from the approved E1 counts, reference triples, or sensitivity formulas. The results support E1's narrow scientific claim: on these controlled premises, aggregate IOC can combine different pathways, pathway labels alone can overlook a failed common physical–functional witness, and unknown compatibility can preserve substantial ignorance. This is a constructive demonstration of representational failure and its correction, not measured detection performance.

The older `Tiffany_Guidance_Nov5.pdf` presents minima of separate IOC bounds. The higher-authority Methodology Specification, Section 6.4.3, limits that identity to a Cartesian domain, a min-separable field, and a rectangular event. E1's pathway union and witness-conditioned event do not generally satisfy those premises. The implementation follows the joint event in Sections 5.4–5.5 and evaluates its complement directly. It does not silently substitute minimum-of-IOC scores or add a multicriteria capacity over IOC labels.

The q=0 sensitivity endpoint is a stipulated synthetic exact-exclusion boundary. Ordinary graded mappings in the methodology are strictly positive unless a separate justified support restriction is authorized. Here zeros encode constructed contradictory assignments, not an empirical evidence-to-exclusion rule. No numerical basin threshold or operational hard-exclusion policy is inferred from that test.

## Assumptions and limitations

All hypotheses share one synthetic actor, spacecraft, target, mechanism, effect and 24-hour horizon. Attribution, real dynamics, resource consumption, dwell time and unmodeled pathways are outside this finite reference. The two pathways are exhaustive only by experimental stipulation. No absence finding extends to every real implementation of contact-based interference.

Physical access and function availability are closed intervals on an explicitly declared integer-hour grid. Each candidate supplies a common time, pathway, interface and control mode; all physical, functional and coupling predicates must hold for that same candidate. There are 50 candidates per pathway and completion. Negative findings are exhaustive within that domain, with every candidate's checks exported. They prove neither continuous-time infeasibility nor spacecraft incapability. The chosen interval endpoints and symbolic interfaces are constructed fixture values, not operational thresholds.

Capability semantics require an explicit review before extension. In this bounded interpretation, `C_A`/`C_B` are coarse functional propositions; complete target/time/control applicability is evaluated by the witness model. Thus `C_A=1` does not alone guarantee all control requirements, and the K4 state is retained as structurally valid. If a later PCE interface defines `C_A` as already including every required control function under the same conditions, K4 must instead be represented using finer function/configuration variables or a mismatch between physical assumptions and supported control. The experiment does not resolve that future interface choice by redefining complete Capability silently.

K5 introduces a target-interface fact, not an arbitrary random compatibility flag. Both fact values remain fully admissible under the synthetic evidence. Unknown information is not treated as absence. The q grades are mathematical fixtures with no empirical calibration, and no probability of future harmful action or expected damage is reported. Threat recognition remains prospective; preparation, execution and realized harm are not required inputs.

## Decisions before E2

1. Confirm the coarse Capability versus control/coupling interpretation, especially K4, and the finer variables needed at the PCE interface.
2. Retain or revise the declared temporal convention and interaction-duration requirements when moving beyond the finite logical reference.
3. Confirm that K5's explicit interface-state refinement is the desired uncertainty representation for later experiments.
4. State pathway coverage and the residual-alternative policy before drawing mechanism-level exclusions in a richer model.
5. Keep evidence calibration and empirical validation as separate future work; E1 establishes neither.

## Authoritative source register

Sources were consulted in the prescribed order: the Methodology Specification working draft, the uploaded E1 work order, the possibility-theory teaching material, then the November 5 guidance. No web sources or new physical-performance claims were required.

- `Methodology_Specification_Working_Draft_2026-11-15.pdf`, Library ID `libfile_5c5b059a21748191a491c3e14354586f`: Sections 4.6, 5.2–5.5, 6.2–6.7, and Chapter 9. Principal implemented equations: (5.33)–(5.42), (6.41), (6.50)–(6.55), and (6.57)–(6.59). The source labels Sections 6.3 onward as working methodology drafts; this report does not relabel them as independently validated theory.
- `Pasted text(2).txt`, Library ID `libfile_072a972b97908191aa867c6c4d08b0db`: approved E1.1–E1.4 handoff and acceptance values.
- `COE362_PossibilityTheory (1).pdf`, Library ID `libfile_45c01d0c55d08191b0144f7516799a76`: joint possibility and non-interactivity, pp. 40–44; conjunctive minimum, raw consistency and conflict, pp. 49–53; paired integral material and worked checks.
- `Tiffany_Guidance_Nov5.pdf`, Library ID `libfile_95014bf652b08191a4bedff487f9cea4`: paired possibility/necessity, co-orbital scope, capability requirements and open-world treatment. The separable IOC formula is qualified as described above.
