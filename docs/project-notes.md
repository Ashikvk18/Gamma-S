# Project Notes

## Research focus

This project supports computational analysis of human gamma-D crystallin in the context of cataract formation. The primary questions are how protein structure, cysteine chemistry, disulfide bonding, and aggregation propensity may contribute to lens opacification.

## Computational objectives

1. Identify and document the human gamma-D crystallin sequence and relevant structural models.
2. Map cysteine residues and evaluate potential disulfide bond formation.
3. Compare wild-type and cataract-associated variants where sequence or structural data are available.
4. Assess aggregation-prone regions using sequence and structure-based methods.
5. Generate reproducible figures and summaries for the Miller Lab research workflow.

## Environment

The intended development environment is Ubuntu under Windows Subsystem for Linux (WSL). Python dependencies are managed with a local virtual environment created by `scripts/setup_wsl.sh`.

## Data sources

- Miller Research Lab materials: https://drive.google.com/drive/u/2/folders/0AKydY6LQ7Y04Uk9PVA
- Public protein sequence and structure databases such as UniProt, RCSB PDB, and AlphaFold DB should be used after confirming exact identifiers.

## Reproducibility

Before publishing results, record:

- UniProt or RefSeq accession numbers
- PDB or AlphaFold model identifiers
- Variant identifiers and residue numbering
- Software versions from `requirements.txt`
- Commands used to generate each output

## Open questions

- Which gamma-D crystallin construct or transcript should be treated as the reference?
- Which cataract-associated variants or post-translational modifications are in scope?
- Is the goal primarily sequence analysis, structural modeling, molecular dynamics, or integration with experimental data?
