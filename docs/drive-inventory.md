# Gamma Crystallin Drive Inventory

Source folder: https://drive.google.com/drive/u/2/folders/1_zrTQYcsZGG1uwqTKsyWTF0jsp5_J2qu

## Top-level folders

- `Intro_To_Python_or_Bash` — introductory programming materials
- `Literature` — papers, literature trackers, and review documents
- `MemberFolders` — per-member folders for Ashik, Dagmawit, Kaiden, and Suhani
- `Old` — archived materials
- `pdbs` — PDB structures and conversion utilities
- `Pictures` — figures/images
- `Presentations` — presentation materials; appeared empty during inspection
- `Protocols` — lab protocols, including `Gamma-S 101`
- `QM!` — quantum mechanics / QM-MM region notes
- `Scripts` — docking, tleap, and workflow scripts
- `Videos` — video materials

## Top-level Google files

- `DTT Mechanism` — Google Doc; text export appeared empty
- `Fall 26 GammaS Meeting Minutes` — Google Doc with lab progress and plans
- `GammaS results` — Google Sheet tracking simulations and ligand results
- `Spring 26 Gamma Crystallin` — Google Doc with semester meeting notes
- `Untitled document` — Google Doc; text export appeared empty

## Literature folder

Contains gamma-crystallin aggregation papers, QM/MM references, scaffold-based drug discovery papers, `Lit_Review_Master_Doc`, `Literature_Review_Tracker`, and `GammaS QM/MM research`.

Notable items include:

- Das et al. 2011 gamma-crystallin aggregation/domain-swapping paper
- Thorn et al. gamma-S crystallin disulfide dimer/cataract work
- QM/MM molecular crystal and protein redox references
- 3D-Scaffold and DeepScaffold drug-discovery papers

## pdbs folder

- `6fd8.pdb`
- `6fd8_cph.pdb`
- `6fd8_cph_residues_changed.txt`
- `pdb_to_cph_conversion.py`

The conversion script renames selected ASP/GLU residues for AMBER constant-pH MD. The change log records ASP->AS4 and GLU->GL4 edits on chains A and B.

## Scripts folder

- `docking/dock6`
- `docking/dtt_sh0`, `dtt_sh1`, `dtt_sh2`
- `docking/docking_dtt_sh{0,1,2}.sh`
- `docking/docking_dtt_sh{0,1,2}_cph.sh`
- `tleap/leap_apo*.in`, `leap_sh{0,1,2}*.in`

## GammaS results sheet

Tabs observed:

- `APO Simulations`
- `APO simulation`
- `DTT`
- `Umbrella Sampling`
- `QM/MM`
- `ZINC ligands`
- `Scaffold denovo`

The `DTT` tab tracks constant-protonation and constant-pH MD runs for `DTT_sh0`, `DTT_sh1`, and `DTT_sh2`, including docking scores, simulation volumes, concentrations, and Palmetto run metadata. The `ZINC ligands` tab contains ranked `gammaS_dualS` docking scores.

## QM folder

`QM!/QM_Region` documents a QM/MM partition with 38 QM atoms treated by ORCA, 659 mobile MM atoms, and 32,317 fixed MM/solvent atoms. Atoms of interest include `DTT-S2`, `DTT-H10`, `Asp22-OD2`, `Cys21-SG`, and `Cys195-SG`.
