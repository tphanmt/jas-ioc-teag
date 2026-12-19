# E2 manuscript-development tables

Values below were checked against executed exports. Display rounding does not replace the full-precision JSON/CSV records.

## Final sequence results

| Sequence | Raw peak K | Possibility | Necessity | Width | Indicator Choquet [lower, upper] | Pathway-count Choquet [lower, upper] |
|---|---:|---:|---:|---:|---|---|
| Vacuous | 1 | 1 | 0 | 1 | [0, 1] | [0, 2] |
| A: compatible IOC | 1 | 1 | 0.8 | 0.2 | [0.8, 1] | [0.8, 2] |
| B: complete mismatch | 1 | 0.2 | 0 | 0.2 | [0, 0.2] | [0, 0.4] |
| C: non-harmful Intent favored | 1 | 0.2 | 0 | 0.2 | [0, 0.2] | [0, 0.4] |
| D: opposing graded evidence | 0.2 | 1 | 0 | 1 | [0, 1] | [0, 2] |

## Incoming information and event resolution

| Incoming observation | Aggregate surprisal S (nats) | Information I | Signed width reduction |
|---|---:|---:|---:|
| A: Opportunity | 1.609438 | 0.8 | 0 |
| A: Capability | 1.609438 | 0.8 | 0 |
| A: harmful Intent | 1.609438 | 0.8 | 0.8 |
| C: non-harmful Intent | 1.609438 | 0.8 | 0.8 |
| Nonbinding q=0.5 Opportunity kernel after A | 0.138629 | 0.129449 | 0 |
| Uniform cap 0.2 after A | 1.609438 | 0.8 | -0.8 |

## Normalization regression

| Evaluator | Order | K | Possibility | Necessity | Width |
|---|---|---:|---:|---:|---:|
| Correct raw-equivalent evaluator | k1 then k2 | 0.4 | 1 | 0.375 | 0.625 |
| Correct raw-equivalent evaluator | k2 then k1 | 0.4 | 1 | 0.375 | 0.625 |
| Intentionally wrong reinflated-state update | k1 then k2 | Not a retained raw ledger | 0.8 | 0 | 0.8 |
| Intentionally wrong reinflated-state update | k2 then k1 | Not a retained raw ledger | 1 | 0.375 | 0.625 |

The two kernels assign threat/non-threat grades (0.5,0.25) and (0.4,1), respectively. The negative control is not a second admissible inference method.
