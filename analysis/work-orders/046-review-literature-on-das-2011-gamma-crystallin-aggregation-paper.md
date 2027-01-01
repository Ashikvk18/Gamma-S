# Analysis work order: 046-review-literature-on-das-2011-gamma-crystallin-aggregation-paper

- Source task: `046-review-literature-on-das-2011-gamma-crystallin-aggregation-paper.md`
- Category: literature
- Owner: Suhani Patel
- Priority: medium
- Backlog status: todo

## Objective

Find, summarize, and connect Das 2011 gamma-crystallin aggregation paper to the gamma-S crystallin/DTT cataract project.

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
