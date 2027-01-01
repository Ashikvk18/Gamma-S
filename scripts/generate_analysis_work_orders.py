#!/usr/bin/env python3
"""Generate per-task analysis work orders from the research backlog."""

from __future__ import annotations

import re
from pathlib import Path

BACKLOG_DIR = Path("docs/research-backlog")
OUTPUT_DIR = Path("analysis/work-orders")

FIELD_RE = re.compile(r"^- (Category|Owner|Priority|Status):\s*(.+)$", re.MULTILINE)


def parse_task(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    title = text.splitlines()[0].lstrip("# ").strip() if text else path.stem
    fields = dict(FIELD_RE.findall(text))
    objective = ""
    m = re.search(r"## Objective\n\n(.+?)(?:\n\n|\Z)", text, flags=re.DOTALL)
    if m:
        objective = " ".join(m.group(1).split())
    criteria = re.findall(r"^- (.+)$", text.split("## Acceptance criteria")[-1], flags=re.MULTILINE) if "## Acceptance criteria" in text else []
    return {
        "file": path.name,
        "stem": path.stem,
        "title": title,
        "category": fields.get("Category", "general"),
        "owner": fields.get("Owner", "unassigned"),
        "priority": fields.get("Priority", "medium"),
        "status": fields.get("Status", "todo"),
        "objective": objective,
        "criteria": criteria,
    }


def render(task: dict[str, str]) -> str:
    lines = [
        f"# Analysis work order: {task['stem']}",
        "",
        f"- Source task: `{task['file']}`",
        f"- Category: {task['category']}",
        f"- Owner: {task['owner']}",
        f"- Priority: {task['priority']}",
        f"- Backlog status: {task['status']}",
        "",
        "## Objective",
        "",
        task["objective"] or task["title"],
        "",
        "## Inputs",
        "",
        "- `data/raw/6FD8.pdb1` — biological assembly 1 of PDB 6FD8",
        "- `data/manifest.yaml` — project identifiers and conditions",
        "- `data/ligands/dtt_states.yaml` — DTT protonation-state metadata",
        "- `analysis/disulfide_summary.md` — confirmed cysteine/disulfide results",
        "- `analysis/cysteine_pairs_assembly1.csv` — SG–SG distance table",
        "",
        "## Expected outputs",
        "",
        "- A small summary or table under `analysis/reports/` or `analysis/`",
        "- Updated status note on the source backlog task when complete",
        "- Reproducible command or script reference in this work order's notes",
        "",
        "## Suggested commands",
        "",
        "```bash",
        "python scripts/check_environment.py",
        "python scripts/cysteine_disulfide_scan.py data/raw/6FD8.pdb1 \\",
        "    --output analysis/cysteine_pairs_assembly1.csv --max-distance 10",
        "```",
        "",
        "## Acceptance criteria",
        "",
    ]
    for criterion in task["criteria"]:
        lines.append(f"- {criterion}")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    tasks = sorted(BACKLOG_DIR.glob("*.md"))
    for path in tasks:
        task = parse_task(path)
        out = OUTPUT_DIR / f"{task['stem']}.md"
        out.write_text(render(task), encoding="utf-8")
    print(f"Wrote {len(tasks)} work orders to {OUTPUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
