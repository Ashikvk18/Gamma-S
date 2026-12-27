# Gamma-S 101 Protocol Summary

Source: `Protocols/Gamma-S 101` Google Doc in the Miller Lab Gamma Crystallin Drive folder.

## Goal

Computationally investigate disulfide-linked human gamma-S crystallin and DTT-mediated disulfide reduction as a model for cataract-associated aggregation.

## Systems

- Protein: PDB `6FD8`, human gamma-S crystallin dimer
- Ligand: DTT from ZINC (`ZINC895149` / `ZINC000000895149`)
- Ligand protonation states: `DTT_sh0`, `DTT_sh1`, `DTT_sh2`

## Workflow

1. Obtain `6FD8.pdb` from RCSB and `dtt.sdf` from ZINC20.
2. Prepare the protein in Chimera/ChimeraX:
   - Dock Prep
   - Add hydrogens
   - Add charges
   - Save charged PDB
   - Remove hydrogens for receptor/DMS generation
3. Prepare DTT protonation states:
   - Generate 3D coordinates with Open Babel
   - Use Avogadro2 to remove thiol hydrogens for `sh1` and `sh0`
   - Convert ligands to MOL2 with GAFF atom typing
4. Generate receptor surface, sphere, and grid files for DOCK6.
5. Dock DTT protonation states and rank poses.
6. Build solvated protein-ligand systems with `tleap`.
7. Run simulation types used by the lab:
   - Constant protonation MD
   - Constant pH MD / CpHMD
   - Umbrella sampling / steered MD
   - QM/MM
8. Analyze trajectories with cpptraj, MDAnalysis, and project-specific tools.

## Notes

- The protocol emphasizes working in scratch storage rather than the home directory.
- CpHMD residue renaming is handled by `pdb_to_cph_conversion.py` for selected ASP/GLU residues.
- The `GammaS results` sheet tracks run ownership, progress, simulation volume, concentrations, and output prefixes.
