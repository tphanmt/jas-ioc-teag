# Master Evidence Codebook — Context-Aware Space Domain Awareness
**Version:** 1.0 (consolidated design draft)  
**Date:** 26 October 2026  
**Status:** Research specification; qualitative rules approved as design baseline, but numerical admissibility mappings, empirical validation, and full rule execution remain pending.  
**Companion artifact:** `SDA_Master_Evidence_Rule_Registry_v1.0_draft.json`

> **Scope and claim discipline:** This codebook is a research-defined, doctrine-informed decision specification. E1–E9 names, gates G1–G7, operational propositions, and example mappings are *not* official doctrine or intelligence standards. Only appropriately validated evidence may produce scoped compatibility constraints. Possibility is knowledge admissibility, not event probability or threat likelihood.

## Executive design decisions

- Retain **five non-exclusive, non-exhaustive** operational propositions over at most 32 configurations; do not treat an all-zero configuration as ignorance.
- Keep **physical and technical evidence** distinct from **contextual/actor-relational evidence** until source-linked validated propositions support joint assessment.
- Retain **five linked logical layers**: sources → reported/observed evidence → validated propositions → two separate downstream interfaces (**IOC/Choquet** and **TEAG compatibility**).
- Use **G1–G6** as mandatory compatibility-contraction eligibility gates and **G7** as an automation/auditability engineering acceptance criterion.
- Retain **native uncertainty**, temporal validity, document/source/evidentiary-act identities, and independent correction/replay paths.
- Use **raw TEAG minimum contraction** and normalize only for reporting using the raw supremum; no invented numerical grade or PGD result.
- Keep **PGD** a future plugin, not a journal implementation dependency; preserve a research validation platform rather than claim an operational SDA system.

## 1. Operational assessment frame

An assessment frame is `F=(actor_candidates, target_or_affected_system, W, scoped_activities, evidence_cutoff, frame_version)`. Target may be null where inapplicable. Any actor, target, window or activity expansion changes the frame and requires fresh validation of mappings.

| Flag | Operational proposition | Clarification |
|---|---|---|
| `C` | Coordinated/cooperative activity | Scoped established coordination or agreement; not interchangeable with national authorization. |
| `B` | Routine activity | Ordinary functioning or servicing; may coexist with other objectives, not a blanket non-adversarial guarantee. |
| `R` | Reconnaissance | Deliberate reconnaissance or intelligence-directed information acquisition relevant to assessed operation. |
| `P` | Strategic positioning | Deliberate positioning, signaling, demonstration or preparation for an operational strategic objective; excludes mere incidental advantage. |
| `X` | Counterspace effects-oriented activity | Credible effects-oriented preparation, attempt or employment; not a legal hostile-act determination. |

`Ω_F ⊆ {0,1}^5`, at most 32 configurations, with logically impossible combinations removed only by documented frame rules. The all-zero state means **none of the five scoped activities occurred**, not lack of analyst knowledge. Unknown and unmodeled causal mechanisms are held in E9, not interpreted as a sixth operational purpose.

### Specific propositions versus broad flags

The knowledge base stores activity-level predicates such as `PerformedManeuver(s,W)`, `GrantedConsent(A,B,a,W)`, `CollectedImagery(A,T,W)`, `DirectedReconnaissance(A,T,W)`, `AttemptedInterference(A,T,W)`; the codebook documents any implication to C/B/R/P/X. **A maneuver is not automatically P; imaging is not automatically R; an outage is not automatically X.**

## 2. Shared five-layer schema

| Layer | Logical record | Required fields and controls |
|---|---|---|
| 1 | SourceRecord | source_id, source_type, origin, document locator, published_at, accessed_at, source reliability caveats, citation/reference, classification/handling where relevant |
| 2 | EvidenceRecord | evidence_id, evidentiary_act_id, source_ids, original statement/measurement, claim_kind (observed/reported/judgment), event_time, availability_time, entities, measurement limits |
| 3 | PropositionRecord | proposition_id, predicate and typed arguments, frame_id, validity window, source/evidence ancestors, alternatives, contradiction references, native uncertainty, validation status |
| 4a | IOCPacket | packet_id, proposition_ids, dimension {Intent-context, Opportunity, Capability}, support direction, shared ancestors, proposed bounded IOC indicators with documented calibration |
| 4b | ConcernAssessment | concern_id, IOC support/concern mapping rationale, Choquet capacity version, sensitivity state; distinct from compatibility |
| 5 | CompatibilityRecord | decision_id, proposition_id, frame_id, owning_family_rule_id, G1–G6 evidence, affected configuration IDs, proposed cap mapping version, reviewer/execution status, evidence act key |

A source document can contain multiple distinct measurements; multiple documents can reproduce a single evidentiary act. Identity/deduplication is based on the **underlying act** plus lineage, not a document count. Provenance dependency graphs must also capture derived assessment reuse and shared-source dependence. Avoid claiming independent corroboration from repeated claims.

**Proposition statuses:** `ACCEPTED`, `QUALIFIED`, `DISPUTED`, `REJECTED` (plus `PENDING` while validation is underway). `ACCEPTED` does not mean absolute certainty, and `ACCEPTED` does not by itself authorize TEAG contraction.

**Decision statuses:** `NEUTRAL`, `PENDING_REVIEW`, `CONTRACTION_ELIGIBLE`, `APPLIED`, `WITHDRAWN`, `REPLAYED`. Pending or disputed data may motivate research but cannot add a new unsupported cap below 1.

**Uncertainty** is typed and native: state/trajectory sets, operator attribution candidate sets, performance envelopes, causal candidate mechanisms (allowing co-occurrence), validity intervals, and alternative interpretations. Data gaps stay gaps; do not translate all uncertainty to uncalibrated percentages.

## 3. Global validation and automation rules

| ID | Test or engineering requirement | Automatic contract |
|---|---|---|
| G1 | Evidentiary validity | Accepted/qualified proposition with source lineage and relevant caveats; disputed is withheld or reviewed. |
| G2 | Scope match | Typed actors, target, event/action and temporal window align with assessment frame. |
| G3 | Explicit incompatibility | Identify a specific activity claim that the candidate configuration contradicts; do not rely on suspiciousness. |
| G4 | Alternatives checked | Evaluate relevant competing and joint explanations; preserve unknown candidate mechanisms. |
| G5 | Dependencies/completeness | Dedup underlying act; check lineage, source coverage and detection sensitivity for negative evidence. |
| G6 | Authorized mapping | The versioned codebook contains a reviewed mapping for this predicate and frame type. |
| G7 | Automation and auditability | Every rule has typed inputs, evaluable condition, output, abstention/uncertainty behavior, version, provenance and review/exception path. Engineering criterion, *not* additional evidentiary contraction gate. |

**Global outcomes:** `RECORD` (store support with no automatic cap), `NEUTRAL` (`κ=1` where no validated contradiction), `CANDIDATE` (run G1–G6, then approved cap assignment), `REVIEW` (preserve uncertainty/route exception), `REPLAY` (recompute from versioned active evidence). Distinct, already-approved evidence continues to apply when a new item is neutral or pending.

**Automation classes:** `D` deterministic after validated typed inputs; `M` requires a validated model, sensor/physical validator, or bounded semantic extractor with abstention; `H` governs novel predicates, disputed normative rules, rule/calibration changes, or high-consequence exceptions. The registry encodes D/M and review triggers; these are **target implementation classes**, not claims that all models exist.

## 4. Nine evidence families: subtypes and rules

### E1 — Orbital Behavior and Physical Conditions

**Primary owner:** Measured dynamics, geometry, contact, and physical feasibility.  
**IOC role:** Opportunity primarily; Capability only for validated demonstrated function; no direct Intent inference.  
**Doctrinal/support anchors:** SDP3-100:9-12, SDP3-100:19-21, SDP3-100:25-35.

**Recognized evidence subtypes**

| Subtype | Scope |
|---|---|
| `E1.1` — Orbital state and evolution | Reported and validated position, velocity, elements and their uncertainties |
| `E1.2` — Trajectory and maneuver changes | Changes in motion, including E1-M1 observed change; E1-M2 maneuver-consistent; E1-M3 corroborated controlled maneuver |
| `E1.3` — Relative geometry | Range or regime-specific proxies, access, line-of-sight and uncertainty; distinguish longitude from 3-D separation |
| `E1.4` — Persistence and patterns of life | Dwell, repetition, drift and time-bounded behavior |
| `E1.5` — Physical contact and docking | Contact, capture, grappling, docking or verified separation |
| `E1.6` — Orbital and attitude anomalies | Unexpected state or behavior without presupposing a cause |
| `E1.7` — Environment and dynamics | Perturbations, drag, solar activity and propagation assumptions |

**Machine-specifiable qualitative rules**

| ID | Trigger/check and permissible inference | Output | Auto. |
|---|---|---|---|
| `E1-R1` | If evidence establishes proximity, maneuver or dwell without validated purpose, retain all compatible purposes | `NEUTRAL` | D |
| `E1-R2` | If physical function is corroborated, record demonstrated physical capability but do not infer objective | `RECORD` | M |
| `E1-R3` | If validated uncertainty sets exclude a necessary physical condition of a specific activity, propose scoped feasibility contradiction | `CANDIDATE` | M |
| `E1-R4` | If observations are missing or incomplete and detectability is not demonstrated, preserve possibilities | `NEUTRAL` | D |
| `E1-R5` | If a physical anomaly has unresolved natural, technical or operational causes, route to E7 and E9 without intent contraction | `REVIEW` | M |
| `E1-R6` | If orbital measurements or models conflict materially, preserve both and flag source/model adjudication | `REVIEW` | M |

**Shared input slots for this family:** `state_observation`, `model_id`, `time_window`, `uncertainty_set`. Context slots are conditionally required only when material to the rule. Missing values remain unknown, never fabricated; every decision has common IDs, validation status, temporal/actor scope and codebook version.

**Forbidden inference:** Maneuver equals intent; proximity equals consent breach; relative GEO longitude equals three-dimensional separation; nondetection equals physical impossibility.

**Logic checks / vignettes:** (1) Repeat GEO longitude approaches with no mission data → opportunity only; no R/P/X assertion  
(2) Sensor-based maneuver estimate conflicts with a different orbit solution → preserve model disagreement

### E2 — Identity and Attribution

**Primary owner:** Object identity; ownership; operators; role-specific control; event-specific attribution.  
**IOC role:** Contextual linkage and source attribution, not standalone Intent support.  
**Doctrinal/support anchors:** SDP3-100:19-24, OST:VI,VIII, REG:I,II,IV.

**Recognized evidence subtypes**

| Subtype | Scope |
|---|---|
| `E2.1` — Space-object identification | Catalog correlation, designation, conflicting object matches |
| `E2.2` — Legal ownership | Time-valid legal or commercial ownership |
| `E2.3` — Operation and mission responsibility | Responsible operating entity and mission-management role |
| `E2.4` — Technical command and control | Authority and actual exercise of command |
| `E2.5` — Launching-state associations | Launching-state roles under space registration law |
| `E2.6` — Registration and legal jurisdiction | State of registry and associated jurisdiction/control |
| `E2.7` — Event-specific attribution | Actor who actually carried out a specific action |
| `E2.8` — Transfers, disputes and changes | Time-bounded transfers, delegated control and unresolved identity claims |

**Machine-specifiable qualitative rules**

| ID | Trigger/check and permissible inference | Output | Auto. |
|---|---|---|---|
| `E2-R1` | If object identity is verified, record identity without attributing the mission objective | `RECORD` | D |
| `E2-R2` | If ownership or operating relationships are verified, do not infer execution of a particular event | `NEUTRAL` | D |
| `E2-R3` | If command authority and execution are authenticated for the event and time, constrain actor candidates only within that scope | `CANDIDATE` | M |
| `E2-R4` | If launching state or registry is known, retain the legal relationship without imputing command or intent | `NEUTRAL` | D |
| `E2-R5` | If attribution is ambiguous or disputed, retain candidate actors including unresolved and refrain from forced assignment | `REVIEW` | M |
| `E2-R6` | If operator information is not public, do not interpret nondisclosure as concealment or hostility | `NEUTRAL` | D |
| `E2-R7` | If catalogs or actor reports conflict, preserve both with provenance and dependence checks | `REVIEW` | M |
| `E2-R8` | If control, ownership, registry or operator status changes, evaluate relationships only inside their valid intervals | `RECORD` | D |

**Shared input slots for this family:** `entity_ids`, `relation_type`, `candidate_actors`, `validity_interval`. Context slots are conditionally required only when material to the rule. Missing values remain unknown, never fabricated; every decision has common IDs, validation status, temporal/actor scope and codebook version.

**Forbidden inference:** State registry means spacecraft command; nationality implies purpose; owner equals maneuvering commander; missing operator disclosure proves hostile concealment.

**Logic checks / vignettes:** (1) Commercial spacecraft launched abroad → launching state distinct from operator  
(2) Operator transfer near event date → time-valid attribution, no retroactive assumptions

### E3 — Mission Purpose and Coordination

**Primary owner:** Declarations, authorization, consent, tasking, coordination, execution agreement.  
**IOC role:** Intent-relevant context; sometimes operational Opportunity; consent is not absence of R/P/X.  
**Doctrinal/support anchors:** SDP3-100:19-24, SDP3-0, OST:VI,VIII,IX, ICD203.

**Recognized evidence subtypes**

| Subtype | Scope |
|---|---|
| `E3.1` — Declared mission purpose | Who asserted what mission purpose and when |
| `E3.2` — Government authorization and licensing | Applicable legal permission, issuing authority and scope |
| `E3.3` — Operator consent or agreement | Specific actor, target, activity and period of agreement |
| `E3.4` — Operational coordination | Procedures, plans, schedule and information exchange |
| `E3.5` — Mission plans and tasking | Authenticated direction to perform a named activity |
| `E3.6` — Notifications and consultations | Requested, sent, received, acknowledged, denied or consulted |
| `E3.7` — Execution and plan conformity | Independent correspondence between actions and plans |
| `E3.8` — Restriction, withdrawal or denial | Explicit limits, revocation, objection or denial |
| `E3.9` — Purpose ambiguity and conflicting accounts | Disputed statements, gaps and alternative mission purposes |

**Machine-specifiable qualitative rules**

| ID | Trigger/check and permissible inference | Output | Auto. |
|---|---|---|---|
| `E3-R1` | If relevant operator consent is authenticated for the scoped activity, permit contradiction only of claims denying that same consent | `CANDIDATE` | M |
| `E3-R2` | If government authorization is verified, record legal scope without inferring target-operator consent or purpose | `NEUTRAL` | D |
| `E3-R3` | If cooperative purpose is declared, retain as actor claim until independently corroborated | `RECORD` | M |
| `E3-R4` | If actual coordination is verified, limit findings to the coordinated procedures and times; do not infer universal consent | `RECORD` | M |
| `E3-R5` | If operational plan or tasking is authenticated, record planned objective, keeping execution distinct | `RECORD` | M |
| `E3-R6` | If authorized actor expressly denies, restricts or revokes permission, propose contradiction to specifically necessary consent claim within effective interval | `CANDIDATE` | M |
| `E3-R7` | If observed behavior differs from documented plan, record mismatch and consider alternatives; do not infer deception | `REVIEW` | M |
| `E3-R8` | If public coordination or mission statement is absent without complete reporting coverage, do not contract | `NEUTRAL` | D |
| `E3-R9` | If mission-purpose or consent sources conflict, preserve claims and lineage for review | `REVIEW` | M |
| `E3-R10` | If notice is unacknowledged or unanswered, neither infer consent nor refusal from silence | `NEUTRAL` | D |

**Shared input slots for this family:** `party_ids`, `activity_id`, `agreement_or_tasking`, `effective_interval`. Context slots are conditionally required only when material to the rule. Missing values remain unknown, never fabricated; every decision has common IDs, validation status, temporal/actor scope and codebook version.

**Forbidden inference:** National authorization equals target consent; declared purpose proves true purpose; silence equals assent; absent public coordination equals interference.

**Logic checks / vignettes:** (1) Government-licensed operator approaches satellite without documented target consent → keep legal and operator consent separate  
(2) Servicing agreement expires before encounter → no extrapolation beyond window

### E4 — Technical and Operational Capability

**Primary owner:** What specific system functions exist, work, remain available and are used.  
**IOC role:** Capability primarily, selected Opportunity constraints; no automatic Intent inference.  
**Doctrinal/support anchors:** SDP3-100:13-16, SDP3-100:25-35, ICD203.

**Recognized evidence subtypes**

| Subtype | Scope |
|---|---|
| `E4.1` — System architecture and configuration | Hardware, software and functional interfaces |
| `E4.2` — Maneuver and physical-interaction capability | Propulsion, attitude control, capture and docking functions |
| `E4.3` — Sensing and acquisition capability | Sensors, field of regard, signal and onboard data functions |
| `E4.4` — Electromagnetic and link capability | Transmission, reception, RF processing, uplink and crosslink |
| `E4.5` — Ground and command infrastructure | Control stations, networks and supporting access |
| `E4.6` — Effects-producing capability | Technical means potentially capable of interference or damage |
| `E4.7` — Testing and demonstrated performance | Documented tests, demonstrations and conditions |
| `E4.8` — Operational availability and limitations | Readiness, resource limits, dependencies and access |
| `E4.9` — Capability evolution or degradation | Changes, failures, restoration, upgrade and retirement |

**Machine-specifiable qualitative rules**

| ID | Trigger/check and permissible inference | Output | Auto. |
|---|---|---|---|
| `E4-R1` | If technical capability is verified, record its function without inferring operational purpose | `RECORD` | D |
| `E4-R2` | If performance was demonstrated, restrict claim to tested configuration and conditions; do not infer later use | `RECORD` | M |
| `E4-R3` | If relevant capability was available during event, record means, not employment | `RECORD` | M |
| `E4-R4` | If capability employment is verified, propose contradiction only to configurations that explicitly deny that scoped activity | `CANDIDATE` | M |
| `E4-R5` | If a necessary capability is demonstrably absent and alternative means excluded, propose narrow activity infeasibility | `CANDIDATE` | M |
| `E4-R6` | If a capability is merely advertised or asserted, retain source claim without strong contradiction | `NEUTRAL` | M |
| `E4-R7` | If capability status is unknown or records incomplete, preserve alternatives | `NEUTRAL` | D |
| `E4-R8` | If a technology is dual-use, do not map its mere presence to hostile or reconnaissance purpose | `NEUTRAL` | D |
| `E4-R9` | If capability changes over time, apply availability only within documented validity and conditions | `RECORD` | D |
| `E4-R10` | If reports repeat one demonstration, preserve underlying-act identity rather than duplicating capability evidence | `RECORD` | D |

**Shared input slots for this family:** `system_id`, `capability_id`, `performance_conditions`, `availability_window`. Context slots are conditionally required only when material to the rule. Missing values remain unknown, never fabricated; every decision has common IDs, validation status, temporal/actor scope and codebook version.

**Forbidden inference:** Dual-use hardware proves X; technical possibility proves use; lack of onboard imaging excludes all R; outdated tests establish current availability.

**Logic checks / vignettes:** (1) Servicing robotic arm used for maintenance → capability and employment without automatic hostile objective  
(2) Previously maneuver-capable spacecraft loses propulsion → update event-window feasibility only

### E5 — Reconnaissance and Information Acquisition

**Primary owner:** Actor-directed collection, tasking, verification of acquisition, processing and intelligence-directed purpose.  
**IOC role:** Intent-relevant collection objective; acquisition Opportunity and collection Capability from E1/E4.  
**Doctrinal/support anchors:** SDP3-100:16-17, SDP3-100:19-21, SDP3-100:29-32, SDP2-0.

**Recognized evidence subtypes**

| Subtype | Scope |
|---|---|
| `E5.1` — Collection requirements and tasking | Source-linked collection directives and information objectives |
| `E5.2` — Sensor orientation and collection geometry | Physical suitability for a specific target |
| `E5.3` — Surveillance activity | Documented systematic observation |
| `E5.4` — Reconnaissance activity | Information-seeking mission or action |
| `E5.5` — Signals and electromagnetic collection | Received or recorded EM characteristics and contents |
| `E5.6` — Imagery and remote sensing | Optical, IR, radar or other acquisition |
| `E5.7` — Data acquisition and transfer | Information recording, movement, receipt and storage |
| `E5.8` — Processing exploitation and dissemination | Derived products, analysis and downstream delivery |
| `E5.9` — Target-specific collection patterns | Repeated collection-associated behavior, with alternatives |
| `E5.10` — Collection limits and countermeasures | Coverage, resolution, obstruction and acquisition prevention |

**Machine-specifiable qualitative rules**

| ID | Trigger/check and permissible inference | Output | Auto. |
|---|---|---|---|
| `E5-R1` | If a sensor or collection capability is identified, record capability without asserting reconnaissance | `NEUTRAL` | D |
| `E5-R2` | If geometry makes collection feasible, record Opportunity without asserting acquisition | `NEUTRAL` | M |
| `E5-R3` | If sensor pointing or pattern suggests collection but products/tasking are absent, retain alternatives | `REVIEW` | M |
| `E5-R4` | If target-specific acquisition is verified, record scoped acquisition; assess intelligence purpose separately | `RECORD` | M |
| `E5-R5` | If authenticated intelligence-directed tasking aligns with actor, target and time, propose contradiction of configurations excluding that objective | `CANDIDATE` | M |
| `E5-R6` | If deliberate scoped reconnaissance is corroborated, propose contradiction of r=0 configurations only at matching frame granularity | `CANDIDATE` | M |
| `E5-R7` | If processing or dissemination is verified, record the handling stage without presuming harmful effect | `RECORD` | M |
| `E5-R8` | If no collection signature is observed without validated detection coverage, preserve collection alternatives | `NEUTRAL` | D |
| `E5-R9` | If a necessary collection condition is physically excluded after testing alternative means, propose scoped collection-mechanism contradiction | `CANDIDATE` | M |
| `E5-R10` | If collection reporting conflicts, preserve contradictory evidence and dependency paths | `REVIEW` | M |
| `E5-R11` | If collection is part of servicing, positioning or other mission, retain overlapping operational propositions | `RECORD` | D |

**Shared input slots for this family:** `collector_id`, `collection_target`, `modality`, `tasking_or_product`, `time_window`. Context slots are conditionally required only when material to the rule. Missing values remain unknown, never fabricated; every decision has common IDs, validation status, temporal/actor scope and codebook version.

**Forbidden inference:** Our SDA observer is the assessed actor; line-of-sight proves acquisition; acquisition proves military intelligence purpose; reconnaissance proves attack.

**Logic checks / vignettes:** (1) Authorized imagery inspection without intelligence tasking → acquisition not automatically R  
(2) Authenticated secondary intelligence requirement during authorized inspection → C and R may coexist

### E6 — Strategic Maneuver, Positioning and Signaling

**Primary owner:** Strategic positioning objectives, demonstrations, intended communication, preparation.  
**IOC role:** Intent-relevant strategic objective; E1 and E4 own physical and technical feasibility.  
**Doctrinal/support anchors:** SDP3-0, SDP3-100:19-24, JP3-0, ICD203.

**Recognized evidence subtypes**

| Subtype | Scope |
|---|---|
| `E6.1` — Positional advantage | Advantage exists versus deliberate pursuit of advantage |
| `E6.2` — Strategic maneuver and repositioning | Purpose-linked maneuvering |
| `E6.3` — Capability demonstration | Act of demonstration, separated from intent to signal |
| `E6.4` — Deterrent or coercive signaling | Documented influence objective and intended audience |
| `E6.5` — Operational preparation and staging | Preparatory acts for a specified future action |
| `E6.6` — Defensive positioning and protection | Protective maneuver and freedom-of-action measures |
| `E6.7` — Deception and concealment | Purposeful misleading activity, distinguished from ambiguity |
| `E6.8` — Coordinated multi-system positioning | Linked systems and documented operational objective |
| `E6.9` — Operational sequencing | Meaning and limits of multi-step patterns |
| `E6.10` — Strategic claims and uncertainty | Declared versus independently established strategic purpose |

**Machine-specifiable qualitative rules**

| ID | Trigger/check and permissible inference | Output | Auto. |
|---|---|---|---|
| `E6-R1` | If maneuver or position change is observed alone, retain alternative purposes | `NEUTRAL` | D |
| `E6-R2` | If position objectively offers advantage, record advantage without assigning actor motivation | `RECORD` | M |
| `E6-R3` | If authenticated evidence establishes strategic positioning objective for the event, propose scoped p=0 contradiction | `CANDIDATE` | M |
| `E6-R4` | If capability demonstration is observed, do not infer intent to influence an audience | `RECORD` | D |
| `E6-R5` | If intent to deter or coerce is reliably substantiated and scoped, propose contradiction to configurations excluding that signal | `CANDIDATE` | M |
| `E6-R6` | If preparation for a later action is documented, distinguish preparation from attempted or completed employment | `RECORD` | M |
| `E6-R7` | If protective movement is supported, retain defensive interpretation without imputing hostility | `RECORD` | M |
| `E6-R8` | If a strategic objective is only publicly claimed, record claim and its corroboration limits | `RECORD` | M |
| `E6-R9` | If strategic functions overlap, retain jointly possible categories rather than exclusive labels | `RECORD` | D |
| `E6-R10` | If another actor perceives a threat, record their response separately from initiating actor intent | `NEUTRAL` | M |
| `E6-R11` | If only a repeated pattern supports strategic interpretation, require explicit alternatives and assumptions before contraction | `REVIEW` | M |
| `E6-R12` | If required physical or technical condition is ruled out, propose contradiction to specific activity only | `CANDIDATE` | M |

**Shared input slots for this family:** `actor_id`, `observed_action`, `claimed_objective`, `beneficiary_or_audience`, `time_window`. Context slots are conditionally required only when material to the rule. Missing values remain unknown, never fabricated; every decision has common IDs, validation status, temporal/actor scope and codebook version.

**Forbidden inference:** Advantage equals intended advantage; observable demonstration equals coercive signal; a later attack proves all previous maneuvers intended to attack.

**Logic checks / vignettes:** (1) Routine GEO station-keeping creates advantageous geometry → no P from geometry alone  
(2) Documented positional signaling without interference attempt → P can be supported, X not established

### E7 — Interference and Operational Effects

**Primary owner:** Effects, causal mechanisms, attempts, effects-oriented plans, impact.  
**IOC role:** Effect-oriented Intent only if supported; Opportunity and Capability from underlying validators.  
**Doctrinal/support anchors:** SDP3-100:13-16, SDP3-100:20-24, JP3-85, SDP3-101.

**Recognized evidence subtypes**

| Subtype | Scope |
|---|---|
| `E7.1` — Anomaly or performance degradation | Service or behavior deviation from baseline |
| `E7.2` — Electromagnetic and link interference | RF disturbance, spoofing or link event |
| `E7.3` — Cyber and information-system effects | Intrusion, data alteration, loss or disruption |
| `E7.4` — Physical interaction impairment or damage | Contact or physical effects and status |
| `E7.5` — Terrestrial-segment disruption | Ground/network/command infrastructure impact |
| `E7.6` — Attempted interference | Action plus specific effects-oriented objective |
| `E7.7` — Effects-oriented tasking and preparation | Documented objective and preparatory steps |
| `E7.8` — Causal mechanism | Means linked to effect with alternative testing |
| `E7.9` — Event-specific attribution | Actor linked to the action and mechanism |
| `E7.10` — Operational impact and recovery | Impact magnitude, duration, reversibility and restoration |

**Machine-specifiable qualitative rules**

| ID | Trigger/check and permissible inference | Output | Auto. |
|---|---|---|---|
| `E7-R1` | If unexplained anomaly occurs, record event without deliberate-interference inference | `NEUTRAL` | D |
| `E7-R2` | If operational effect is verified, record severity and scope but preserve unknown cause | `RECORD` | M |
| `E7-R3` | If causal mechanism is validated, constrain contradicted causal explanations, not purpose flags without linkage | `RECORD` | M |
| `E7-R4` | If unintentional cause is established for a specific effect, propose contradiction to deliberate causation of that same effect only | `CANDIDATE` | M |
| `E7-R5` | If deliberate interference by the assessed actor is authenticated, propose scoped x=0 contradiction | `CANDIDATE` | M |
| `E7-R6` | If deliberate effects-oriented attempt is proven without result, propose scoped x=0 contradiction while recording failed effect | `CANDIDATE` | M |
| `E7-R7` | If counterspace plan or order is authenticated, record objective without conflating planning, preparation and attempt | `RECORD` | M |
| `E7-R8` | If event-attribution remains unresolved, retain actor candidates and avoid attributing to owner by default | `REVIEW` | M |
| `E7-R9` | If interference is merely technically feasible, do not infer its occurrence or intent | `NEUTRAL` | D |
| `E7-R10` | If no effect is detected without proven sufficient coverage, do not exclude attempted or covert effects | `NEUTRAL` | D |
| `E7-R11` | If incident patterns suggest common causation, reconcile dependencies and alternatives before attributing coordination | `REVIEW` | M |
| `E7-R12` | If necessary causal mechanism is physically excluded, constrain only that mechanism, not every X possibility | `CANDIDATE` | M |
| `E7-R13` | If effects-oriented activity overlaps R/P/C, retain jointly permissible configurations | `RECORD` | D |
| `E7-R14` | If effect, causal or intent evidence conflicts, preserve lineage and flag review before contraction | `REVIEW` | M |

**Shared input slots for this family:** `affected_system`, `observed_effect`, `causal_candidates`, `actor_candidates`, `time_window`. Context slots are conditionally required only when material to the rule. Missing values remain unknown, never fabricated; every decision has common IDs, validation status, temporal/actor scope and codebook version.

**Forbidden inference:** Outage proves attack; severity proves intent; actor ownership proves event causation; failed attempt means no effects-oriented activity.

**Logic checks / vignettes:** (1) Weather-induced communications outage → effect without X attribution  
(2) Verified deliberate jamming attempt unsuccessful → X-related attempted activity without achieved effects

### E8 — Actor-Relational and Strategic Context

**Primary owner:** Relationships, policies, historical activity, access dependencies, source-linked strategic context.  
**IOC role:** Intent-relevant context only when linked to specific evidence; no direct geopolitical threat score.  
**Doctrinal/support anchors:** SDP3-100:16-18, SDP3-100:19-24, SDP3-100:37-38, ICD203, ICD206.

**Recognized evidence subtypes**

| Subtype | Scope |
|---|---|
| `E8.1` — Organizational and institutional relationships | Actors and responsibility relationships |
| `E8.2` — Cooperation and partnership | Recorded service, coalition, coordination or partnership relations |
| `E8.3` — Competition and strategic relations | Documented policy-based or other competitive relationship |
| `E8.4` — Strategic policy and declared interests | Policies and declared objectives, not automatically accomplished actions |
| `E8.5` — Historical activity and behavioral patterns | Time-indexed prior activity and limitations |
| `E8.6` — Access, dependencies and support | Commercial, infrastructure or service access claims |
| `E8.7` — Legal, institutional and policy constraints | Treaties, licensing or organizational limits |
| `E8.8` — Intelligence and strategic assessments | Attributed analytic conclusions and supporting source lineage |
| `E8.9` — Changes in contextual relationships | Time-dependent changes and transfers |
| `E8.10` — Unresolved contextual relationships | Disputed, absent or underdetermined relationships |

**Machine-specifiable qualitative rules**

| ID | Trigger/check and permissible inference | Output | Auto. |
|---|---|---|---|
| `E8-R1` | If cooperative or competitive relationship documented, record only the specific relation, no event-purpose contraction | `NEUTRAL` | D |
| `E8-R2` | If policy states strategic goal, preserve who said it and temporal scope without assuming action | `RECORD` | D |
| `E8-R3` | If historical pattern established, do not transfer purpose automatically to new event | `NEUTRAL` | D |
| `E8-R4` | If access to capabilities established, do not infer actual employment or command authority | `NEUTRAL` | D |
| `E8-R5` | If third-party assessment asserts objective, retain assumptions, original sources and alternative judgments | `RECORD` | M |
| `E8-R6` | If reports duplicate one underlying assessment, deduplicate evidentiary act identity | `RECORD` | D |
| `E8-R7` | If verified relational fact contradicts a specifically necessary factual link, route scoped contradiction to owning family | `REVIEW` | M |
| `E8-R8` | If relationship changes over time, apply correct validity intervals without retrojection | `RECORD` | D |
| `E8-R9` | If actor is competitor or strategic rival, prohibit identity-to-R/P/X mapping | `NEUTRAL` | D |
| `E8-R10` | If relationship unknown or disputed, retain alternatives including unknown | `REVIEW` | M |
| `E8-R11` | If contextual claim motivates investigation, record review/collection priority separately from possibility | `REVIEW` | M |
| `E8-R12` | If context includes event-specific tasking, route to E3/E5/E6/E7 for validation instead of contracting directly | `RECORD` | D |
| `E8-R13` | If contextual assessments disagree, preserve competing interpretations and shared lineage | `REVIEW` | M |
| `E8-R14` | If actors cooperate despite political competition, permit coexisting relationships and activity labels | `RECORD` | D |

**Shared input slots for this family:** `subject_actor`, `object_actor`, `typed_relation`, `validity_interval`, `evidence_lineage`. Context slots are conditionally required only when material to the rule. Missing values remain unknown, never fabricated; every decision has common IDs, validation status, temporal/actor scope and codebook version.

**Forbidden inference:** Geopolitical distance equals hostility; registry or nationality implies operator purpose; commercial service contract equals event command; report repetition equals independent corroboration.

**Logic checks / vignettes:** (1) Competing states exchange collision-avoidance data → cooperation plus strategic competition  
(2) Commercial services purchased by military → service relationship but no assigned event intent

### E9 — Alternative Explanations and Environmental Context

**Primary owner:** Alternative mechanisms, observation limits, negative evidence, adequacy and correction.  
**IOC role:** Usually revises evidence or feasibility, not a standalone Intent/concern indicator.  
**Doctrinal/support anchors:** SDP3-100:9-12, SDP3-100:19-21, ICD203.

**Recognized evidence subtypes**

| Subtype | Scope |
|---|---|
| `E9.1` — Space weather and environment | Environmental candidate mechanisms and measured conditions |
| `E9.2` — Debris and natural-object hazards | Physical-impact and orbital hazard candidates |
| `E9.3` — Spacecraft/infrastructure malfunction | Hardware, software, ground and link failures |
| `E9.4` — Accidental or unintended actions | Errors or unintended actions with event linkage |
| `E9.5` — Sensor and measurement limits | Coverage, geometry, bias and detectability |
| `E9.6` — Data processing/model limits | Propagation, catalog, processing or inference artifacts |
| `E9.7` — Routine operational alternatives | Station-keeping, avoidance, servicing, disposal and common activities |
| `E9.8` — Competing causal explanations | Separate and jointly possible mechanisms |
| `E9.9` — Missing negative or contradictory evidence | Completeness claims and source conflict |
| `E9.10` — Unmodeled mechanisms and insufficiency | Cause set cannot adequately explain event |

**Machine-specifiable qualitative rules**

| ID | Trigger/check and permissible inference | Output | Auto. |
|---|---|---|---|
| `E9-R1` | If event is unexplained or anomalous, retain alternatives without intentionality inference | `NEUTRAL` | D |
| `E9-R2` | If natural explanation is merely plausible, add candidate but do not declare causation | `RECORD` | M |
| `E9-R3` | If a natural or technical cause is established, propose only narrowly scoped contradictions while retaining co-occurring acts | `CANDIDATE` | M |
| `E9-R4` | If malfunction is only reported, separate report from independently established failure | `RECORD` | M |
| `E9-R5` | If accidental action is established, constrain claims that same action was deliberate only when mutually exclusive | `CANDIDATE` | M |
| `E9-R6` | If artifact invalidates prior observation, withdraw impacted proposition and trigger provenance-based replay | `REPLAY` | M |
| `E9-R7` | If routine operation is plausible, retain alternative without automatically establishing B | `NEUTRAL` | D |
| `E9-R8` | If multiple causes remain viable, preserve independent and joint cause combinations | `REVIEW` | M |
| `E9-R9` | If no benign cause is identified, do not infer malicious cause | `NEUTRAL` | D |
| `E9-R10` | If deliberate activity not detected, require validated detection sensitivity before contradiction | `NEUTRAL` | M |
| `E9-R11` | If evidence excludes necessary condition of a particular mechanism, propose mechanism-level contradiction only | `CANDIDATE` | M |
| `E9-R12` | If natural and intentional causes could coexist, preserve joint mechanisms | `RECORD` | D |
| `E9-R13` | If no modeled mechanism adequately explains observation, mark causal model insufficient; do not force operational label | `REVIEW` | M |
| `E9-R14` | If new evidence corrects a prior claim, version and replay all affected downstream determinations | `REPLAY` | D |

**Shared input slots for this family:** `event_id`, `causal_candidate`, `supporting_observations`, `contradictions`, `detection_model`. Context slots are conditionally required only when material to the rule. Missing values remain unknown, never fabricated; every decision has common IDs, validation status, temporal/actor scope and codebook version.

**Forbidden inference:** No identified natural cause proves X; plausible environment cause proves no X; nondetection without coverage proves absence; new evidence restores contracted configurations without ledger replay.

**Logic checks / vignettes:** (1) Radiation event merely coincides with anomaly → candidate cause only  
(2) Catalog propagation artifact creates apparent maneuver → withdraw and replay instead of counter-contraction

## 5. Compatibility mathematics, provenance and replay

Let `E_W` be a set of **distinct active evidentiary acts** with approved cap fields. Initialize `π₀(ω)=1` for all `ω∈Ω_F`. All approved non-neutral caps are strictly positive in the canonical TEAG contraction; the full TEAG falsification mechanism is outside the current journal instantiation unless independently justified.

```text
π_raw,W(ω) = min{ π₀(ω), min_{e∈E_W} κ_e(ω) }
K_W = max_{ω∈Ω_F} π_raw,W(ω)
π_tilde,W(ω) = π_raw,W(ω) / K_W, if K_W > 0
```

Apply new κ on the raw field. If carrying normalized values, first restore the raw equivalent from the state ledger; do **not** repeatedly conjoin a new κ directly against the re-normalized field. Raw updates are commutative, associative, and idempotent over the fixed evidentiary set. `K_W` tracks residual frame compatibility, *not* hostile likelihood. For `K_W=0`, normalization is undefined and frame/evidence review is required.

Projected marginal possibility and necessity for an operational flag `h_i`: `Π(h_i)=max_{ω:ω_i=1} π_tilde(ω)` and `N(h_i)=1-max_{ω:ω_i=0} π_tilde(ω)` (with usual conventions for empty subsets). Alpha cuts: `Ω_{α,W}={ω:π_tilde,W(ω)≥α}`. These are not probabilities, and a single low value is not a declaration that a hypothesis was disproven.

**Grade policy:** `κ=1` is neutral. A grade `<1` requires a separately justified, version-controlled mapping and six passed contraction gates. The current registry contains **no numerical lower caps**; no grade or ratio calibration is claimed. Ordinal grades must not be used as though their differences or ratios have empirical meaning. Choquet concern inputs require their own measurement admissibility, capacity and sensitivity checks, separate from TEAG contraction.

**Correction:** withdraw or supersede an invalid evidentiary act, find its descendant propositions and decisions, and deterministically recompute the affected frame from remaining active evidence. Do not attempt to “reverse” a min-contraction by adding a compensating favorable cap. Preserve old and new assessment snapshots for auditability.

**Relationship to causal explanations:** `M_{e,W}` contains source-linked competing/joint physical, technical, natural, deliberate, and other mechanisms; it is distinct from `Ω_F`. Absence of a known alternative does not establish X; presence of a plausible natural alternative does not establish not-X.

## 6. G7 machine-readable rule specification

The companion JSON file contains all 83 evidence subtypes and 99 rules with stable IDs, conditions, common required identifiers, conditionally needed context fields, output contracts, uncertainty behavior, review triggers, automation classes, validation gates (for contraction candidates), and rule versions. These are **machine-readable rule specifications**; English condition strings are NOT yet an executable policy language or proof of semantic/physical validator correctness.

Before executing a rule automatically, replace its English condition with a reviewed typed predicate evaluator; register its signature and dependencies; test null/unknown/conflicted values; produce a proof trace; and implement an abstention path. Human governance approves codebook changes and numerical grade calibration. An LLM can extract candidate propositions but does **not** independently assign κ.

**Minimal example decision record** (illustrative, not a numerical outcome):

```json
{
  "decision_id": "DEC-EXAMPLE-001",
  "frame_id": "FRAME-001",
  "proposition_ids": ["P-ATTEMPT-001"],
  "evidentiary_act_ids": ["ACT-001"],
  "rule_id": "E7-R6",
  "validation_gates": {"G1": "pass", "G2": "pass", "G3": "pass", "G4": "pass", "G5": "pass", "G6": "pass"},
  "contradicted_configuration_condition": "x == 0 (only if frame scope matches)",
  "outcome": "CONTRACTION_ELIGIBLE",
  "compatibility_mapping_version": null,
  "cap_value": null,
  "reason": "Validated, scoped attempted interference; numerical cap still requires a reviewed mapping",
  "codebook_version": "1.0-draft"
}
```

## 7. Acceptance tests (required before numerical mapping)

| Test | Vignette / trigger | Expected invariant |
|---|---|---|
| `T01` — Neutral proximity | E1 proximity without contextual purpose | No R/P/X contraction; E1 opportunity retained |
| `T02` — Cooperative RPO | Consent and verified servicing | C recognized if frame aligned; no automatic X exclusion |
| `T03` — Overlapping purposes | Authorized inspection plus authenticated intelligence tasking | C and R may coexist; no forced exclusive category |
| `T04` — Dual-use capability | Robot arm present with no effects evidence | Capability retained; no automatic X |
| `T05` — Specific negative capability | Validated impossibility of grappling | Grappling mechanism constrained; broad X not necessarily excluded |
| `T06` — Observed outage | Link failure without causal attribution | Effect recorded; X purpose remains unresolved |
| `T07` — Failed hostile attempt | Verified effects-oriented attempt and no achieved effect | X-absent configurations may be contraction eligible; no fabricated effect |
| `T08` — Incidental advantage | Routine station-keeping creates positional access | P not inferred from advantage alone |
| `T09` — Context identity | Commercial spacecraft serves military customers | Service relations only, no event intent |
| `T10` — Environmental alternative | Geomagnetic storm coincides with outage | Candidate natural mechanism, not automatically established cause |
| `T11` — Uninformative nondetection | No public image or complete detection record | No negative inference |
| `T12` — Duplicate-source ingestion | Same instrument measurement quoted in 3 reports | One underlying act; unchanged π_raw/K under duplicates |
| `T13` — Evidence order | Two distinct caps entered in reverse order | Identical terminal π_raw, K and normalized field |
| `T14` — Corrected observation | Withdraw artifact interpreted as maneuver | Replay descendants; invalidated cap removed |
| `T15` — Frame coverage | An activity outside assessed target/window | G2 fails, no unrelated purpose contraction |
| `T16` — Causal co-occurrence | Technical failure and deliberate interference jointly cause outage | Retain joint-cause explanations |
| `T17` — No scope-complete exclusion | One sensing method ruled out | Do not conclude no reconnaissance in entire window |
| `T18` — Unmodeled anomaly | No causal candidate sufficiently explains event | E9 sufficiency review; do not invent sixth flag |
| `T19` — Uncalibrated grade | Analyst proposes 0.2 without mapping | G6 fails; no numeric κ ingestion |
| `T20` — Abstention | Model extractor returns ambiguous actor linkage | Pending review; no new cap |

**Proposed evaluation metrics (not yet measured):** per-family typed-extraction precision and recall on adjudicated annotations; unsupported-contraction rate; abstention rate by subtype; dependency/deduplication accuracy; event-time leakage rate; replay reproducibility; contradiction trace completeness; cross-family disagreement; drift under source/model variation; and sensitivity to codebook grades/capacity choices. Report all measured metrics alongside sample size and adjudication procedure, not as demonstrated performance here.

## 8. Evidence provenance and doctrine/source register

The sources below motivate **the need to consider** orbital behavior, environmental hazards, intelligence functions, effects, actor relationships and alternative assessments; they do not prescribe our E1–E9 IDs, operational hypotheses, TEAG kernels, automated gates or numerical scales.

| Key | Reference | Location | Use in this codebook |
|---|---|---|---|
| D1 | SDP 3-100, Space Domain Awareness (Nov 2023; Admin Change 1, 22 May 2026) | STARCOM official doctrine library: https://www.starcom.spaceforce.mil/Resources/Digital-Library/ | pp. 9–12 environment and hazards; 13–16 threats and effects; 16–18 actors and services; 19–24 SDA; 25–35 physical/sensor evidence; 37–38 sharing |
| D2 | SDP 2-0, Intelligence | https://www.starcom.spaceforce.mil/Resources/Digital-Library/ | collection, processing and intelligence context; verify local revision before page-specific quoting |
| D3 | SDP 3-0, Operations | https://www.starcom.spaceforce.mil/Resources/Digital-Library/ | movement/maneuver, mission context and operations; verify local revision before page-specific quoting |
| D4 | SDP 3-101, Targeting (Change 1 as officially listed) | https://www.starcom.spaceforce.mil/Resources/Digital-Library/ | effects/targeting context; do not conflate planning with achieved effects |
| D5 | Joint doctrine JP 3-0 and JP 3-85 | https://www.jcs.mil/Doctrine/Joint-Doctrine-Pubs/ | operational functions; electromagnetic interference and jamming definitions |
| L1 | Outer Space Treaty (1967) | https://www.unoosa.org/oosa/en/ourwork/spacelaw/treaties/outerspacetreaty.html | Arts. VI, VIII, IX; national authorization and jurisdiction are distinct from another operator’s event-specific consent |
| L2 | Registration Convention | https://www.unoosa.org/oosa/en/ourwork/spacelaw/treaties/registration-convention.html | Arts. I, II, IV; launching/registry status is not actor command attribution |
| A1 | ICD 203, Analytic Standards | https://www.odni.gov/files/documents/ICD/ICD-203.pdf | Source quality, uncertainty, observation versus judgment, alternatives, changes |
| A2 | ICD 206, Sourcing Requirements | https://www.odni.gov/files/documents/ICD/ICD-206.pdf | Source/reference distinction, source descriptors, traceability |
| M1 | TEAG v13 (user-supplied research formulation) | Local project source: TEAG_v13.pdf | Definition 3.11 evidentiary-act identity; Theorem 3.13 order independence; Remark 3.14 raw-equivalent gauge; measurement admissibility §§3–4 |

## 9. Integration and known limitations

**Manuscript harmonization required:** The prior `JAS_Section_4_evidence_architecture.tex` draft currently describes a computational PGD instantiation, makes IOC packets the apparent prerequisite for TEAG, and uses a hypothesis-dependent orbital Opportunity interface. Those passages must be revised to the current decisions: **defer PGD computation**, use validated propositions for *parallel* IOC and TEAG branches, and make primary orbital Opportunity extraction scenario/regime-specific but not secretly conditioned on behavioral purpose.

**Not completed in this version:** numeric κ calibration; Choquet capacity elicitation/calibration; approved machine predicate syntax and executable rules; validated NLP extractors; event-specific physical sensor/propagation models; human adjudication corpus; empirical error rates; and full TEAG falsification/quantitative-measurement admissibility proofs. No claim of an operationally deployed system or generalized empirical validation is made.

**Research-first acceptance:** demonstrate traceable accepted and abstained packets, check G1–G7 on analytical vignettes, show idempotence/order/replay tests, and present the two real GEO cases as bounded illustrations—not as exhaustive validation of R/P/X distinguishability or PGD execution.

**Change control:** Changes to subtype meaning, operational flags, predicates, mapping rules, κ grades or Choquet capacity require a new version and full dependent-test replay. The public article should document a compact rule overview and point to this expanded codebook as an auditable research artifact.
