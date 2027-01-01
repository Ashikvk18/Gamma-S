# Human Gamma-S Crystallin and Cataract Formation

Computational research repository for human gamma-S crystallin (`CRYGS`, UniProt `P22914`), disulfide-linked dimerization, DTT-mediated disulfide reduction, and cataract-related aggregation.

## Research context

This project is associated with the Miller Lab at A.T. Still University and Dr. Bill Miller's investigation of protein aggregation and disulfide chemistry in cataract formation.

Primary structural model: PDB `6FD8`, the disulfide-linked human gamma-S crystallin dimer. Primary ligand: DTT (`ZINC895149` / `ZINC000000895149`).

Source materials:

- [Gamma Crystallin - Miller Research Lab ATSU](https://drive.google.com/drive/u/2/folders/1_zrTQYcsZGG1uwqTKsyWTF0jsp5_J2qu)
- [Miller Research Lab ATSU - Google Drive](https://drive.google.com/drive/u/2/folders/0AKydY6LQ7Y04Uk9PVA)

## Repository layout

- `docs/project-notes.md` — research objectives, identifiers, and open questions
- `docs/drive-inventory.md` — inventory of the Miller Lab Gamma Crystallin Drive folder
- `docs/gamma-s-101-protocol.md` — summarized Gamma-S 101 computational workflow
- `docs/qm-region.md` — QM/MM region notes
- `docs/meeting-notes.md` — summarized lab meeting notes
- `docs/analysis-plan.md` — planned analyses and expected outputs
- `data/manifest.yaml` — structures, ligands, protonation states, and simulation metadata
- `data/ligands/dtt_states.yaml` — DTT protonation-state properties from the lab sheet
- `requirements.txt` — Python packages for sequence, structure, and analysis work
- `scripts/setup_wsl.sh` — Ubuntu/WSL setup script
- `scripts/check_environment.py` — verifies Python and optional external tools
- `scripts/fetch_pdb.py` — downloads PDB structures from RCSB
- `scripts/cysteine_disulfide_scan.py` — scans PDB files for cysteine SG pairs
- `scripts/generate_research_backlog.py` — generates the research backlog markdown files
- `scripts/build_showcase_site.py` — builds the static task-card site
- `analysis/` — generated analysis outputs
- `site/` — static showcase website

## Environment setup

The recommended environment is Ubuntu running under WSL. From an Ubuntu shell inside WSL, at the repository root:

```bash
bash scripts/setup_wsl.sh
source .venv/bin/activate
python scripts/check_environment.py
```

For better Linux filesystem performance, clone the repository into the WSL home directory rather than working directly from `/mnt/c`.

## Key identifiers

- Protein: human gamma-S crystallin
- UniProt: `P22914`
- Gene: `CRYGS`
- Structure: `6FD8`
- Ligand: DTT / dithiothreitol
- Ligand database ID: `ZINC895149`
- Protonation states used by the lab: `DTT_sh0`, `DTT_sh1`, `DTT_sh2`

## Planned analyses

- Map cysteine residues and evaluate disulfide bonding geometry
- Track DTT protonation states and docking poses
- Reproduce or document MD, CpHMD, umbrella sampling, and QM/MM workflows
- Analyze RMSD/RMSF, distances, H-bonds, SASA, PCA, MMPBSA, and Aspartate transitions
- Assess aggregation-prone regions and produce reproducible figures

## Status

Reframed from gamma-D to gamma-S crystallin based on the Miller Lab Gamma Crystallin Drive folder. Documentation and environment scaffold are in progress.
