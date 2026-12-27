# Human Gamma-D Crystallin and Cataract Formation

Computational research repository for analyzing human gamma-D crystallin aggregation, disulfide bond formation, and cataract-related structural changes.

## Research context

This project is associated with the Miller Lab at A.T. Still University and Dr. Bill Miller's 2025 investigation of protein aggregation and disulfide chemistry in cataract formation.

Source materials: [Miller Research Lab ATSU - Google Drive](https://drive.google.com/drive/u/2/folders/0AKydY6LQ7Y04Uk9PVA)

## Repository layout

- `docs/project-notes.md` — research objectives, data sources, and open questions
- `requirements.txt` — Python packages for sequence, structure, and aggregation analysis
- `scripts/setup_wsl.sh` — Ubuntu/WSL setup script for the analysis environment

## Environment setup

The recommended environment is Ubuntu running under WSL. From an Ubuntu shell inside WSL:

```bash
cd "/mnt/c/Users/ashik/Desktop/Gamma D"
bash scripts/setup_wsl.sh
source .venv/bin/activate
python -c "import Bio, MDAnalysis, numpy, pandas; print('environment ok')"
```

For better Linux filesystem performance, the repository can also be cloned into the WSL home directory and the same commands can be run there.

## Planned analyses

- Retrieve and annotate human gamma-D crystallin sequence and structure data
- Map cysteine residues and evaluate disulfide bonding potential
- Compare wild-type and cataract-associated variants
- Assess aggregation-prone regions
- Produce reproducible figures and analysis summaries

## Status

Initial documentation and environment scaffold.
