# Analysis work order: 045-review-literature-on-thorn-2019-gamma-s-disulfide-dimer-paper

- Source task: `045-review-literature-on-thorn-2019-gamma-s-disulfide-dimer-paper.md`
- Category: literature
- Owner: Kaiden Zaborowski
- Priority: medium
- Backlog status: todo

## Objective

Find, summarize, and connect Thorn 2019 gamma-S disulfide dimer paper to the gamma-S crystallin/DTT cataract project.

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

- Record citation metadata
- Summarize methods and key findings
- State relevance to gamma-S, DTT, or cataract aggregation
- Add notes to the literature tracker
