# E3 manuscript-development tables

All triples are (possibility, necessity, width). Values are from executed exports; display rounding is separate from the full-precision records.

## Evidence qualification and dependency

| Fixture | Treatment | K | Event triple |
|---|---|---:|---|
| D1 | Duplicate atomic record; one numerical constraint | 1 | (1, 0, 1) |
| D2 | Three publications, one reporting root | 1 | (1, 0, 1) |
| D3 | Two distinct observations, identical kernels | 1 | (1, 0, 1) |
| D4 | Opportunity plus qualitative limited Capability | 1 | (1, 0, 1) |
| D5 | Unsupported complete Capability withheld | 1 | (1, 0, 1) |
| D5 | Defective control: unsupported Capability forced | 1 | (1, 0.8, 0.2) |
| D6 | Conflicting distinct observations retained | 0.2 | (1, 0, 1) |
| D7 | Unresolved joint qualification | withheld | withheld |
| D8 | Genuinely joint O-C restriction retained | 1 | (1, 0, 1) |

## Revision and replay

| Fixture | Original | Revised | Key diagnostic |
|---|---|---|---|
| R1 | (1, 0.8, 0.2) | (1, 0, 1) | Withdraw one observation |
| R2 | (1, 0.8, 0.2) | (1, 0, 1) | Remove both shared-root branches; retain I |
| R2_ALT | (1, 0.8, 0.2) | (1, 0, 1) | Retain O through its valid alternative route |
| R3 | (1, 0.8, 0.2) | (0.2, 0, 0.2) | Explicit source supersession |
| R4 | (0, 0, 0) | (1, 0, 1) | Restore 16 hard-excluded configurations |
| R5 | (1, 0.8, 0.2) | (1, 0, 1) | Change inference rule, preserve source |
| R7 | (1, 0.8, 0.2) | (1, 0, 1) | Same historical evidence; later model/rule version |
| R8 | (1, 0, 1) | (1, 0, 1) | K changes 0.2 to 1 despite identical event triple |

## Historical information eligibility

| Cutoff | Public-information reconstruction | Actual-acquisition reconstruction |
|---|---|---|
| 12 | (1, 0, 1) | (1, 0, 1) |
| 15 | (1, 0.8, 0.2) | (1, 0, 1) |
| 17 | (1, 0.8, 0.2) | (1, 0.8, 0.2) |

The Intent-related event occurs at hour 8, but its report is public at 14, acquired at 16 and processed at 16.5. At processed-policy cutoff 16 it remains ineligible. The absolute assessment interval remains [0,24].

## Joint factor information loss

| O_A | C_A | Original joint grade | Minimum of marginal grades |
|---:|---:|---:|---:|
| 0 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 0.2 | 1 |
| 1 | 1 | 1 | 1 |

The two component marginals are vacuous. Their minimum loses the restriction on eight full configurations, even though the event triple remains (1,0,1).
