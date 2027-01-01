# Docking inputs

DOCK6 templates for the three DTT protonation states. Requires receptor
surface/sphere/grid files (`grid.nrg`, `grid_score.in`, `params.din`) built
from PDB 6FD8 following `docs/gamma-s-101-protocol.md`.

Ligand MOL2 files come from `Scripts/docking/dtt_sh{0,1,2}` in the lab
Drive folder; regenerate locally with Open Babel + GAFF typing if absent.

Run order matches the lab convention: dock all three states, rank by grid
score, cluster poses, then pass top poses to `simulations/systems/*/leap.in`.
