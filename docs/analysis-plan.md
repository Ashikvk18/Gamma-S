# Analysis Plan

## Near-term analyses

1. PDB ingestion and validation — DONE
   - Downloaded `6FD8.pdb` (asymmetric unit) and `6FD8.pdb1` (biological assembly 1)
   - Parsed chains, residues, heteroatoms, and disulfide bonds
   - Confirmed biological assembly is a dimer; chain B requires the REMARK 350
     BIOMT translation before inter-chain distances are meaningful

2. Cysteine/disulfide mapping — DONE (first pass)
   - Identified 14 cysteine SG atoms (7 per chain)
   - Computed SG-SG distances across chains in biological assembly 1
   - Confirmed SSBOND records: A22–A26, A24–B24, B22–B26
   - Flagged Cys82 as a non-bonded cysteine within ~4–5 Å of the disulfide motif
   - Outputs: `analysis/cysteine_pairs*.csv`, `analysis/disulfide_summary.md`

3. DTT state tracking
   - Map `DTT_sh0`, `DTT_sh1`, and `DTT_sh2` to protonation states
   - Track ligand poses, grid scores, and simulation prefixes
   - Relate ligand protonation to nearby Aspartate/Cysteine residues

4. Constant-pH analysis
   - Organize CpHMD runs by pH 6.8, 7.0, 7.2, and 7.4
   - Track titratable ASP/GLU/LYS/TYR residues near the disulfide region
   - Summarize protonation-state populations where available

5. Trajectory analyses
   - RMSD/RMSF
   - Radius of gyration
   - SASA over the disulfide/cysteine region
   - H-bond and salt-bridge analysis
   - Ligand-protein distance and contact analysis
   - PCA and optional MMPBSA where trajectories are available

6. Aggregation propensity
   - Sequence-based aggregation predictors
   - Structure-based exposure and disorder analyses
   - Comparison of WT and cataract-associated variants where data exist

## Expected outputs

- `analysis/cysteine_pairs.csv` — DONE (asymmetric unit)
- `analysis/cysteine_pairs_assembly1.csv` — DONE (biological assembly 1)
- `analysis/disulfide_summary.md` — DONE
- `analysis/dtt_states.csv` — DONE
- `analysis/cphmd_conditions.csv` — DONE
- `analysis/cphmd_runs.csv` — pending trajectory/run metadata
- `analysis/trajectory_metrics.csv` — pending trajectories
- `analysis/figures/*.png`
- `analysis/reports/*.md`
- `analysis/work-orders/*.md` — per-backlog-task analysis work orders

## Reproducibility requirements

Every analysis script should record:

- Input file paths and checksums when practical
- Software versions
- Random seeds if stochastic methods are used
- Exact commands in a `RUN.md` or script header
