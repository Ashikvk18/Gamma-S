#!/usr/bin/env python3
"""Verify the Gamma-S crystallin analysis environment."""

from __future__ import annotations

import importlib
import shutil
import sys

REQUIRED_MODULES = [
    "Bio",
    "MDAnalysis",
    "numpy",
    "pandas",
    "matplotlib",
    "seaborn",
    "scipy",
    "Bio",
    "py3Dmol",
    "requests",
    "yaml",
]

OPTIONAL_COMMANDS = [
    "obabel",
    "cpptraj",
    "sander",
    "pmemd",
    "pmemd.cuda",
    "vmd",
    "chimera",
    "chimeraX",
    "dock6",
    "orca",
]


def main() -> int:
    failures = []

    for module in REQUIRED_MODULES:
        try:
            importlib.import_module(module)
        except Exception as exc:  # noqa: BLE001 - report any import failure
            failures.append(f"module {module}: {exc}")

    print("Python modules:")
    for module in REQUIRED_MODULES:
        try:
            importlib.import_module(module)
            print(f"  ok   {module}")
        except Exception as exc:  # noqa: BLE001
            print(f"  FAIL {module}: {exc}")

    print("\nOptional external tools:")
    for command in OPTIONAL_COMMANDS:
        path = shutil.which(command)
        print(f"  {'ok  ' if path else 'miss'} {command}: {path or 'not found'}")

    if failures:
        print("\nEnvironment check failed:", file=sys.stderr)
        for failure in failures:
            print(f"  {failure}", file=sys.stderr)
        return 1

    print("\nCore Python environment is ready.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
