# E2 scientific verification report

Experiment E2-1.0.1 (implementation correction; unchanged scientific protocol). Executed 16 November 2026 (America/Denver).

## Correction to the original verification claim

An external checker identified two genuine validation gaps in v1.0.0: the independent verifier could pass corrupted reporting metadata/summary CSVs, and a support-only scaling safeguard missed severe subnormal shape distortion. Both were reproduced and corrected without changing E2's scientific definitions. The original pass established less than a complete reporting audit, and describing the package without that qualification was too broad. The six primary mathematical/reporting result files remain byte-identical; the repairs strengthen certification and an out-of-sweep numerical safeguard. See `PATCH_VALIDATION_REPORT.md` for the executed adversarial evidence.

The current semantic audit covers every field in three primary JSON result files and every row/column in three primary CSV result files. It is not a claim that plot pixels, prose, logs, environment metadata, source integrity, or empirical input validity have all received independent semantic verification. Archive hashes serve a different purpose.

## Objectives and claim boundaries

E2 verifies canonical evidence contraction and uncertainty evaluation for the fixed prospective co-orbital RPO assessment inherited from E1. Its hypotheses are that raw minimum correctly accumulates fixed compatibility caps; joint event bounds and paired Choquet evaluation remain consistent; incoming aggregate information is distinct from both additional contraction and event-specific resolution; and explicit raw normalization and conflict ledgers prevent misleading conclusions.

The common event is evaluated through E1's K1 witness fixture. Its Boolean shortcut is `I AND ((O_A AND C_A) OR (O_B AND C_B))`, but its semantics retain one common physical–functional interaction witness. The assessed mechanism remains contact-based interference, and the adverse effect remains deliberate degradation of target attitude-pointing performance through mechanical contact. There is no state propagation or change in the 24-hour horizon during a sequence.

This experiment verifies mathematical and computational behavior under synthetic premises. It does not establish evidence-channel calibration, empirical threat recognition, actor Intent truth, probability of future harmful action, or operational usefulness.

## E1 reproduction and implementation design

The supplied `E1_Joint_Pathway_Compatibility(1).zip` was retrieved and compared with the previously delivered verified archive. Both have SHA-256 `1265e853e60bebbaa0420b606ea0a7898141a7455194f50379e1ae2def99bc86`. E1 was extracted into a fresh integration tree. Its 352 tests passed before E2 implementation, and its separate rational-arithmetic verifier reproduced the original 416 field rows and 36 model comparisons.

E2 is isolated in `experiments/e2/`, beside the unchanged `experiments/e1/`. It reuses E1's hypothesis enumeration, event predicates, witness evaluator, raw contraction, normalization, dual event bounds and finite Choquet sums. New code supplies generic finite kernels, separate hard masks, a sequential ledger, prior-capacity information calculations, status gates, exports and the independent oracle. No shared utility correction was necessary. A final E1 regression rerun also passed all 352 tests; original E1 source and verification outputs remain byte-for-byte unchanged.

Only local integration against the supplied archive was performed. The live Replit repository was not accessed or modified, and nothing was deployed. The dashboard, production API, database and historical case data were outside the work.

## Executed tests and independent verification

The revised E2 acceptance suite passed 416 tests, including adversarial reporting mutations and subnormal shape-preservation regressions. Together with the final E1 regression suite, 768 tests passed. These counts describe the executed parametrized tests, not 768 independent scientific findings. Logs and JUnit records are included.

E2's cases exercise every exported stage against an independent rational oracle, all approved sequences and boundary values, nonbinary Choquet counts, analytical information identities, the prior-capacity rule, raw log/max deformation, all permutations of the five-kernel mismatch terminal field, alpha-cut intersection, idempotence, batch/incremental equivalence, hard-mask support preservation, near-zero values, deterministic ties and outputs, normalization negative controls, and separately reported withholding conditions.

A separate Python process audited 187 stage records across 44 cases. The v1.0.1 audit independently reconstructs semantic reporting and all three primary summary CSVs, in addition to the numerical calculations. It checked raw/normalized fields, event/complement extrema and tied witnesses, both event models, threshold sets, indicator and pathway-count integrals, local logs and deformation, information quantities, signed width changes, raw scaling and the negative control. It imported no E1 or E2 primary modules. Rational arithmetic supplies fields and capacities; a sorted capacity-increment Choquet formulation supplies independent integrals, rather than calling the primary level-increment sum. Decimal logarithms and exponentials use 90-digit working precision.

The nominal absolute tolerance is 1e-12, with zero relative tolerance in pytest comparisons. Positive support is also checked explicitly, so tiny grades cannot pass merely because zero lies within an absolute tolerance. No discrepancy exceeded tolerance. The revised separate audit performed 34,181 numerical comparisons and 14,482 reporting checks, with maximum absolute numerical discrepancy 4.440892098500626e-16. Computationally independent implementations within this work session are not external replication by a separate investigator.

For extreme subnormal inputs, the manifest records the exact represented binary-rational grade as well as human-readable decimal text. This avoids confusing the displayed decimal `5e-324` with a different exact real number when checking its logarithm. For finite but very large surprisal, binary64 information content rounds to 1; an explicit rounding label and the still-positive complement `exp(-S)` preserve its finite-surprisal interpretation. No exact infinite-information claim follows from that rounded display. Diagnostic raw scaling is rejected if it loses positive support or changes any normalized coordinate by more than 1e-12. This is checked using exact rational ratios of the represented binary64 input and product values.

## Analytical expectations and observed results

All approved numerical expectations were reproduced. Values in the tables are rounded for reading; full calculations are exported.

| Final condition | Raw peak | (Possibility, necessity, width) | Indicator Choquet [lower, upper] | Pathway-count pair |
|---|---:|---|---|---|
| Ignorance | 1 | (1, 0, 1) | [0, 1] | [0, 2] |
| A: compatible IOC | 1 | (1, 0.8, 0.2) | [0.8, 1] | [0.8, 2] |
| B: complete mismatch | 1 | (0.2, 0, 0.2) | [0, 0.2] | [0, 0.4] |
| C: non-harmful Intent favored | 1 | (0.2, 0, 0.2) | [0, 0.2] | [0, 0.4] |
| D: opposing graded observations | 0.2 | (1, 0, 1) | [0, 1] | [0, 2] |

Sequence A remains (1,0,1) initially and after its first two observations; adding Intent gives (1,0.8,0.2). In Sequence B, after the initial three observations the flat event is already (1,0.8,0.2), while the joint event remains (1,0,1). Adding `C_A=0` alone leaves the joint event unresolved. Adding `O_B=0` gives (0.2,0,0.2). The flat result stays unchanged across these three checkpoints.

For q in {0,0.01,0.1,0.2,0.5,0.8,1}, compatible-Pathway-A completion gives `(1,1-q,q)` and complete mismatch gives `(q,0,q)`. q=0 is explicitly a stipulated hard-mask boundary. No empirical exclusion threshold is derived from it.

The pathway-count function is a verification-only cardinal count. Its level set at one is the full threat event, and its level set at two is the single configuration where all five coordinates are true. Its Choquet pair is the sum of capacities at these two thresholds. Its gap has units of modeled pathway count and can differ from dimensionless threat-event width. It is neither severity nor expected loss.

## Surprisal, information and resolution

For every observation in Sequence A, the prior-capacity upper aggregate surprisal is ln(5), approximately 1.609438 nats, and information content is 0.8. The corresponding signed width reductions are 0, 0 and 0.8. Hence identical incoming information does not imply identical resolution of the threat event.

Opposite final Intent observations produce (1,0.8,0.2) and (0.2,0,0.2), respectively. Both have the same aggregate surprisal, information content and width reduction. Neither information nor width alone identifies which side of the threat partition remains admissible.

The weaker Opportunity kernel introduced after Sequence A produces no additional raw deformation. Nevertheless its aggregate surprisal is `0.2*ln(2) = 0.1386294361` and information content is approximately 0.1294494367. Incoming surprisal can therefore be positive where a previous kernel already supplies the binding cap.

A uniform 0.2 cap after Sequence A reduces the raw peak from 1 to 0.2 and makes the normalized field vacuous. Event width increases from 0.2 to 1, giving signed width reduction -0.8, despite aggregate surprisal ln(5) and information content 0.8. Raw contraction does not imply universally decreasing normalized event width.

A separate order test uses distinct strong and weak Opportunity kernels. Reversing them preserves the terminal raw field but changes each incoming prior-capacity evaluation. No sum of per-step information contents is presented as a validated cumulative information quantity. Same-object reinsertion is rejected as a new information update; distinct objects with identical kernels remain separately recorded without implying scientific source independence.

## Conflict, normalization and reporting boundaries

| Fixture | Raw peak K | (Possibility, necessity, width) or status |
|---|---:|---|
| B0: vacuous | 1 | (1,0,1) |
| B1: uniform cap 0.2 | 0.2 | (1,0,1) |
| B2: opposing graded observations | 0.2 | (1,0,1) |
| B3: opposing hard restrictions | 0 | Normalized results withheld |
| B4: hard `I=0` | 1 | (0,0,0) |
| B5: hard compatible IOC | 1 | (1,1,0) |
| B6: A plus cap 0.5 | 0.5 | (1,0.6,0.4) |
| B7: A plus cap 0.2 | 0.2 | (1,0,1) |
| B8: unknown Intent and tied maxima | 1 | (1,0,1) |

The normalization regression kernels give raw threat grade 0.4 and complement grade 0.25 in either order, with K=0.4 and normalized result (1,0.375,0.625). The intentionally wrong algorithm conjoins new evidence with a reinflated normalized field. It produces the specified forward result (0.8,0,0.8) and reverse result (1,0.375,0.625). Tests assert that this negative control is wrong in forward order; they do not count its intended failure as a failed acceptance test. Production inference always retains raw state.

Uniform raw scaling and a uniform evidence cap are different operations. Valid uniform scaling preserves the normalized field; a cap changes relative grades when it binds only part of the existing field. Changing individual channel grades changes numerical widths and information measures, despite every channel using the same [0,1] range.

At K=0, ordinary normalized bounds and posterior Choquet evaluations are withheld as null, not replaced by no-threat zeros. Exact hard restrictions carry an exclusion ledger. Numerical calibration explicitly unavailable prevents numerical kernel evaluation. Incomplete pathway coverage retains only modeled-pathway results and withholds mechanism-wide exclusion. Inconclusive compatibility withholds event-dependent quantities while preserving an otherwise authorized field. These are distinct conditions rather than one conflict flag.

Hard masks are not evaluated with the positive-kernel information functional in this bounded implementation. Their local logarithms and raw impossibility can be extended infinite quantities, explicitly serialized; exact exclusions are assessed through their logical ledger. No arbitrary numerical zero or hard-exclusion rule is applied to real evidence.

## Figures for manuscript development

![Sequential event bounds](results/figures/fig01_sequential_event_bounds.png)

Figure 1. Sequential joint-event bounds for compatible IOC evidence and pathway mismatch. Coincident possibility and width curves in panel B reflect zero necessity. Stage labels denote evidence accumulation about one fixed assessment, not physical propagation.

![Information and event resolution](results/figures/fig02_information_and_resolution.png)

Figure 2. Incoming aggregate surprisal and the distinct dimensionless information and signed width-reduction quantities. The uniform-cap case is a controlled counterexample to universal normalized-width reduction.

![Synthetic compatibility sensitivity](results/figures/fig03_compatibility_sensitivity.png)

Figure 3. Sensitivity to the stipulated disagreement grade. In the mismatch panel, possibility and width coincide. Curves connect evaluated synthetic grades; they are not empirical calibration curves.

PDF and SVG versions, source plotting code and underlying CSV/JSON values accompany the PNGs. `MANUSCRIPT_TABLES.md` and `manuscript_tables.tex` provide editable table fragments rather than a drafted manuscript.

## Scientific limitations and next actions

The findings establish canonical finite algebra, event semantics, explicit conflict accounting, and reproducible computation. They do not calibrate heterogeneous channels, establish commensurability, validate real Capability or Intent claims, or provide an operational warning rule. No geometric entropy, basin-exit threshold, severity weight, or empirical concern function was introduced.

E1's coarse functional-Capability/control interpretation, finite integer-hour interaction convention, and limited pathway coverage remain unchanged. K1 is stipulated compatible; E2 does not validate continuous dynamics or target-contact mechanics. Unresolved compatibility is handled as a reporting gate rather than a new feasibility solver. The 32-state domain contains no dynamics, uncertainty about actor attribution, or real observation model.

Before E3, review the evidence-object identity and lineage contract, especially the distinction between a repeated object, distinct objects with identical kernels, and genuinely independent observations. Specify source-root relationships and the eligibility of derived constraints without treating numerical idempotence as evidence of scientific independence. Preserve E2's raw-state ledger, normalization qualifications and distinct reporting statuses. Use these verified fixtures as regression tests when provenance logic is added. E3 has not been implemented.

No change to the approved E2 mathematical expectations is required. The remaining issues concern scientific applicability and representation policy, including numerical calibration, the meaning of a hard exclusion, pathway coverage, and eventual higher-precision/log-domain representation beyond the explicitly tested finite range.

## Source register

The governing source is `Methodology_Specification_Working_Draft_2026-11-15.pdf`, Library ID `libfile_5c5b059a21748191a491c3e14354586f`, especially Chapter 5, Sections 6.3–6.10 and Chapter 9. Implemented conventions follow raw contraction (6.41), max-normalized reporting (6.50–6.53), event bounds (6.54–6.55), paired Choquet sums (6.57–6.59), and prior-capacity aggregate information/signed width reduction (6.61–6.62). These later sections are labeled working methodology in the source; passing E2 does not validate every theoretical extension described there.

The E1 source archive is `E1_Joint_Pathway_Compatibility(1).zip`, Library ID `libfile_3648c85952748191b4e47fc2be153a54`, with the SHA-256 recorded above. The approved E2 protocol is `Pasted text(3).txt`, Library ID `libfile_b05c11725028819194f2a860ca594bc9`. `COE362_PossibilityTheory (1).pdf`, Library ID `libfile_45c01d0c55d08191b0144f7516799a76`, supports the joint-field, conflict, capacity and TEAG-surprisal conventions, particularly slides 40–53, 66–71 and 101–108. `Tiffany_Guidance_Nov5.pdf`, Library ID `libfile_95014bf652b08191a4bedff487f9cea4`, supplies the overarching co-orbital IOC and paired-bound objectives. Its separate-IOC minimum shortcut remains subject to the higher-authority specification's separability gate; E2 uses the actual joint event.
