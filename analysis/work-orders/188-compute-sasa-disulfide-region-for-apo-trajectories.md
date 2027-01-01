# Analysis work order: 188-compute-sasa-disulfide-region-for-apo-trajectories

- Source task: `188-compute-sasa-disulfide-region-for-apo-trajectories.md`
- Category: md_cphmd_umbrella
- Owner: Ashik Dey Rupak
- Priority: medium
- Backlog status: todo

## Objective

Calculate and summarize sasa_disulfide_region across available apo trajectories.

## Inputs

- `data/raw/6FD8.pdb1` — biological assembly 1 of PDB 6FD8
- `data/manifest.yaml` — project identifiers and conditions
- `data/ligands/dtt_states.yaml` — DTT protonation-state metadata
- `analysis/disulfide_summary.md` — confirmed cysteine/disulfide results
- `analysis/cysteine_pairs_assembly1.csv` — SG–SG distance table

## Expected outputs

- A small summary or table under `analysis/reports/` or `analysis/`
- Updated status note on the source backlog task when complete
- Reproducible command or script reference in this work order's notes

## Suggested commands

```bash
python scripts/check_environment.py
python scripts/cysteine_disulfide_scan.py data/raw/6FD8.pdb1 \
    --output analysis/cysteine_pairs_assembly1.csv --max-distance 10
```

## Acceptance criteria

- Document the result and link any output files.
