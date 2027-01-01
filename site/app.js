(() => {
  const data = window.SITE_DATA || {};
  const esc = (value) => String(value ?? "").replace(/[&<>"']/g, (ch) => ({
    "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
  }[ch]));

  const setHTML = (id, html) => {
    const el = document.getElementById(id);
    if (el) el.innerHTML = html;
  };

  setHTML("hero-badges", (data.badges || []).map((b) => `<span class="badge">${esc(b)}</span>`).join(""));

  setHTML("stat-grid", (data.stats || []).map(([value, label]) => `
    <div class="stat"><div class="value">${esc(value)}</div><div class="label">${esc(label)}</div></div>
  `).join(""));

  setHTML("pipeline", (data.workflow || []).map(([title, desc], i) => `
    <div class="pipeline-step"><div class="num">${i + 1}</div><div><strong>${esc(title)}</strong><span>${esc(desc)}</span></div></div>
  `).join(""));

  setHTML("overview-cards", [
    ["Structural model", "PDB 6FD8 disulfide-linked gamma-S crystallin dimer."],
    ["Ligand focus", "DTT protonation states DTT_sh0, DTT_sh1, and DTT_sh2."],
    ["Simulation scope", "MD, CpHMD pH 6.8/7.0/7.4, umbrella sampling, and QM/MM."],
    ["Analysis scope", "RMSD/RMSF, SASA, H-bonds, PCA, MMPBSA, distances, and aggregation propensity."],
  ].map(([title, text]) => `<article class="card"><span class="tag">Focus</span><h3>${esc(title)}</h3><p>${esc(text)}</p></article>`).join(""));

  setHTML("identifier-table", `
    <thead><tr><th>Item</th><th>Value</th></tr></thead>
    <tbody>${(data.identifiers || []).map(([k, v]) => `<tr><td>${esc(k)}</td><td>${esc(v)}</td></tr>`).join("")}</tbody>
  `);

  const ar = data.analysisResults || {};
  setHTML("analysis-note", ar.structureFile
    ? `Scan of ${esc(ar.structureFile)} (${esc(ar.assembly || "biological assembly")}): ${esc(ar.cysteineSGAtoms)} cysteine SG atoms, ${esc(ar.candidatePairs)} SG–SG pairs ≤ 10 Å.`
    : "");
  setHTML("disulfide-table", `
    <thead><tr><th>Pair</th><th>Type</th><th>SG–SG distance</th><th>Evidence</th></tr></thead>
    <tbody>${(ar.confirmedDisulfides || []).map(([pair, type, dist, ev]) => `<tr><td><strong>${esc(pair)}</strong></td><td>${esc(type)}</td><td>${esc(dist)}</td><td>${esc(ev)}</td></tr>`).join("")}</tbody>
  `);
  setHTML("contact-table", `
    <thead><tr><th>Pair</th><th>SG–SG distance</th></tr></thead>
    <tbody>${(ar.notableContacts || []).map(([pair, dist]) => `<tr><td>${esc(pair)}</td><td>${esc(dist)}</td></tr>`).join("")}</tbody>
  `);
  setHTML("analysis-notes", (ar.notes || []).map((n, i) => `
    <article class="card"><span class="tag">Note ${i + 1}</span><p>${esc(n)}</p></article>
  `).join(""));

  setHTML("workflow-list", (data.workflow || []).map(([title, desc]) => `
    <li><div><strong>${esc(title)}</strong><span>${esc(desc)}</span></div></li>
  `).join(""));

  const conditionName = Object.fromEntries((data.conditions || []).map(([name, slug]) => [slug, name]));
  setHTML("simulation-matrix", `
    <div class="matrix-block"><h3>Systems</h3><div class="matrix-grid">${(data.systems || []).map((s) => `<div class="pill"><strong>${esc(s)}</strong><span>simulation system</span></div>`).join("")}</div></div>
    <div class="matrix-block"><h3>Conditions</h3><div class="matrix-grid">${(data.conditions || []).map(([name, slug, desc]) => `<div class="pill"><strong>${esc(name)}</strong><span>${esc(desc)}</span></div>`).join("")}</div></div>
    <div class="matrix-block"><h3>Simulation types</h3><div class="matrix-grid">${["Constant protonation MD", "Constant pH MD / CpHMD", "Umbrella sampling", "QM/MM"].map((s) => `<div class="pill"><strong>${esc(s)}</strong><span>tracked in GammaS results</span></div>`).join("")}</div></div>
  `);

  setHTML("dtt-table", `
    <thead><tr><th>State</th><th>Description</th><th>Formula</th><th>Grid score</th></tr></thead>
    <tbody>${(data.dttStates || []).map(([state, desc, formula, score]) => `<tr><td><strong>${esc(state)}</strong></td><td>${esc(desc)}</td><td><code>${esc(formula)}</code></td><td>${esc(score)}</td></tr>`).join("")}</tbody>
  `);

  setHTML("qm-cards", (data.qmCards || []).map(([title, value, desc]) => `
    <article class="card"><span class="tag">QM/MM</span><h3>${esc(title)}</h3><p><strong>${esc(value)}</strong><br>${esc(desc)}</p></article>
  `).join(""));

  setHTML("literature-chips", (data.literatureTopics || []).map((t) => `<span class="chip">${esc(t)}</span>`).join(""));

  const max = Math.max(1, ...(data.backlogCategories || []).map(([, count]) => count));
  setHTML("category-bars", (data.backlogCategories || []).map(([name, count]) => `
    <div class="bar-row">
      <div class="bar-label">${esc(name)}</div>
      <div class="bar-track"><div class="bar-fill" style="width:${Math.round((count / max) * 100)}%"></div></div>
      <div class="bar-value">${esc(count)}</div>
    </div>
  `).join(""));

  setHTML("team-grid", (data.team || []).map(([name, role]) => `
    <article class="card"><span class="tag">Team</span><h3>${esc(name)}</h3><p>${esc(role)}</p></article>
  `).join(""));

  setHTML("resource-grid", (data.resources || []).map(([title, href, desc]) => `
    <article class="resource-card"><h3><a href="${esc(href)}">${esc(title)}</a></h3><p>${esc(desc)}</p></article>
  `).join(""));
})();
