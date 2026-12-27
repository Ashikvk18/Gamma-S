# Analysis Plan

## Near-term analyses

1. PDB ingestion and validation
   - Download `6FD8.pdb`
   - Parse chains, residues, heteroatoms, and disulfide bonds
   - Confirm biological assembly and residue numbering

2. Cysteine/disulfide mapping
   - Identify all cysteine SG atoms
   - Compute SG-SG distances across chains
   - Flag candidate disulfide bonds and non-bonded close contacts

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

- `analysis/cysteine_pairs.csv`
- `analysis/disulfide_summary.md`
- `analysis/dtt_states.csv`
- `analysis/cphmd_runs.csv`
- `analysis/trajectory_metrics.csv`
- `analysis/figures/*.png`
- `analysis/reports/*.md`

## Reproducibility requirements

Every analysis script should record:

- Input file paths and checksums when practical
- Software versions
- Random seeds if stochastic methods are used
- Exact commands in a `RUN.md` or script header
