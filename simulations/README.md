# Simulations

Configured simulation inputs and job matrix for the gamma-S crystallin / DTT
project. These are **job definitions and templates** — they describe systems
the lab runs on HPC (Palmetto/AMBER stack); no trajectories are stored here.

## Layout

- `systems/<system>/` — tleap inputs and system metadata for `apo`,
  `dtt_sh0`, `dtt_sh1`, `dtt_sh2`
- `docking/` — DOCK6 input templates for the three DTT protonation states
- `umbrella/` — umbrella-sampling window definitions targeting the
  Cys24–Cys24 inter-chain disulfide distance
- `qmmm/` — AMBER/ORCA QM/MM input template and QM region spec
- `analysis/` — cpptraj input scripts (RMSD, RMSF, SASA, H-bonds, distances,
  PCA, MMPBSA)
- `jobs/` — generated run matrix: 300 job specs covering every
  system × condition × replicate × segment combination
- `manifest.yaml` — matrix summary and engine notes

## Run matrix

| Dimension | Values | Count |
|-----------|--------|-------|
| Systems | apo, dtt_sh0, dtt_sh1, dtt_sh2 | 4 |
| Conditions | md, cphmd pH 6.8 / 7.0 / 7.2 / 7.4 | 5 |
| Replicates | rep1–rep3 | 3 |
| Segments | 5 × 200 ns = 1000 ns per job set | 5 |
| **Total jobs** | | **300** |

## Engines

- System building: `tleap` (AMBER), matching `Protocols/Gamma-S 101`
- CpHMD residue renaming: `scripts/../pdbs/pdb_to_cph_conversion.py` workflow
  (ASP→AS4, GLU→GL4 for titratable residues)
- Analysis: `cpptraj`, `MDAnalysis`
- QM/MM: AMBER QM/MM region with ORCA backend (see `docs/qm-region.md`)

## Status

All jobs are `status: configured`. Mark `completed` only after trajectory
outputs and analysis summaries are added under `analysis/`.
