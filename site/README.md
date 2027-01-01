# Static Showcase Site

This directory contains a dependency-free static site for the Gamma-S crystallin project.

## View locally

From the repository root:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000/site/`.

The site also works when opened directly from the filesystem, but serving it over HTTP is recommended for the generated task-card index.

## Structure

- `index.html` — landing page
- `styles.css` — styling
- `app.js` — client-side rendering from `data/site-data.js`
- `data/site-data.js` — project data used by the landing page
- `generated/` — generated research-backlog task cards
