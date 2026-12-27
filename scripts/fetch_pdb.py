#!/usr/bin/env python3
"""Download PDB structures from RCSB."""

from __future__ import annotations

import argparse
import urllib.request
from pathlib import Path

RCSB_URL = "https://files.rcsb.org/download/{pdb_id}.pdb"


def main() -> int:
    parser = argparse.ArgumentParser(description="Download a PDB file from RCSB.")
    parser.add_argument("pdb_id", nargs="?", default="6FD8", help="PDB ID, e.g. 6FD8")
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Output path; defaults to data/raw/<PDB_ID>.pdb",
    )
    args = parser.parse_args()

    pdb_id = args.pdb_id.upper()
    output = args.output or Path("data/raw") / f"{pdb_id}.pdb"
    output.parent.mkdir(parents=True, exist_ok=True)

    url = RCSB_URL.format(pdb_id=pdb_id)
    print(f"Downloading {url}")
    urllib.request.urlretrieve(url, output)
    print(f"Wrote {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
