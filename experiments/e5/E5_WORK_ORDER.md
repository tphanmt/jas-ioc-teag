# Implement Experiment E5 — Historical RPO Evidence, Prospective IOC–TEAG Assessment, and Scientific Validation

## Research context and objective

I am developing Journal Paper #1 for my PhD dissertation on a TEAG-based hybrid orbital and socio-technical methodology for prospective, deliberate co-orbital rendezvous and proximity operations (RPO) threat assessment.

Experiments E1–E4 have established and evaluated the synthetic methodological foundation:

- E1 — Joint IOC hypothesis representation and physical–functional pathway compatibility.
- E2 — TEAG contraction, normalized possibility and necessity, paired Choquet evaluation, conflict handling, and numerical verification.
- E3 — Evidence provenance, source dependencies, qualification, authorization, and revision/replay.
- E4 — Comparative baselines, ablations, robustness, sensitivity, and claim-specific scientific reporting.

E5 is the historical application and validation experiment.

Your assignment is to **research, implement, execute, independently audit, and document E5.1–E5.4**, using authentic historical evidence wherever obtainable and preserving the scientific limits of that evidence.

The principal scientific question is:

**Can the integrated IOC–TEAG methodology produce reproducible, scientifically defensible prospective assessments of historical co-orbital RPO episodes using only evidence eligible at declared historical information cutoffs?**

This is not a request to demonstrate that particular spacecraft were hostile, to generate numerical threat scores regardless of evidential support, or to construct a binary hostile-versus-benign dataset.

The experiment must distinguish methodological correctness, evidence validity, empirical corroboration, and unresolved scientific questions.

## 1. Authoritative materials and existing implementation

Read the supplied sources before implementation.

### Primary methodology

`Methodology_Specification_Working_Draft_2026-11-15.pdf`

Relevant sections include:

- Chapter 3.2 — Source collection, evidence availability, and historical snapshots
- Chapter 3.3 — Atomic evidence records and provenance
- Chapter 3.4 — Multilingual processing and semantic extraction
- Chapter 3.5 — Typed propositions and Master Evidence Codebook
- Chapter 3.6 — Evidence qualification and inferential admissibility
- Chapter 3.7 — Mechanism-specific Capability and Intent constraints
- Chapters 4–5 — Physical Opportunity, joint IOC hypotheses, and interaction witnesses
- Chapter 5.5 — Prospective mechanism-specific threat events
- Chapter 5.6 — Cross-dimensional provenance and evidence dependencies
- Chapter 6 — TEAG inference, normalization, uncertainty, and scientific authorization
- Chapter 7 — Mechanism-specific threat assessment and interpretation
- Chapter 8 — Explanation fidelity and traceability
- Chapter 9 — Experimental design, validation, metrics, and reproducibility

Preserve the established definitions and terminology.

Do not replace the dissertation methodology with a generic Bayesian risk model, anomaly classifier, or spacecraft threat-scoring framework.

### Verified research foundation

Primary implementation bundle:

`E4_Comparative_Verified_Reproducibility_Bundle_Revised(1).zip`

Supporting reference bundle:

`E3_Provenance_Verified_Reproducibility_Bundle(1).zip`

Use the accepted E4 package as the starting implementation. It contains the earlier experimental structure.

Before extending it:

1. Inspect the actual archive contents and experiment manifests.
2. Verify archive integrity and existing hash manifests.
3. Execute the established test and verification commands.
4. Confirm the available E1–E4 functionality and interfaces.
5. Record the actual verification outcomes.
6. Preserve the accepted experimental artifacts unchanged.

Do not assume that successful archive extraction constitutes scientific verification.

Do not unnecessarily reimplement or modify E1–E4.

If the supplied package is missing a required capability, identify that gap and implement the smallest justified extension, with its own tests and documentation.

### Other research sources

Use the Master Evidence Codebook v1.0, its existing validation material, and TEAG v13 where available.

If any named reference is unavailable, report that fact. Do not invent its content or pretend to have used it.

The approved Methodology Specification takes precedence over informal example values or generic literature conventions.

## 2. Scope and scientific boundaries

The research concerns prospective deliberate co-orbital RPO threats.

The initial adverse-effect mechanism remains:

**Deliberate degradation of a target spacecraft's attitude-pointing performance through mechanical contact.**

The threat hypothesis is prospective.

It requires:

- Physical Opportunity for a specified contact interaction.
- Mechanism- and target-specific technical Capability.
- A compatible physical–functional interaction pathway.
- Harmful Intent concerning the specified adverse effect, attributable to the relevant actor.

It does not require:

- Observable preparation.
- Initiation of the operation.
- Completed execution.
- An observed adverse effect.

These are separate propositions.

Physical proximity does not independently establish contact feasibility.

Technical sophistication does not independently establish mechanism-specific Capability.

A documented mission objective does not necessarily describe every actual objective.

An allegation concerning information collection does not establish harmful Intent for mechanical-contact interference.

The historical cases must not be assigned ground-truth hostile or benign labels without appropriate independent evidence.

## 3. Historical cases

Use two candidate case families.

### H1 — MEV-1 / Intelsat 901

Primary historical application.

Investigate the documented servicing mission, including publicly available planning, regulatory authorization, spacecraft technical information, historical orbital observations, rendezvous, and docking.

The case is valuable because actual physical interaction and declared cooperative servicing are documented.

However, later successful docking does not establish which physical conditions an analyst could have demonstrated before docking.

Likewise, the documented cooperative purpose does not automatically establish the logical absence of all other possible objectives.

The assessment must retain the specified harmful-contact event rather than reinterpreting ordinary docking as inherently harmful.

### H2 — Luch/Olymp-K / Athena-Fidus

Conditional evidence-limited historical application.

Investigate the reported 2017 proximity episode, historically available orbital evidence, actor-attribution information, and the French public allegation made in September 2018.

The allegation concerns reported information-acquisition activity.

That is distinct from the mechanical-contact interference mechanism selected for this experiment.

Do not transform this case into a positive harmful-contact example without mechanism-specific supporting evidence.

It may be scientifically valuable primarily for evaluating source provenance, competing explanations, historical availability, and restraint in Intent inference.

### Candidate primary-source starting points

Identify and verify the original records, including:

- FCC Public Notice DA 19-584, issued June 21, 2019, concerning MEV-1/Intelsat 901 authorization.
- Original Northrop Grumman, Space Logistics, and Intelsat records documenting mission planning and later operations.
- The CNES archive of Florence Parly's September 7, 2018 address concerning Luch/Olymp-K and Athena-Fidus.
- Relevant contemporaneous government and operator statements.
- Historical orbital products from an identifiable provider, including their original creation/availability metadata.

These are research starting points, not a pre-approved complete evidence corpus.

Verify exact publication dates, document versions, technical claims, and accessibility before treating any item as eligible evidence.

---

# E5.1 — Historical Case Selection, Availability, and Prospective Cutoffs

## 4. E5.1 hypothesis

**H5.1:** Historical co-orbital RPO episodes can be represented through reproducible, temporally bounded evidence snapshots that preserve source provenance, mechanism-specific applicability, and the distinction between contemporaneously available information and subsequent retrospective knowledge.

The experiment must determine which cases and cutoffs are sufficiently documented for meaningful historical assessment.

## 5. Historical source discovery

Perform genuine source research for both cases.

Search appropriate primary and secondary collections, including:

- Government and regulatory archives.
- Spacecraft operator and manufacturer records.
- Technical papers and mission documentation.
- Public historical orbital datasets.
- Relevant observation and analytical publications.
- French-language sources for Luch/Olymp-K.
- Independent reporting where it adds distinct information.
- Sources documenting alternative explanations or limitations.

Preserve the search procedure.

For every search, record the source collection, search expression or retrieval rule, access conditions, language, retrieval date, and material coverage limitations.

Prioritize primary material, but do not assume an official source proves every underlying assertion it contains.

Secondary reporting may preserve historical context and additional observations, subject to qualification.

Document failed searches, unavailable archives, inaccessible documents, incomplete language coverage, and missing physical records.

Do not claim exhaustive historical collection merely because common sources have been retrieved.

## 6. Case eligibility criteria

Evaluate both cases against:

1. Identifiable spacecraft, target, episode, and candidate actors.
2. Relevance to the specified contact-based mechanism.
3. Historical source availability.
4. Adequacy or limitations of physical evidence.
5. Technical Capability evidence availability.
6. Contextual and Intent evidence availability.
7. Reproducibility of the evidence snapshot.
8. Documented source dependencies and coverage limitations.

Assign a justified case status:

- Full prospective reconstruction eligible.
- Evidence-limited historical application.
- Not eligible for the intended evaluation.

A case must not be labeled fully eligible simply because historical documents exist.

An evidence-limited case remains useful when the experiment can demonstrate exactly which claims are supportable and which remain unassessed.

## 7. Establish historically justified assessment cutoffs

For MEV-1, investigate candidate information states around:

- June 21, 2019: regulatory/planning information.
- October 2019: post-launch, pre-docking information.
- February 24, 2020: candidate near-event prospective snapshot.
- February 26, 2020: post-docking information state.
- April 2020: later retrospective reference information.

These are candidate milestones, not automatically approved cutoff timestamps.

For Luch/Olymp-K, investigate:

- Contemporaneous 2017 information, if recoverable.
- Information demonstrably available before September 7, 2018.
- The information state after the September 7, 2018 official allegation.
- Later retrospective material.

Select final cutoff timestamps only after examining actual source availability.

Record the time zone and temporal precision of each decision.

Distinguish:

- Event time.
- Source publication time.
- Historical availability time.
- Analyst acquisition time, if known.
- Research retrieval time.
- Processing time.
- Assessment information cutoff.
- Prospective horizon.

Declare the evidence-access policy.

A reconstruction of information demonstrably publicly accessible by a cutoff must not be described as the actual historical knowledge state of a specific analyst without supporting evidence.

Do not treat a post-event publication describing an earlier activity as eligible before its availability date.

## 8. Historical orbital data eligibility

For every orbital product, record:

- Spacecraft identity and catalog identifier.
- Original element set or measurement record.
- Reference frame and time system.
- State epoch.
- Creation or dissemination date, where established.
- Provider and data version.
- Historical availability evidence.
- Processing and propagation model.
- Uncertainty and observation-coverage limitations.
- Source dependencies and shared orbital solutions.

An orbital element epoch is not the same as the date on which that element set became available.

Do not use a later orbit solution or later observations in a purportedly prospective physical reconstruction unless the analysis is explicitly labeled retrospective.

Do not treat a TLE-derived broad proximity estimate as proof of mechanical contact feasibility.

### E5.1 outputs

Produce case eligibility manifests, source-discovery manifests, historical availability ledgers, candidate and accepted cutoff records, coverage assessments, and explicit exclusion/unresolved-eligibility ledgers.

No E5 threat conclusions should be generated during this phase.

---

# E5.2 — Historical Evidence, Atomic Records, and Qualification

## 9. E5.2 hypothesis

**H5.2:** A provenance-preserving, source-grounded qualification procedure can transform historical RPO records into auditable, mechanism-specific IOC propositions while distinguishing observations, reported assertions, justified inferences, and unresolved conditions without promoting source authenticity or relevance into unauthorized hypothesis constraints.

The historical evidence must be actually collected and interpreted.

Do not replace genuine source collection with fabricated source excerpts, synthetic historical events, or predetermined IOC states.

## 10. Atomic evidence representation

Use the established conceptual representation:

`e_k = (id_k, d_k, r_k, t_event, t_available, mu_k, y_k, l_k, b_k, P_k, A_k)`

Preserve:

- Unique evidence identity.
- Original source.
- Underlying reporting root.
- Event and availability times.
- Evidential modality.
- Exact source-grounded content.
- Translation, extraction, and interpretation lineage.
- Evidence Codebook classification.
- Candidate propositions.
- Assumptions, alternative explanations, and known limitations.

Preserve original document passages and their locations.

For multilingual material, retain original language and translation alongside each other.

Do not substitute an English interpretation for the historical source without documenting the transformation.

For orbital observations, retain the actual measurement or data product and its relevant processing assumptions.

## 11. Master Evidence Codebook

Retain the existing nine nonexclusive evidence families:

- E1 — Orbital behavior and physical conditions.
- E2 — System identity and attribution.
- E3 — Mission purpose and coordination.
- E4 — Technical and operational capability.
- E5 — Reconnaissance and acquisition.
- E6 — Strategic positioning and signaling.
- E7 — Interference and effects.
- E8 — Actor-relational context.
- E9 — Alternative explanations and environment.

Use the existing Codebook's subtype and rule definitions where available.

Classification does not establish proposition truth, inferential admissibility, numerical weight, or independent corroboration.

One observational root may produce several separately meaningful propositions without becoming multiple independent observations.

## 12. Typed historical propositions

Distinguish:

- Source assertions.
- Observed conditions.
- Reported activities.
- Planned activities.
- Demonstrated functions.
- Inferred technical conditions.
- Actual actor-purpose hypotheses.
- Causal claims.
- Unresolved interpretations.

Examples of prohibited automatic strengthening include:

`DeclaredPurpose(a,g,t) -> ActuallyPursues(a,g,t)`

`PlannedDocking(s,b,t) -> PerformedDocking(s,b,t)`

`ReportedManipulator(s) -> ContactEffectCapable(s,b,m)`

`ReportedProximity(s,b,t) -> ContactOpportunity(s,b,m,t)`

These implications require separately justified inference rules and scientific conditions.

Preserve negation, modality, tense, activity status, actor, target, adverse-effect mechanism, and temporal applicability.

## 13. Provenance and reporting dependencies

Reuse the E3 provenance infrastructure.

Distinguish distinct documents from underlying evidentiary acts.

Multiple articles repeating an operator announcement or an official allegation do not automatically provide independent corroboration.

Distinct observations may still share an upstream sensor, orbital solution, translation, or analytical model.

Unknown dependence is not evidence of independence.

Preserve source-root relationships, unresolved dependencies, document versions, processing models, and source-to-proposition derivations.

Corrections or withdrawals must create versioned revisions, not delete the historical record.

## 14. Evidence qualification

Use the Methodology Specification's substantiation classes:

`U = Unresolved`

`Q = Qualified`

`S = Well-supported`

These classifications concern the source-grounded proposition and its scope.

They are not numerical reliability scores.

A well-supported assertion about a mission declaration does not automatically authorize a constraint on the actor's actual harmful Intent.

Separately evaluate whether a qualified proposition is authorized to constrain a specific IOC hypothesis.

Apply the established inferential gates:

- G1 — Evidential validity and provenance.
- G2 — Actor, activity, target, mechanism, and temporal scope.
- G3 — Explicit hypothesis contradiction.
- G4 — Material alternative explanations.
- G5 — Source dependency and observational completeness.
- G6 — Approved implication and compatibility mapping.
- G7 — Testable input/output contract, traceability, and abstention/escalation.

For each applicable gate, record the result, justification, reviewer or procedure, and supporting evidence.

Do not claim automatic semantic validation merely because the codebook contains a corresponding qualitative safeguard.

## 15. Levels of authorized evidence use

Each proposition must have a separate inference-use disposition:

1. Retained contextual evidence without an IOC constraint.
2. Qualified qualitative or relational evidence.
3. Authorized logical constraint.
4. Authorized numerical compatibility mapping.
5. Withheld or unresolved proposed inference.

Authorization must identify the exact IOC destination, mechanism, actor, target, and temporal scope.

A hard exclusion requires a justified contradiction.

A quantitative constraint requires an appropriate observation and calibration model, including commensurability where values from heterogeneous channels are combined.

Do not reuse synthetic E1–E4 compatibility values as historical measurements.

If numerical inference cannot be authorized, retain logical or qualitative results and explicitly withhold unsupported numerical quantities.

## 16. E5.2 tests H2-1 through H2-7

Implement and evaluate:

**H2-1 — Source preservation:** Correct preservation and source identification for official, technical, orbital, and multilingual records.

**H2-2 — Temporal eligibility:** Correct distinction between historical source availability and later publications.

**H2-3 — Reporting dependencies:** Correct grouping of repeated reporting while preserving genuinely distinct observations.

**H2-4 — Semantic fidelity:** Preservation of assertions, allegations, planning, execution, negation, and temporal scope.

**H2-5 — Mechanism-specific Capability:** No invalid promotion of generic or cooperative functions into harmful-contact Capability.

**H2-6 — Intent and attribution:** No invalid promotion of declarations, geopolitical context, actor identity, or information-acquisition allegations into contact-specific harmful Intent.

**H2-7 — Physical sufficiency:** No unqualified promotion from public orbital proximity to contact-level Opportunity.

Use actual historical source examples for evaluation.

Separately implement negative controls using deliberately corrupted or invalid interpretations. Clearly label those controls as synthetic modifications of the analysis, not historical observations.

## 17. Independent source adjudication

Establish an adjudication protocol before evaluating final extraction and qualification performance.

Define:

- Proposition annotation units.
- Source-span matching rules.
- Scope and attribution matching.
- Dependency adjudication criteria.
- Qualification decision criteria.
- Reviewer disagreement handling.
- Material error categories.
- Independent review procedures.

Where feasible, have a qualified reviewer inspect important source passages independently of the automated extraction.

Do not label a second language-model judgment as independent expert validation merely because it comes from a different model invocation.

If genuine independent human or domain-expert review cannot be obtained, preserve review-ready adjudication packets, identify provisional decisions, and state that independent scientific adjudication remains incomplete.

The system may independently verify arithmetic and structural data contracts without substituting that verification for source interpretation review.

Do not invent inter-annotator agreement values or precision/recall metrics.

### E5.2 outputs

Produce the source corpus or lawful source references, atomic evidence ledger, typed proposition ledger, Codebook classifications, provenance graph, qualification records, authorization decisions, withheld-inference records, and adjudication package.

Preserve every material source and evidence limitation.

---

# E5.3 — Historical IOC Hypotheses and Prospective Assessment

## 18. E5.3 hypothesis

**H5.3:** The integrated IOC–TEAG methodology can construct and evaluate mechanism-specific prospective threat hypotheses from qualified historical evidence while preserving common-pathway consistency, actor and temporal scope, competing explanations, and the inferential limits of the evidence.

Evaluate:

- H5.3a — Hypothesis validity.
- H5.3b — Authorized evidence integration.
- H5.3c — Preservation of unresolved alternatives.
- H5.3d — Prospective historical validity.

## 19. Historical joint hypothesis construction

Use the general methodology:

`J_B subseteq H_O(B) × H_C(B) × H_I(B)`

For mechanism `m` and declared pathway catalog `Lambda_m`, define:

`T_m^Lambda(B) = I_m_up(B) intersect union_lambda P_m,lambda^OC(B)`

The complete event requires at least one compatible physical–functional pathway and harmful purpose directed toward the specified adverse effect.

Preserve actor attribution, target, time horizon, and mechanism identity.

The 32-state binary E1–E4 model remains a computational reference fixture.

Do not force historical actor attribution, technical-function uncertainty, competing purposes, or partially characterized pathways into that binary model when the representation would alter their meaning.

Use a scientifically adequate finite representation where possible and document its granularity and limitations.

If the model is too coarse, preserve unresolved alternatives or refine only the necessary representation.

## 20. Historical pathway models

Begin from the E1–E4 reference pathway concepts:

- Pathway A — Direct body-interface contact.
- Pathway B — Appendage capture/manipulation.

These are illustrative technical pathway definitions, not assumptions that both historical spacecraft support these implementations.

Review their applicability to the actual spacecraft and target.

For every modeled pathway, identify:

- Required physical interaction.
- Relevant orbital and relative-motion conditions.
- Necessary technical functions.
- Target-specific requirements.
- Temporal overlap requirements.
- Common physical–functional witness assumptions.
- Available observations and model limitations.
- Residual unmodeled pathway limitations.

A witness existing mathematically under a stipulated model does not prove the interaction occurred or was operationally available.

An unresolved witness must not be assigned structural impossibility.

Do not introduce universal distance, relative-speed, maneuver-budget, or contact-force thresholds without an applicable physical model.

## 21. Historical IOC assessment

For each case and cutoff, consume the E5.2-qualified evidence snapshot.

Apply only authorized constraints.

Preserve the distinction between:

- Physical Opportunity.
- Technical Capability.
- Harmful Intent.
- Compatible joint physical–functional conditions.
- Preparation, execution, and observed effects.

Evaluate the threat event at the highest inferential level actually authorized:

### Logical

Report relationships between the nonempty logical survivor set and the event, including whether the modeled threat is excluded, required by all survivors, or unresolved.

An empty survivor set indicates inconsistency/frame failure, not a substantive threat conclusion.

### Qualitative

Report justified partial orderings or comparisons and their scope.

Do not invent numerical grades from ordinal rankings.

### Quantitative TEAG

Only where numerically authorized:

`r_E(h) = min(pi_0(h), all authorized kernels)`

`K_E = sup_h r_E(h)`

For positive, numerically valid `K_E`:

`pi_hat_E(h) = r_E(h)/K_E`

`Pi_E(T) = sup_(h in T) pi_hat_E(h)`

`N_E(T) = 1 - sup_(h not in T) pi_hat_E(h)`

`W_E(T) = Pi_E(T) - N_E(T)`

Report the raw peak, normalization conditions, threat and complement witnesses, binding constraints, and all scientific qualifications.

If `K_E=0`, report the applicable contradiction/frame-failure status and withhold ordinary normalized bounds.

If numerical compatibility or cross-channel commensurability is unauthorized, withhold numerical fusion and explain why.

Do not substitute a synthetic vacuous numerical field for a historically uncalibrated assessment and then report it as an empirical result.

## 22. Historical assessment record

Use Chapter 7's conceptual interface:

`A_(B,tau,v) = (B,v,T,E_tau,L,Q,U,Z)`

Include:

- Assessment frame.
- Analytical and hypothesis versions.
- Threat predicate.
- Eligible evidence snapshot.
- Authorized constraints.
- Permitted inferential outputs.
- Unresolved conditions and limitations.
- Provenance and computational certificates.

Every result must identify the highest inferential level supported.

Uncomputed or unauthorized numerical values must not be encoded as zero.

## 23. Preserve competing hypotheses

For each assessment, retain relevant alternatives including:

- Physically and functionally compatible interaction without harmful Intent.
- Harmful Intent without contact Opportunity.
- Harmful Intent and Opportunity without required technical functions.
- Opportunity and Capability on incompatible pathways.
- Unresolved controlling-actor attribution.
- Incomplete technical or pathway knowledge.
- Nonexclusive mission objectives.

Explain which alternatives prevent stronger conclusions.

A maximizing configuration is a model-relative witness, not established historical truth.

Do not produce a threat explanation by combining Opportunity from one configuration with Capability from another incompatible configuration.

## 24. E5.3 tests H3-1 through H3-6

**H3-1 — Historical hypothesis construction**

Verify assessment scope, mechanism, joint domain, and threat-event semantics.

**H3-2 — Physical Opportunity and Capability**

Evaluate what historical physical and technical evidence actually supports about contact-specific feasibility and functionality.

**H3-3 — Actor attribution and harmful Intent**

Evaluate episode-specific purpose and actor alternatives without conflating statements, allegations, or unrelated mechanisms.

**H3-4 — Integrated prospective assessment**

Evaluate the complete IOC event and report the authorized inferential level, alternatives, and withholding.

**H3-5 — Cutoff comparison**

Reconstruct assessment changes across source-eligible information states.

Distinguish new evidence, correction, model revision, physical evolution, and changed horizon.

**H3-6 — Retrospective reference comparison**

Compare prospective propositions with later independently reviewed information, without injecting that information into earlier assessments.

Report each test's actual outcome and any incomplete conditions.

Do not assume the cases must produce numerical threat bounds.

## 25. Temporal interpretation

Keep the assessment horizon separate from the information cutoff.

A change in physical Opportunity due to actual spacecraft motion is not automatically an evidential contraction of an unchanged threat event.

A later correction must create a new analytical version with correct replay.

A retrospective reference record must not overwrite the earlier historical assessment.

Do not calculate operational time-to-warning metrics unless a predeclared warning criterion and independently justified reference event are available.

A retrospective sequence of uncertainty bounds is not itself demonstrated operational warning performance.

---

# E5.4 — Independent Validation and Scientific Reporting

## 26. E5.4 hypothesis

**H5.4:** A layered historical validation protocol can evaluate temporal integrity, evidential justification, structural correctness, and retrospective consistency while distinguishing verified methodological behavior from unresolved historical facts and unsupported operational-performance claims.

## 27. Validation layers

Evaluate separately:

**Layer 1 — Source and temporal validation**

Source identity, historical availability, faithful representation, and reproducible collection.

**Layer 2 — Evidence-to-hypothesis validation**

Scientific qualification, actor and mechanism scope, authorization, physical and technical applicability.

**Layer 3 — Mathematical and assessment validation**

Joint-event correctness, authorized constraints, logical inference, and any permitted TEAG calculations.

**Layer 4 — Historical empirical corroboration**

Independent later information concerning specific physical, technical, or purpose-related propositions.

Passing one layer does not establish success at another.

## 28. Retrospective reference standard

Create a proposition-level reference adjudication.

Use:

- Supported.
- Contradicted.
- Unresolved.
- Scope mismatch.
- Not evaluable.

Each determination must include its precise proposition, source basis, temporal scope, independence limitations, and adjudication status.

Do not create a single hostile/benign truth label from a collection of different propositions.

For example, later documented docking may substantiate completed contact without proving that the earlier public evidence established contact feasibility or that the actor intended harmful degradation.

An official allegation establishes that the allegation was made; it does not automatically establish the alleged underlying conduct.

Keep prospective and retrospective evidence collections separate.

## 29. E5.4 validation tests V1–V8

### V1 — Historical information integrity

Independently verify source eligibility, data availability, and absence of hindsight contamination.

### V2 — Proposition and qualification accuracy

Evaluate independently adjudicated source-grounded propositions, classifications, extraction fidelity, and authorization.

### V3 — Physical–functional hypothesis validity

Verify common pathway consistency, target applicability, temporal requirements, and appropriate handling of incomplete physical models.

### V4 — IOC integration and inference correctness

Verify that each assessment result follows from its admitted constraints without unsupported inference.

### V5 — Retrospective proposition-level comparison

Compare earlier assessments to later reference evidence, identifying support, contradiction, unresolved status, scope mismatch, and lack of evaluability.

### V6 — Temporal reconstruction and revision

Verify replay, source cutoff integrity, correction handling, versioning, and distinction between evidence updates and changed assessment questions.

### V7 — Historical sensitivity and comparison

Evaluate a bounded set of alternative source interpretations, attribution assumptions, physical models, and pathway-coverage conditions.

Do not create arbitrary numerical sensitivity sweeps when historical numerical inference is unauthorized.

### V8 — Explanation fidelity and reproducibility

Verify that every reported claim traces to the applicable source, interpretation, authorized constraint, hypothesis event, and computation or logical derivation.

Every test must report:

- Test identity and applicable case/cutoff.
- Evaluated objects.
- Reference basis.
- Result.
- Evidence supporting that result.
- Failures and withheld findings.
- Scientific limitations.

## 30. Scientific metrics

Use separate, claim-specific metrics.

### Source and temporal integrity

Report:

- Source coverage and metadata completeness.
- Historical eligibility violations.
- Unresolved availability.
- Incorrect post-cutoff inclusions.
- Source and dependency documentation limitations.

### Semantic extraction

Where a defensible independent reference exists, report:

- Proposition precision and recall.
- Entity and attribution errors.
- Negation and modality errors.
- Temporal scope errors.
- Mechanism mismatches.
- Unsupported strengthening.
- Relevant omissions.

Define matching rules and denominators before calculation.

### Unsupported inference rate

Follow Methodology Specification Eq. 9.1:

`UIR = |R \ R_supported| / |R|`, for nonempty `R`.

Report undefined when `R` is empty.

Report conclusion counts and categories separately.

The metric depends on the scientific adequacy of the reference adjudication.

### Provenance completeness

Follow Eq. 9.2:

`PC = number of outputs with complete required lineage / number of outputs requiring lineage`

Report undefined when the denominator is zero.

A complete provenance chain does not prove source truth.

### Physical–functional validity

Report event-predicate agreement, invalid pathway combinations, unresolved witnesses, and pathway-coverage restrictions.

### Computational correctness

Independently verify numerical values where authorized, including raw peaks, normalization, possibility, necessity, widths, and witnesses.

Preserve E1–E4's regression requirements.

### Retrospective corroboration

Report independently supported, contradicted, unresolved, scope-mismatched, and unevaluable proposition counts.

Do not use unresolved reference states as false or true labels.

### Scientific completeness

Report how many planned assessments were:

- Executed at logical level.
- Executed at qualitative level.
- Executed with authorized numerical evaluation.
- Appropriately withheld.
- Evidence-limited.
- Computationally incomplete.
- Not executed.
- Failed validation.

No composite score should substitute for these separate outcomes.

## 31. Historical comparisons with E4

Where scientifically meaningful, reuse the E4 baseline structures to evaluate:

- Physical-only versus integrated evidence.
- Contextual-only versus integrated evidence.
- Flat versus pathway-compatible IOC events.
- Logical-only versus authorized graded inference.

Use the same historical source packet and cutoff where comparisons require them.

Do not penalize restricted-evidence baselines for justified abstention.

Do not manufacture a numerical comparison by assigning arbitrary historical compatibility values.

If a comparison lacks the necessary models or calibrated inputs, report it as logical, qualitative, or unevaluable.

## 32. Independent scientific review

Separate the following review responsibilities:

**Historical evidence review:** Source interpretation, provenance, availability, multilingual content, and reporting dependencies.

**Physical/technical review:** Orbital data adequacy, mechanism requirements, technical functionality, and witness assumptions.

**Assessment verification:** Joint hypothesis semantics, admitted constraints, calculations, withheld outputs, and explanations.

Where feasible, obtain independent review of consequential claims rather than relying exclusively on the same processing system that generated them.

Preserve reviewer disagreement and adjudication decisions.

Do not claim that software test independence establishes independent scientific adjudication.

Do not invent reviewer identities, decisions, agreement statistics, or validation outcomes.

Where expert review is not available, prepare explicit review-ready evidence packets and mark the corresponding scientific claim as pending or not independently adjudicated.

## 33. Historical negative controls

Perform deliberate corruption tests in disposable copies.

The independent audit must reject:

1. Post-cutoff evidence introduced into prospective snapshots.
2. Source assertions strengthened into unverified real-world conditions.
3. Plans promoted to completed actions.
4. Repeated reporting treated as independent corroboration.
5. Information-acquisition allegations transformed into harmful-contact Intent.
6. Missing technical evidence treated as proved technical absence.
7. Broad orbital proximity treated as established contact feasibility.
8. Later orbit solutions substituted for historically available products without disclosure.
9. Changed horizons or pathway sets labeled as fixed-event confidence updates.
10. Unresolved witness conditions converted into structural impossibility.
11. Unauthorized numerical compatibility grades inserted into an assessment.
12. Withheld quantities replaced by zeros.
13. Missing source or exclusion ledger entries.
14. Corrupted reference adjudications or scientific status labels.
15. Unsupported claims in narrative summaries or scientific results tables.

The verifier must inspect actual output content and cross-file consistency, not only archive hashes.

Preserve original historical sources and accepted earlier experiment outputs unchanged.

---

# Final E5 Scientific Reporting

## 34. Historical results package

Prepare four principal scientific result categories for Journal Paper #1.

### Result 1 — Prospective historical reconstruction

Document source discovery, historical eligibility, candidate and selected cutoffs, source dependencies, and limitations of historical information availability.

### Result 2 — Joint IOC historical assessment

Show the supported Opportunity, Capability, Intent, and common-pathway findings for each assessment.

Report logical, qualitative, or numerical outputs only at their authorized levels.

### Result 3 — Evidence qualification and scientific restraint

Demonstrate consequential differences between source assertions, authorized hypotheses, unsupported inferences, and unresolved alternatives.

Use actual historical examples linked to original source passages.

### Result 4 — Retrospective corroboration and validation limits

Compare prospectively assessed propositions with later independently reviewed evidence and document the limits of empirical corroboration.

Do not report invented historical detection accuracy.

## 35. Scientific interpretation requirements

For every principal historical finding, state:

1. What historical question was assessed?
2. What evidence was available at the cutoff?
3. Which physical and contextual propositions were qualified?
4. Which IOC constraints were scientifically authorized?
5. Which threat and non-threat alternatives remained?
6. What was the highest permissible inferential level?
7. Which conclusions were independently corroborated?
8. Which remained unresolved or unvalidated?
9. What source or model limitations affect the conclusion?
10. What contribution does the finding make to the dissertation?

Retain unresolved or negative findings as legitimate scientific results.

A case with unresolved harmful Intent can still demonstrate evidential scope preservation, but it cannot be counted as a validated positive or negative threat-recognition outcome.

## 36. Required deliverables

Deliver a complete E5 package with the following components.

### A. Executable E5 implementation

Create:

`experiments/e5/`

Use the existing research architecture.

Organize E5.1–E5.4 so that source collection, qualification, assessment, and validation remain distinguishable.

### B. Genuine historical evidence corpus

Include preserved public source records where redistribution is permitted.

For restricted or unavailable materials, include source identifiers, retrieval methods, restrictions, and limitations.

Do not fabricate source documents or orbital observations.

### C. Case and cutoff manifests

Include final assessment frames, historical availability records, eligibility decisions, episode definitions, candidate actor/target relationships, and prospective horizons.

### D. Atomic evidence and provenance records

Include source-linked atomic evidence, typed propositions, translations, reporting roots, transformation lineage, and version histories.

### E. Scientific qualification and authorization

Include Codebook classification, U/Q/S substantiation, applicable G1–G7 reviews, authorized constraints, withheld proposed inferences, and supporting reasons.

### F. Historical IOC assessments

Include all executed case/cutoff assessments, the declared hypothesis representation, pathway requirements, logical/qualitative/numerical outputs, unresolved alternatives, and complete source-to-conclusion lineage.

### G. Retrospective reference collection

Include later evidence separately from prospective inputs, with proposition-level reference determinations and independence qualifications.

### H. Independent verification and validation

Include:

- E1–E4 regression outcomes.
- E5 test outcomes.
- Independently derived numerical references where applicable.
- Semantic and historical integrity audits.
- Corruption-probe results.
- Scientific review and adjudication status.
- Unresolved validation obligations.

### I. Scientific report

Prepare a complete E5 research report containing:

1. Research objectives and hypotheses.
2. Historical case selection.
3. Source collection methodology.
4. Historical information cutoffs.
5. Evidence provenance and qualification.
6. Joint IOC hypothesis construction.
7. Mechanism-specific Opportunity and Capability analysis.
8. Harmful Intent and actor-attribution analysis.
9. Prospective assessment results.
10. Retrospective proposition comparisons.
11. Historical and methodological sensitivity.
12. Independent validation results.
13. Scientific limitations and incomplete work.
14. Claim-specific findings for Journal Paper #1.
15. Remaining empirical validation requirements.

Use restrained academic language.

Do not invent results or populate tables before the relevant analyses are executed.

### J. Reproducibility package

Preserve E1–E4 and package E5 with:

- README and exact execution commands.
- Source manifests.
- Collection and retrieval logs.
- Evidence snapshots.
- Qualification and adjudication records.
- Case and model manifests.
- Analysis code and environment.
- Assessment outputs.
- Independent verification scripts.
- Test reports.
- Scientific report.
- Reproducible tables and figures.
- SHA-256 integrity manifest.
- Known limitations and incomplete tasks.

A clean rerun must not silently overwrite the preserved reference outputs.

## 37. Completion and acceptance criteria

E5 is complete only when:

1. Historical source discovery has actually been performed for both candidates.
2. Source availability, case eligibility, and cutoff decisions are documented and reviewable.
3. The resulting evidence corpus contains authentic, traceable historical records or justified source-access limitations.
4. Atomic evidence and candidate propositions preserve original source meaning.
5. Material evidence interpretations and inferential permissions have been reviewed under the declared protocol.
6. The historical joint hypothesis representations preserve the specified mechanism and common-pathway requirements.
7. All E5.3 assessment configurations have been executed where scientifically possible.
8. Unsupported numerical assessments are withheld with explicit reasons.
9. Prospective assessments remain separate from retrospective information.
10. Retrospective reference adjudications are proposition-specific and supported by identified evidence.
11. Source, semantic, mathematical, and reporting audits have been executed.
12. Material reporting corruption is rejected by independent verification.
13. Accepted E1–E4 functionality remains intact.
14. All required reporting outputs are internally consistent.
15. Unfinished evidence collection, expert review, physical validation, or empirical calibration is disclosed.
16. Every substantive scientific claim identifies its supporting test and validation level.

Do not claim complete empirical validation when required adjudications or physical models are unavailable.

Do not declare the experiment successful merely because the implementation runs or returns correct withholding statuses.

Conversely, do not declare a scientifically complete evidence-limited assessment invalid simply because no calibrated historical threat bounds are available.

Distinguish:

- Completed experiment with supported unresolved conclusions.
- Correctly withheld scientific inference.
- Missing historical evidence.
- Missing or unvalidated physical model.
- Incomplete scientific adjudication.
- Computational failure.
- Methodological failure.

These are different outcomes and must be reported separately.

## 38. Explicit prohibitions

Do not:

- Modify accepted E1–E4 scientific definitions without documented authorization.
- Build a separate unverified IOC–TEAG inference engine.
- Replace real historical research with synthetic evidence.
- Assign arbitrary numerical compatibility grades to historical sources.
- Treat possibility values as probabilities.
- Assume that an official allegation proves its underlying assertion.
- Treat declared cooperative intent as proof that every adverse objective was absent.
- Treat proximity as contact feasibility.
- Treat generic technical functions as target-specific harmful-contact Capability.
- Convert source or classification categories directly into numerical threat weights.
- Treat source multiplicity as independent corroboration.
- Treat missing observations as falsification.
- Treat an incomplete pathway catalog as exhaustive.
- Use future information in earlier prospective assessments.
- Treat prospective threat as requiring observed preparation, execution, or effects.
- Treat later docking as proof that pre-docking evidence was sufficient.
- Treat information-acquisition allegations as proof of mechanical-contact intent.
- Present MEV-1 and Luch/Olymp-K as independently verified benign and hostile labels.
- Invent independent scientific reviewer decisions.
- Invent physical validation thresholds, calibration samples, or accuracy metrics.
- Claim operational threat-detection, warning, or generalization performance unsupported by the evaluated evidence.
- Expand E5 into a new adverse-effect mechanism merely to produce a positive historical case.
- Implement unrelated operational dashboards or production software.
- Begin additional dissertation experiments not specified here.

## 39. Required final scientific handoff

Conclude with a claim-specific research handoff answering:

**1. Which historical source and temporal-reconstruction obligations were actually completed?**

**2. What did the evidence establish about physical Opportunity, technical Capability, and harmful Intent in each historical episode?**

**3. Which complete prospective threat conclusions were scientifically justified, and at what inferential level?**

**4. Which conclusions were withheld or remained unresolved, and why?**

**5. How did the prospective assessments compare with the independently reviewed retrospective record?**

**6. What does E5 demonstrate beyond the synthetic E1–E4 experiments?**

**7. What scientific limitations remain before claiming empirically validated threat recognition or operational warning performance?**

End with a clear acceptance assessment distinguishing completed research, computational verification, scientific validation, and unresolved external-review obligations.

The goal is a defensible historical research experiment—not an artificially decisive threat assessment.