# Project Notes

## Research focus

This project supports computational analysis of human gamma-S crystallin in the context of cataract formation. The primary questions are how disulfide bonding, oxidative stress, DTT-mediated disulfide reduction, constant-pH protonation, and conformational dynamics contribute to crystallin aggregation and lens opacification.

## Primary system

- Protein: human gamma-S crystallin
- UniProt accession: `P22914`
- Gene: `CRYGS`
- Structural model: PDB `6FD8`, disulfide-linked gamma-S crystallin dimer
- Ligand: DTT / dithiothreitol
- Ligand ID: `ZINC895149` / `ZINC000000895149`
- Protonation states used by the lab: `DTT_sh0`, `DTT_sh1`, `DTT_sh2`

## Computational objectives

1. Document the gamma-S crystallin sequence, structure, and disulfide-linked dimer interface.
2. Map cysteine residues and evaluate disulfide geometry in PDB `6FD8`.
3. Track DTT docking poses and protonation states across `DTT_sh0`, `DTT_sh1`, and `DTT_sh2`.
4. Organize MD, CpHMD, umbrella sampling, and QM/MM inputs, outputs, and analysis plans.
5. Evaluate aggregation propensity and cataract-relevant structural transitions.
6. Generate reproducible figures, tables, and summaries for the Miller Lab workflow.

## Environment

The intended development environment is Ubuntu under Windows Subsystem for Linux (WSL). Python dependencies are managed with a local virtual environment created by `scripts/setup_wsl.sh`. AMBER, VMD, Chimera/ChimeraX, DOCK6, and ORCA are external tools used by the lab workflow and may need separate installation or module loading on HPC systems such as Palmetto.

## Data sources

- Gamma Crystallin Drive folder: https://drive.google.com/drive/u/2/folders/1_zrTQYcsZGG1uwqTKsyWTF0jsp5_J2qu
- Miller Research Lab ATSU Drive folder: https://drive.google.com/drive/u/2/folders/0AKydY6LQ7Y04Uk9PVA
- RCSB PDB: `6FD8`
- UniProt: `P22914`
- ZINC: `ZINC895149`

## Reproducibility

Before publishing results, record:

- PDB, UniProt, and ZINC identifiers
- Residue numbering and chain identifiers
- Protonation states and pH conditions
- Software versions and module/environment details
- Commands used to generate each output

## Open questions

- Which gamma-S construct or biological assembly should be treated as the reference for each analysis?
- Which cysteine residues form the relevant disulfide bonds in each simulation state?
- Which DTT protonation state best represents the experimental or physiological condition?
- Which analyses should be prioritized for the next paper/poster milestone?
