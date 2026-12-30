# AI Agent Instructions for kulangiev.github.io

This repository hosts a static GitHub Pages portfolio for B. B. Kulangiev's research on emergent gravity. Current work is the tensor-medium program; the logarithmic superfluid vacuum papers are its foundations.

## Project Overview
- **Purpose**: Personal research website with 12+ LaTeX papers and Python simulation scripts
- **Structure**: `papers/tensor_N_*/` (current work) and `papers/paper_N/` (foundations), each with one current `.tex` file, scripts and figures. Published papers link to the `paper_N` folders, so do not rename them
- **Deployment**: Static HTML via GitHub Pages (no build system)
- **Overarching Aim**: Develop hydrodynamic deterministic foundations of physics, deriving all of quantum mechanics (QM), gravity, and electromagnetism (EM) from underlying deterministic fluid dynamics

## Key Conventions
- **Papers**: LaTeX documents in `papers/paper_N/paper_N.tex`; some include Python scripts (`paperN_figures.py`) for numerical simulations and matplotlib figures
- **Website**: `index.html` and `changelog.html` share `style.css`; manually curated. Keep the `#paperN` anchors, which published papers cite
- **Physics Context**: Check which program a paper belongs to. Papers 1 and 2 are superseded in part (see `changelog.html`)
- **Code Style**: Verbose variable names, physics-first documentation, NumPy/matplotlib for simulations

## Common Tasks
- **Add Paper**: Create `papers/paper_N/` folder, add `.tex` file, update `index.html` navigation and paper list
- **Generate Figures**: Run Python scripts in paper folders to produce PDF/PNG outputs
- **Update Portfolio**: Edit `index.html`, the table in `README.md`, and add a dated entry to `changelog.html`

## Pitfalls
- Manual synchronization required between papers and website
- Physics domain knowledge needed for code changes
- No automated LaTeX compilation or CI/CD

See [README.md](README.md) and [index.html](index.html) for more details.