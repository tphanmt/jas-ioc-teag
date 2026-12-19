# E5 historical RPO evidence and prospective IOC assessment

E5-1.0.1 is an evidence-limited historical application. Source collection and
computational/reporting verification are implemented. Independent historical,
multilingual and physical/technical scientific adjudication remains pending.
The package does not establish empirically validated threat recognition.

## Execute

From the bundle root:

```bash
python -m pip install -r experiments/e5/requirements-test.txt
python verify_integrity.py
python reproduce.py --output /absolute/new/empty/destination --figures
```

For E5 alone, from `experiments/e5`:

```bash
python -m pip install -r requirements-test.txt
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest -q
python -m e5_reference.run --output /absolute/new/e5
python tests/verify_exports.py /absolute/new/e5
python -m e5_reference.publication --results /absolute/new/e5
python tests/verify_publication.py /absolute/new/e5
python inputs/codebook/validate_codebook.py
```

The standalone run refuses an existing scientific-output directory. Only the
launcher's two test-log files (`pytest.xml`, `test_run.txt`) may already exist;
the evaluator does not modify them. A run cannot replace preserved sources,
annotations or previous scientific records. The reproduction is offline using
the collected excerpt/reference packet; it does not claim a fresh web collection.

## Reading order and artifacts

1. `SCIENTIFIC_REPORT.md`: historical findings, assumptions and acceptance limits.
2. `ADJUDICATION_PROTOCOL.md`: matching units, review roles and abstention rules.
3. `inputs/sources.json`, `corpus/`: original locators, preserved short excerpts,
   versions, locations and historical availability limitations.
4. `inputs/atomic_evidence.json`, `propositions.json`: source-grounded records,
   original/translation lineage, modality, codebook subtypes and typed claims.
5. `inputs/cases.json`, `cutoffs.json`, `pathways.json`, `orbital_products.json`:
   case eligibility, selected times, technical requirements and missing data.
6. `results/qualifications.json`, `review_packets.json`: U/Q/S scope, G1–G7,
   authorization dispositions and unresolved review obligations.
7. `results/configurations.json`, `provenance_graph.json`: complete records and
   E3 graph primitives with source/evidence/proposition/rule/model/output links.
8. `results/assessment_summary.csv`, `assessment_summaries.md`: independently
   audited categorical/narrative outputs, including unexecuted and withheld cases.
9. `results/temporal_comparisons.json`, `historical_sensitivity.json`: changed
   absolute horizons, source-root removals and explicit model alternatives.
10. `results/retrospective_reference.json`: ten provisional literature proposals;
    none is an independently adjudicated historical truth label.
11. `results/independent_checks.json`, `independent_verification.json`: software
    contract checks; numerical discrepancies are null because historical numerical
    inference is unauthorized, not artificially zero.
12. `results/journal_tables/`, `figures/`: source-linked tables and three candidate
    journal figures with PDF/SVG/PNG, captions and independently checked CSV data.

## Scope and minimal extension

The E1–E4 binary reference remains unchanged. Historical records are not assigned
its synthetic q values or witness hours. E5 uses 11 Boolean completion flags for
O/C conditions, harmful-contact purpose, unknown pathway compatibility, actor
linkage and three concurrent purpose alternatives. Their 2,048 completions are
logical possibilities under explicit assumptions, not validated physical
trajectories. E1 Boolean operators implement the event; E3 immutable graph
primitives implement provenance. No new TEAG inference engine is introduced.

Physical and contextual source branches remain separate until the conditional
common-pathway event query. Actual physical witnesses are uncomputed. Source
claims do not become IOC constraints; no historical numeric field, raw peak,
possibility/necessity, width or Choquet result is manufactured. Explicit
conditional actor/witness sensitivity flags are model conditions, never observed
historical facts. Two pathways are illustrative and nonexhaustive.

The independent checker imports no production E1–E5 code for expected values.
It uses integer-bit enumeration, a separate UTC-bound eligibility implementation
and independently constructed graph/report contracts. The input seal pins the
reviewed provisional research packet; changing historical inputs requires a
versioned scientific input review and new seal. That engineering seal cannot
validate the source interpretations it pins. Software tests are not external
scientific adjudication, and the codebook validator tests registry/design
integrity rather than semantic or physical truth.

The source corpus lawfully preserves short passages and original references,
not complete copyrighted publications. Original orbital data and full historical
web versions were not obtained. The source manifest distinguishes reviewed text,
indexed text, blocked originals and reporting reproductions. Do not describe the
collection as exhaustive or as a particular historical analyst's knowledge.

## Corrected capture policy and comparison roles

The strict independent historical-capture policy has no regulator exception.
The sealed research corpus contains no independently timestamped historical
captures, including for S01. Both strict-policy configurations are therefore
not executed. This does not change the primary dated-document policy or its
regulatory source record.

There are 70 configurations: 54 baseline views, 12 substantive sensitivity
alternatives and four no-op controls. The assertions-only and
no-semantic-transfer configurations for each case retain their existing IDs
but are explicitly marked as no-op controls: the baseline already makes
neither semantic transfer nor stronger world-level inferences.
`assessment_summary.csv` includes a `comparison_role` column.
`historical_sensitivity.json` lists no-op controls separately from substantive
alternatives. No extra historical interpretation or evidence has been invented.

Corrected totals are 56 executed logical assessments, 48 with retained
source-context propositions, and 14 unexecuted configurations. Numerical
historical outputs remain withheld for all 70. See `PATCH_VALIDATION_REPORT.md`
for the correction scope and verification record.
