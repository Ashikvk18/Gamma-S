# Analysis work order: 212-enumerate-aspartate-183-192-194-196-protonation-microstates

- Source task: `212-enumerate-aspartate-183-192-194-196-protonation-microstates.md`
- Category: qm_mm
- Owner: Ashik Dey Rupak
- Priority: high
- Backlog status: todo

## Objective

Complete the QM/MM task: Enumerate Aspartate 183/192/194/196 protonation microstates.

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
