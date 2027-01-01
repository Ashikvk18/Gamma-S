# Analysis work order: 213-run-relaxed-scans-for-s-s-formation-breaking-coordinates

- Source task: `213-run-relaxed-scans-for-s-s-formation-breaking-coordinates.md`
- Category: qm_mm
- Owner: Kaiden Zaborowski
- Priority: high
- Backlog status: todo

## Objective

Complete the QM/MM task: Run relaxed scans for S-S formation/breaking coordinates.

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
