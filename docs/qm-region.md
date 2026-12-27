# QM Region Notes

Source: `QM!/QM_Region` Google Doc in the Miller Lab Gamma Crystallin Drive folder.

## Region partition

- Blue/MM region: molecular-mechanics region
- Orange/QM region: quantum-mechanics region treated electronically via ORCA

| Region | Treatment | Atom count |
|---|---|---:|
| QM atoms | ORCA QM region | 38 |
| Mobile MM atoms | Allowed to move during minimization | 659 |
| Fixed MM atoms | Held fixed, including solvent | 32,317 |

## Atoms of interest

The notes identify atoms relevant to the first steps of the mechanism:

- `DTT-S2`
- `DTT-H10`
- `Asp22-OD2`
- `Cys21-SG`
- `Cys195-SG`

## Electrostatic environment readout

The document reports reading 32,972 MM point charges with a sum of `+2.000000 e`, and lists electric-field magnitudes and nearest MM charge distances for the atoms above.

## Follow-up questions

- Confirm the exact QM/MM boundary atoms and link-atom treatment.
- Verify which protonation state each QM/MM run represents.
- Map the QM region back to PDB `6FD8` chain/residue numbering.
- Document ORCA input, embedding model, and MM point-charge handling.
