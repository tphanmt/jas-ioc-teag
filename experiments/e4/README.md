# Experiment E4: Physics-Grounded GEO RPO Monte Carlo Benchmark

**Release Mode:** Full executable deterministic reproduction (1,000 trials = 5 scenarios × 200 stochastic trials, fixed seed `20261217`).

## Executed Code & Outputs (Preserved Byte-Identical)
- `rpo_physics.py`: Rotating-RIC Hill–Clohessy–Wiltshire (HCW) transfer solver, 6D Gaussian tracking covariance `P_0` → `chi2_6` possibility kernels, and rigid-body contact impulse / reaction-wheel attitude disturbance witness.
- `inference_engines.py`: Joint IOC–TEAG, Flat IOC–TEAG, paired Choquet severity (computed per trial from noisy arrival-speed estimates, zero `x_true` leakage), Vanilla 32-state Joint-Frame DST (B2), Flat-IOC Bayes (B3-Flat), and Pathway-Coupled Joint Bayes (B3-Joint).
- `run_e4_benchmark.py`: Deterministic 1,000-trial runner and Figure 1 / Figure 2 generator.
- `e4_physics_mc_results.csv` & `e4_physics_summary.csv`: Exact datasets backing Table 2 and Figure 2.
- `e4_audited_sensitivity.csv` & `e4_audited_authorization.csv`: Parametric compatibility-grade sweep and Capability-authorization withholding datasets backing Figure 3.

## Reproduction Command

```bash
python3 experiments/e4/run_e4_benchmark.py
```

Running `python3 verify_release.py` executes `run_e4_benchmark.py` in an isolated temporary directory and asserts byte-identical SHA-256 match against the archived `e4_physics_mc_results.csv` and `e4_physics_summary.csv` plus all Table 2 numerical values.
