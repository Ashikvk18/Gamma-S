#!/usr/bin/env python3
"""Generate the gamma-S/DTT simulation job matrix.

Matrix: 4 systems x 5 conditions x 3 replicates x 5 segments = 300 jobs.
Each job is a 200 ns segment; five segments make a 1000 ns job set,
matching the 1000 ns DTT runs tracked in the lab results sheet.
"""

from __future__ import annotations

import csv
from pathlib import Path

OUT_DIR = Path("simulations/jobs")

SYSTEMS = ["apo", "dtt_sh0", "dtt_sh1", "dtt_sh2"]
CONDITIONS = {
    "md": {"type": "constant_protonation_md", "ph": None},
    "cphmd_ph68": {"type": "constant_ph_md", "ph": 6.8},
    "cphmd_ph70": {"type": "constant_ph_md", "ph": 7.0},
    "cphmd_ph72": {"type": "constant_ph_md", "ph": 7.2},
    "cphmd_ph74": {"type": "constant_ph_md", "ph": 7.4},
}
REPLICATES = ["rep1", "rep2", "rep3"]
SEGMENTS = [1, 2, 3, 4, 5]
SEGMENT_LENGTH_NS = 200


def render(job_id: int, system: str, cond: str, rep: str, seg: int) -> str:
    c = CONDITIONS[cond]
    ph = c["ph"] if c["ph"] is not None else "n/a"
    out_prefix = f"runs/{system}/{cond}/{rep}/seg{seg}"
    return f"""job_id: job-{job_id:03d}
system: {system}
condition: {cond}
condition_type: {c['type']}
ph: {ph}
replicate: {rep}
segment: {seg}
segment_length_ns: {SEGMENT_LENGTH_NS}
engine: amber/openmm
structure: data/raw/6FD8.pdb1
system_input: simulations/systems/{system}/system.yaml
leap_input: simulations/systems/{system}/leap.in
output_prefix: {out_prefix}
status: configured
notes: >
  200 ns segment; concatenate seg1-seg5 for the full 1000 ns job set.
  CpHMD conditions require the AS4/GL4-renamed PDB before tleap.
"""


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rows = []
    n = 0
    for system in SYSTEMS:
        for cond in CONDITIONS:
            for rep in REPLICATES:
                for seg in SEGMENTS:
                    n += 1
                    job_id = f"job-{n:03d}"
                    name = f"{job_id}-{system}-{cond}-{rep}-seg{seg}"
                    (OUT_DIR / f"{name}.yaml").write_text(
                        render(n, system, cond, rep, seg), encoding="utf-8"
                    )
                    rows.append([job_id, system, cond, CONDITIONS[cond]["type"],
                                 CONDITIONS[cond]["ph"] or "", rep, seg,
                                 SEGMENT_LENGTH_NS, f"{name}.yaml", "configured"])
    with open(OUT_DIR / "index.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["job_id", "system", "condition", "condition_type", "ph",
                    "replicate", "segment", "segment_length_ns", "file", "status"])
        w.writerows(rows)
    print(f"Wrote {n} job specs to {OUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
