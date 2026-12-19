# Experiments E1–E3: Finite Computational Verification

**Release Mode:** Archived-output verification *(drop-in directory for E1–E3 fixtures and verification logs before tagging `v1.0.0`)*.

## Scope Reported in Manuscript (Section 5.1)
- **E1:** Finite predicate enumeration and unresolved-interface retention (`(Pi, N, W) = (1, 0, 1)`).
- **E2:** 187 update stages across 44 cases verifying order-independent batch/sequential min-contraction, indicator Choquet recovery of `(N_E(T), Pi_E(T))`, explicit withholding at `K_E = 0`, and positive information content `I_k` with unchanged width `W_E(T)` (numerical discrepancy `<= 1e-12`).
- **E3:** 45 assessment snapshots verifying W3C PROV shared-root deduplication, withdrawal replay, and temporal cutoff isolation.

## Pre-Release Drop-In Checklist
Before tagging `v1.0.0` on GitHub/Zenodo:
1. Copy the accepted E1–E3 verification scripts, JSON/CSV fixtures, and archived pass logs into this directory unchanged.
2. Append their SHA-256 hashes to `manifests/SHA256SUMS.txt`.
3. Update this README to state whether each fixture is directly re-executable (`python3 ...`) or archived-output verified.
