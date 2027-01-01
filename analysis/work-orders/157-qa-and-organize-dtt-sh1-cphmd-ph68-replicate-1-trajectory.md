# Analysis work order: 157-qa-and-organize-dtt-sh1-cphmd-ph68-replicate-1-trajectory

- Source task: `157-qa-and-organize-dtt-sh1-cphmd-ph68-replicate-1-trajectory.md`
- Category: md_cphmd_umbrella
- Owner: Kaiden Zaborowski
- Priority: medium
- Backlog status: todo

## Objective

Validate file completeness, naming, and metadata for dtt_sh1 cphmd_ph68 replicate 1.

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
