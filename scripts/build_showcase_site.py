#!/usr/bin/env python3
"""Build static task-card pages for the Gamma-S showcase site."""

from __future__ import annotations

import argparse
import html
import re
from collections import defaultdict
from pathlib import Path

CATEGORY_LABELS = {
    "literature": "Literature",
    "sequence_structure": "Sequence & structure",
    "ligand_docking": "Ligand & docking",
    "md_cphmd_umbrella": "MD / CpHMD / umbrella",
    "qm_mm": "QM/MM",
    "analysis_visualization": "Analysis & visualization",
    "reproducibility_docs": "Reproducibility & docs",
}


def esc(value: str) -> str:
    return html.escape(value or "", quote=True)


def parse_task(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    title_match = re.search(r"^#\s+(\d+):\s+(.+)$", text, re.M)
    task_id = title_match.group(1) if title_match else path.stem.split("-")[0]
    title = title_match.group(2).strip() if title_match else path.stem

    def field(name: str) -> str:
        match = re.search(rf"^- {name}:\s*(.+)$", text, re.M)
        return match.group(1).strip() if match else ""

    objective_match = re.search(r"## Objective\s*\n(.*?)\n## Acceptance criteria", text, re.S)
    criteria_match = re.search(r"## Acceptance criteria\s*\n(.*)$", text, re.S)
    objective = objective_match.group(1).strip() if objective_match else ""
    criteria = []
    if criteria_match:
        criteria = [line[2:].strip() for line in criteria_match.group(1).splitlines() if line.startswith("- ")]

    return {
        "id": task_id,
        "slug": path.stem,
        "title": title,
        "category": field("Category"),
        "owner": field("Owner"),
        "priority": field("Priority"),
        "status": field("Status"),
        "objective": objective,
        "criteria": criteria,
    }


def task_page(task: dict[str, str]) -> str:
    category = CATEGORY_LABELS.get(task["category"], task["category"] or "General")
    criteria = "".join(f"<li>{esc(item)}</li>" for item in task["criteria"])
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{esc(task['id'])}: {esc(task['title'])}</title>
  <link rel="stylesheet" href="../styles.css" />
</head>
<body>
  <header class="site-header"><div class="wrap header-inner">
    <a class="brand" href="../index.html">γS·Cataract</a>
    <nav class="site-nav"><a href="index.html">All tasks</a><a href="../index.html">Home</a></nav>
  </div></header>
  <main class="section"><div class="wrap">
    <p><a href="index.html">← Back to task index</a></p>
    <article class="card" style="max-width: 900px;">
      <span class="tag">{esc(category)}</span>
      <h1 style="font-size: 2rem; margin: 0.4rem 0 0.8rem;">{esc(task['id'])}: {esc(task['title'])}</h1>
      <div class="table-wrap" style="margin-bottom: 1rem;">
        <table>
          <tbody>
            <tr><th>Owner</th><td>{esc(task['owner'])}</td></tr>
            <tr><th>Priority</th><td>{esc(task['priority'])}</td></tr>
            <tr><th>Status</th><td>{esc(task['status'])}</td></tr>
            <tr><th>Category</th><td>{esc(category)}</td></tr>
          </tbody>
        </table>
      </div>
      <h2>Objective</h2>
      <p>{esc(task['objective'])}</p>
      <h2>Acceptance criteria</h2>
      <ul>{criteria or '<li>Document the result and link any output files.</li>'}</ul>
    </article>
  </div></main>
  <footer class="site-footer"><div class="wrap"><p>Generated showcase card for the Gamma-S crystallin repository.</p></div></footer>
</body>
</html>
"""


def index_page(tasks: list[dict[str, str]]) -> str:
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for task in tasks:
        grouped[task["category"]].append(task)

    sections = []
    for category in sorted(grouped, key=lambda c: CATEGORY_LABELS.get(c, c)):
        label = CATEGORY_LABELS.get(category, category)
        cards = []
        for task in grouped[category]:
            cards.append(f"""
      <a class="resource-card task-card" href="task-{task['id']}.html" data-category="{esc(category)}" data-search="{esc((task['title'] + ' ' + task['owner'] + ' ' + task['objective']).lower())}">
        <span class="tag">{esc(label)}</span>
        <h3>{esc(task['id'])}: {esc(task['title'])}</h3>
        <p>{esc(task['owner'])} · {esc(task['priority'])} priority</p>
      </a>""")
        sections.append(f"""
    <section>
      <h2>{esc(label)} <span class="muted">({len(grouped[category])})</span></h2>
      <div class="card-grid">{''.join(cards)}</div>
    </section>""")

    script_js = """
    const cards = Array.from(document.querySelectorAll('.task-card'));
    const search = document.getElementById('search');
    const category = document.getElementById('category');
    const categories = [...new Set(cards.map(c => c.dataset.category))];
    categories.forEach(c => {
      const opt = document.createElement('option');
      opt.value = c; opt.textContent = c.replaceAll('_', ' ');
      category.appendChild(opt);
    });
    function apply() {
      const q = search.value.trim().toLowerCase();
      const cat = category.value;
      cards.forEach(card => {
        const okText = !q || card.dataset.search.includes(q);
        const okCat = !cat || card.dataset.category === cat;
        card.style.display = okText && okCat ? '' : 'none';
      });
      document.querySelectorAll('#results section').forEach(section => {
        const visible = section.querySelectorAll('.task-card:not([style*="none"])').length;
        section.style.display = visible ? '' : 'none';
      });
    }
    search.addEventListener('input', apply);
    category.addEventListener('change', apply);
  """

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Research task cards · Gamma-S Crystallin</title>
  <link rel="stylesheet" href="../styles.css" />
  <style>
    .task-card {{ display: block; color: inherit; }}
    .task-card:hover {{ text-decoration: none; border-color: var(--accent); }}
    .muted {{ color: var(--muted); font-size: 1rem; }}
    .controls {{ display: flex; gap: 0.75rem; flex-wrap: wrap; margin: 1rem 0 1.5rem; }}
    input, select {{ background: rgba(0,0,0,0.25); color: var(--text); border: 1px solid var(--line); border-radius: 12px; padding: 0.7rem 0.9rem; font: inherit; }}
    input {{ flex: 1; min-width: 220px; }}
  </style>
</head>
<body>
  <header class="site-header"><div class="wrap header-inner">
    <a class="brand" href="../index.html">γS·Cataract</a>
    <nav class="site-nav"><a href="../index.html">Home</a></nav>
  </div></header>
  <main class="section"><div class="wrap">
    <h1>Research task cards</h1>
    <p class="section-note">{len(tasks)} granular backlog cards generated from <code>docs/research-backlog/</code>.</p>
    <div class="controls">
      <input id="search" type="search" placeholder="Search tasks, owners, or objectives…" />
      <select id="category"><option value="">All categories</option></select>
    </div>
    <div id="results">{''.join(sections)}</div>
  </div></main>
  <footer class="site-footer"><div class="wrap"><p>Generated showcase index for the Gamma-S crystallin repository.</p></div></footer>
  <script>{script_js}</script>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Build static showcase task cards.")
    parser.add_argument("--backlog", type=Path, default=Path("docs/research-backlog"))
    parser.add_argument("--output", type=Path, default=Path("site/generated"))
    args = parser.parse_args()

    args.output.mkdir(parents=True, exist_ok=True)
    tasks = [parse_task(path) for path in sorted(args.backlog.glob("*.md"))]
    for task in tasks:
        (args.output / f"task-{task['id']}.html").write_text(task_page(task), encoding="utf-8")
    (args.output / "index.html").write_text(index_page(tasks), encoding="utf-8")
    print(f"Wrote {len(tasks)} task cards and index to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
