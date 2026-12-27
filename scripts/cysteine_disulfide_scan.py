#!/usr/bin/env python3
"""Scan a PDB file for cysteine SG pairs and candidate disulfide distances."""

from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path

from Bio.PDB import PDBParser


def sg_atoms(pdb_path: Path):
    parser = PDBParser(QUIET=True)
    structure = parser.get_structure(pdb_path.stem, str(pdb_path))
    atoms = []
    for model in structure:
        for chain in model:
            for residue in chain:
                if residue.resname != "CYS":
                    continue
                if "SG" not in residue:
                    continue
                atom = residue["SG"]
                atoms.append(
                    {
                        "chain": chain.id,
                        "resseq": residue.id[1],
                        "icode": residue.id[2].strip(),
                        "resname": residue.resname,
                        "atom": atom,
                        "coord": atom.coord,
                    }
                )
    return atoms


def distance(a, b) -> float:
    return float(math.dist(a, b))


def main() -> int:
    parser = argparse.ArgumentParser(description="Scan cysteine SG pairs in a PDB file.")
    parser.add_argument("pdb", type=Path, help="Input PDB file")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("analysis/cysteine_pairs.csv"),
        help="Output CSV path",
    )
    parser.add_argument(
        "--max-distance",
        type=float,
        default=10.0,
        help="Maximum SG-SG distance to report in Angstroms",
    )
    args = parser.parse_args()

    atoms = sg_atoms(args.pdb)
    rows = []
    for i, left in enumerate(atoms):
        for right in atoms[i + 1 :]:
            dist = distance(left["coord"], right["coord"])
            if dist <= args.max_distance:
                rows.append(
                    {
                        "chain_i": left["chain"],
                        "resseq_i": left["resseq"],
                        "icode_i": left["icode"],
                        "chain_j": right["chain"],
                        "resseq_j": right["resseq"],
                        "icode_j": right["icode"],
                        "distance_angstrom": f"{dist:.3f}",
                    }
                )

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "chain_i",
                "resseq_i",
                "icode_i",
                "chain_j",
                "resseq_j",
                "icode_j",
                "distance_angstrom",
            ],
        )
        writer.writeheader()
        writer.writerows(rows)

    print(f"Found {len(atoms)} cysteine SG atoms and {len(rows)} pairs <= {args.max_distance} A")
    print(f"Wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
