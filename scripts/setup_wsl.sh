#!/usr/bin/env bash
set -euo pipefail

if [[ "$(uname -s)" != "Linux" ]]; then
  echo "Run this script inside WSL/Ubuntu, not Windows PowerShell or CMD." >&2
  exit 1
fi

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

echo "Setting up Gamma-S crystallin analysis environment in $REPO_ROOT"

if ! command -v python3 >/dev/null 2>&1; then
  echo "python3 is required. Install Ubuntu packages with sudo after reviewing this script." >&2
  exit 1
fi

sudo apt-get update
sudo apt-get install -y python3 python3-venv python3-pip git curl

python3 -m venv .venv
# shellcheck disable=SC1091
source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

cat <<'EOF'

Python environment setup complete. Activate it with:

  source .venv/bin/activate

Verify with:

  python scripts/check_environment.py

Optional external tools used by the lab workflow include ChimeraX, VMD,
DOCK6, AmberTools/AMBER, cpptraj, and ORCA. Install or load those through
your HPC/module system when needed; this script only prepares the Python
environment.
EOF
