# Analysis Directory

Generated analysis outputs should be written here.

Suggested layout:

- `cysteine_pairs.csv` — cysteine SG pair distances from PDB files
- `disulfide_summary.md` — interpreted disulfide/cysteine summary
- `dtt_states.csv` — DTT protonation-state and docking metadata
- `cphmd_runs.csv` — constant-pH run inventory
- `trajectory_metrics.csv` — RMSD/RMSF/SASA/distance metrics
- `figures/` — plots and structural figures
- `reports/` — markdown summaries

Do not commit large trajectory files, checkpoint files, or HPC output dumps unless explicitly needed. Prefer summaries, scripts, and small representative outputs.
