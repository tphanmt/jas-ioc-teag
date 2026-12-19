# jas-ioc-teag

Experiment-organized reproducibility and verification release for:

> **Mechanism-Specific Prospective Threat Assessment for Co-Orbital Rendezvous and Proximity Operations**  
> Tiffany M. Phan and Moriba K. Jah — The University of Texas at Austin (*The Journal of the Astronautical Sciences*, under review)

---

## Release Scope: Executable Reproduction vs. Archived-Output Verification

To maintain strict scientific transparency, this release separates **executable reproduction** from **verification of archived outputs**:

| Directory | Experiment | Release Mode | What Is Verified |
|---|---|---|---|
| `experiments/e1_e3/` | Finite algebraic, Choquet, and provenance verification (E1–E3) | **Archived-output verification** *(drop-in slot for E1–E3 suite)* | Finite predicate enumeration, order-independent contraction, provenance deduplication (`<= 1e-12` discrepancy) |
| `experiments/e4/` | Physics-grounded GEO RPO Monte Carlo benchmark (1,000 trials, S1–S5) | **Full executable reproduction** | Bit-identical replay of `e4_physics_mc_results.csv`, `e4_physics_summary.csv`, Table 2 metrics, and Figures 1–2 |
| `experiments/e5/` | Retrospective documentary reconstructions (MEV-1, Luch/Olymp-K) | **Archived-output verification** *(availability data included; drop-in slot for full E5 v1.0.1 audit logs)* | Cutoff availability, surviving logical completions, and 70/70 numerical withholding |
| `experiments/h3_p3a/` | Historical Case H3 Phase P3A (`O-1` ballistic characterization only) | **Executable SGP4/Vallado validation + two-tier Space-Track replication** | 11/11 passing `run_p3a_validation.py` (68/68 Vallado states), archived `v0.7.0`/`v0.7.1` JSON hashes & Table 4 values; raw Space-Track TLEs withheld per User Agreement |

---

## Quick Start

Tested with **Python 3.13.11** and the pinned packages in `requirements.txt`:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

### One-Command Release Verification

Run the independent verification script to check SHA-256 manifests, replay the E4 1,000-trial benchmark in a temporary directory, verify Table 2 and Table 4 numbers, and execute H3's 11/11 Vallado/SGP4 validation suite:

```bash
python3 verify_release.py
```

To skip the ~15-second E4 Monte Carlo replay and run only hash, Table 2/4 numeric checks, and H3 validation:

```bash
python3 verify_release.py --fast
```

---

## Repository Structure

```text
jas-ioc-teag/
├── README.md
├── LICENSE
├── CITATION.cff
├── requirements.txt
├── .gitignore
├── verify_release.py
├── experiments/
│   ├── e1_e3/         # Finite verification suite (drop-in README + manifest instructions)
│   ├── e4/            # Executed E4 code, 1,000-trial deterministic CSVs, sensitivity data
│   ├── e5/            # E5 historical availability data + drop-in README for full v1.0.1 logs
│   └── h3_p3a/        # Executed v0.6.7-rc2 SGP4 workflow, 11/11 validation, Vallado fixtures, archived JSONs
├── figures/           # Publication PDF figures (Figures 1-3 and historical availability)
├── supplementary/     # Untouched v0.7.3 & v0.7.4 H3 archives + H3_P3A_SUPPLEMENTARY_MATERIAL.md
└── manifests/         # SHA256SUMS.txt and RESTRICTED_INPUTS.md (Space-Track non-redistribution ledger)
```

---

## Space-Track Compliance Notice

Per the Space-Track.org User Agreement, **no raw Space-Track GP/TLE rows are included in this repository**. See `manifests/RESTRICTED_INPUTS.md`, `experiments/h3_p3a/README.md`, and `supplementary/H3_P3A_SUPPLEMENTARY_MATERIAL.md` for both the original-input verification hash (`SRC-ST-GP-HISTORY-20261217`) and the independent Space-Track reconstruction procedure.

## Permanent Archival & Citation

[![DOI](https://zenodo.org/badge/github/1503522268.svg)](https://doi.org/10.5281/zenodo.25425300)

Cite the fixed Zenodo release DOI (see `CITATION.cff`) rather than a mutable GitHub branch.
