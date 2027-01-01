# Analysis Directory

Generated analysis outputs should be written here.

Suggested layout:

- `cysteine_pairs.csv` — cysteine SG pair distances from the 6FD8 asymmetric unit
- `cysteine_pairs_assembly1.csv` — cysteine SG pair distances from biological assembly 1
- `disulfide_summary.md` — interpreted disulfide/cysteine summary
- `dtt_states.csv` — DTT protonation-state and docking metadata
- `cphmd_conditions.csv` — constant-pH condition inventory
- `cphmd_runs.csv` — constant-pH run inventory (pending trajectory metadata)
- `trajectory_metrics.csv` — RMSD/RMSF/SASA/distance metrics (pending trajectories)
- `work-orders/` — per-backlog-task analysis work orders
- `figures/` — plots and structural figures
- `reports/` — markdown summaries

Do not commit large trajectory files, checkpoint files, or HPC output dumps unless explicitly needed. Prefer summaries, scripts, and small representative outputs.
