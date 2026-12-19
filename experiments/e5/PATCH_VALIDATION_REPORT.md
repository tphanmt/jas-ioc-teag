# E5 capture-policy and no-op-control correction

Implementation revision: E5-1.0.1.

## Scope

This revision corrects two issues identified in the supplied E5-1.0.0 bundle.
The original uploaded archive is not modified. The accepted E1–E4 files and
embedded accepted E4 archive are preserved byte-for-byte.

Historical source excerpts, source annotations, codebook, research inputs,
retrospective proposals, and their scientific-review status are unchanged.
The sealed input packet retains its original E5-1.0.0 policy version: this is
an implementation/reporting correction, not a new historical collection or
new scientific input review. The implementation and export manifest identify
the correction as E5-1.0.1.

## Strict historical capture

The earlier evaluator and independent reference exempted S01, the FCC notice,
from the strict independent historical-capture requirement. The source record
does not document an independently timestamped historical capture. Its dated
regulator publication does not fulfill that different requirement.

The exemption has been removed from both procedures. The sealed corpus has
no qualifying historical captures, so neither strict-policy configuration
executes. S01 remains eligible under the primary dated-document policy at the
same cutoffs as before. No present-day retrieval is substituted for historical
capture evidence.

Corrected execution totals:

| Facet | Original | Corrected |
| --- | ---: | ---: |
| Planned configurations | 70 | 70 |
| Executed logical assessments | 57 | 56 |
| Executed assessments retaining source context | 49 | 48 |
| Not executed: missing required snapshot | 13 | 14 |
| Numerical historical outputs withheld | 70 | 70 |

These facets overlap. No unexecuted assessment is encoded as an all-zero threat
result or an empirically established vacuous numerical field.

## Interpretation controls

For both H1 and H2, `assertions_only` and `no_semantic_transfer` already perform
the same scientific operation as the integrated baseline. Their configuration
IDs are retained for traceability; they are now explicitly labeled no-op
controls rather than distinct interpretation alternatives.

- Configuration and assessment assumption notes explain why each is a no-op.
- The complete assessment CSV includes a `comparison_role` column.
- Sensitivity reports list no-op control IDs separately from substantive
  alternative IDs and identify each outcome's role.
- The status ledger reports 54 baseline views, 12 substantive alternatives,
  and four no-op controls.
- The scientific report and READMEs use those distinctions and corrected totals.

No stronger historical interpretation, new evidence, compatibility grade,
physical model, source adjudication, or hostile/benign label was introduced.

## Verification

The complete E1–E5 reproduction uses the pinned pytest and Matplotlib versions.
This revision was verified with Python 3.13.11, pytest 9.2.0 and Matplotlib
3.10.8. The upstream bundle's documented original environment is Python 3.12;
the revision does not claim to have repeated that exact runtime.
The revised suite contains 1,337 tests: 352 E1, 416 E2, 154 E3, 257 E4 and
158 E5. The 27 additional E5 tests cover source-identity invariance, both strict
snapshots, all four no-op controls, corrected counts, and five rehashed output
corruptions specifically targeting these corrections.

There are 45 E5 corruption probes: 39 core-report probes and six publication
source-data probes. The independent core and publication audits must pass.
Exact execution outcomes are recorded in `results/verification_summary.json`,
the current test logs, and `results/clean_package_check.json`.

The clean-package check independently extracts the revised archive, verifies
its checksums, and regenerates all 14 core E5 scientific reports to a separate
destination for byte-for-byte comparison. It also regenerates and audits the
journal tables and figure-source CSVs. This is not a second scientific
adjudication or a claim of empirical threat-recognition performance.

The 54 baseline assessment records and their scientific findings are unchanged
from the supplied E5 bundle. Only the strict H1 configuration changes substantive
execution status; no-op configurations change explanatory metadata. Additional
summary/report schema fields identify comparison roles.
