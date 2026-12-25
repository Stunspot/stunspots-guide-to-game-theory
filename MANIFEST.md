# Manifest — Stunspot's Guide to Game Theory

Generated: 2026-12-24T21:50:00Z  
OKF v0.3 native bundle & deterministic parity pass: 2026-12-24 (v1.2)

## Citation and Archive

**DOI:** https://doi.org/10.5281/zenodo.21039265  
**Zenodo Record:** https://zenodo.org/records/21039265

## Canon Identity

- Title: Stunspot's Guide to Game Theory
- Short positioning: The Strategic Systems Canon
- Version: 1.2
- Release date: 2026-12-24 (v1.1 reconciliation: 2026-12-22; v1.0 initial public release: 2026-06-28)
- OKF specification: Open Knowledge Format (OKF) v0.3 (`knowledge-packs/by-report/`)
- Author attribution: Sam “stunspot” Walker / Collaborative Dynamics
- License: Creative Commons Attribution 4.0 International (CC BY 4.0 / `CC-BY-4.0`)
- Repository: `Stunspot/stunspots-guide-to-game-theory`

## Directory Policy

- `docs/` contains GitHub Pages navigation, usage guidance, layout, and site brand assets.
- `knowledge-packs/by-report/` is the **OKF v0.3 knowledge bundle root**, containing `index.md`, `log.md`, and the 12 canonical individual source reports (`326 KB` across the 12 concept files).
- `knowledge-packs/compiled-packs/` contains the 4 grouped upload packs (`305 KB` total) deterministically compiled from the source reports with YAML frontmatter stripped and relative links resolved cleanly.
- `knowledge-packs/omnibus/` contains the whole-corpus bundle (`308 KB`) deterministically compiled from the 12 source reports with YAML frontmatter stripped and inter-report links resolved to intra-file GFM anchors.
- `scripts/build_and_verify.py` deterministically builds and verifies exact parity, links, pure LF line endings, and OKF metadata alignment.
- Do not create `docs/reports/`; individual reports do not live under `docs/` in this repository.

## Counts

- Source reports (OKF v0.3 concepts): 12
- OKF bundle reserved files (`index.md`, `log.md`): 2
- Compiled packs: 4
- Omnibus files: 1
- Unclassified corpus files: 0

## Top-Level Repository Files

- `.editorconfig`
- `.gitattributes`
- `.gitignore`
- `README.md`
- `LICENSE.md`
- `CITATION.cff`
- `CHANGELOG.md`
- `CONTRIBUTING.md`
- `SECURITY.md`
- `SUPPORT.md`
- `STATUS.md`
- `MANIFEST.md`
- `manifest.json`
- `AGENTS.md`
- `context7.json`
- `.zenodo.json`

## Build & Verification Scripts

- `scripts/build_and_verify.py`

## GitHub Automation and Templates

- `.github/ISSUE_TEMPLATE/broken-link-or-file-issue.yml`
- `.github/ISSUE_TEMPLATE/config.yml`
- `.github/ISSUE_TEMPLATE/source-quality-or-citation-note.yml`
- `.github/ISSUE_TEMPLATE/typo-or-clarity-fix.yml`
- `.github/pull_request_template.md`
- `.github/workflows/line-ending-policy.yml`
- `.github/workflows/verify-canon.yml`

## Documentation and Site Files

- `docs/index.md`
- `docs/canon-map.md`
- `docs/how-to-use-this-canon.md`
- `docs/knowledge-packs.md`
- `docs/_config.yml`
- `docs/_layouts/default.html`
- `docs/llms.txt`
- `docs/robots.txt`
- `docs/assets/css/style.css`
- `docs/assets/brand/` (`coldwire-bg.jpg`, `pages-hero.png`, `readme-hero.jpg`, `readme-hero.png`, `social-preview.jpg`, `social-preview.png`)
- `knowledge-packs/README.md`

## OKF v0.3 Bundle Metadata (`knowledge-packs/by-report/`)

- `knowledge-packs/by-report/index.md` — OKF v0.3 bundle root metadata (`okf_version: "0.3"`, `license: CC-BY-4.0`) and progressive-disclosure four-volume catalog (`5 KB`)
- `knowledge-packs/by-report/log.md` — OKF chronological update log (`1 KB`, newest-first ISO dates, no frontmatter)

## Source Reports (`knowledge-packs/by-report/`)

- `A` (`A-ONT`) — *A. The Geometry of Strategic Conflict — An Ontology of Incentives, Interdependence, and Equilibrium* → `knowledge-packs/by-report/a-the-geometry-of-strategic-conflict.md` (`27 KB`)
- `B` (`B-EPI`) — *B. Equilibrium and Information — Stability, Beliefs, and Strategic Knowledge Systems* → `knowledge-packs/by-report/b-equilibrium-and-information.md` (`28 KB`)
- `C` (`C-REP`) — *C. Strategic Representation and Formalization — Modeling Strategic Reality with Matrices, Trees, Information Sets, and Type Spaces* → `knowledge-packs/by-report/c-strategic-representation-and-formalization.md` (`23 KB`)
- `D` (`D-SEQ`) — *D. Sequential Strategy and Dynamic Commitment — Timing, Credibility, and Subgame Structure* → `knowledge-packs/by-report/d-sequential-strategy-and-dynamic-commitment.md` (`27 KB`)
- `E` (`E-BRG`) — *E. Bargaining, Coalition Pressure, and Surplus Division — Strategic Settlement Under Conflict and Mutual Dependence* → `knowledge-packs/by-report/e-bargaining-coalition-pressure-and-surplus-division.md` (`25 KB`)
- `F` (`F-REP`) — *F. Repeated Interaction, Reputation, and the Shadow of the Future — Cooperation, Punishment, and Relational Stability* → `knowledge-packs/by-report/f-repeated-interaction-reputation-and-the-shadow-of-the-future.md` (`26 KB`)
- `G` (`G-MEC`) — *G. Mechanism Design and Institutional Engineering — Designing Rules So Incentives Produce Desired Outcomes* → `knowledge-packs/by-report/g-mechanism-design-and-institutional-engineering.md` (`30 KB`)
- `H` (`H-EVO`) — *H. Evolutionary and Population Game Dynamics — Strategy Without Deliberation* → `knowledge-packs/by-report/h-evolutionary-and-population-game-dynamics.md` (`27 KB`)
- `I` (`I-NET`) — *I. Networked Games, Externalities, and Systemic Inefficiency — Coordination Failure, Congestion, and the Price of Anarchy* → `knowledge-packs/by-report/i-networked-games-externalities-and-systemic-inefficiency.md` (`29 KB`)
- `J` (`J-DIA`) — *J. Strategic Failure and Diagnostic Analysis — Hidden Incentives, Fragility, and System Reconstruction* → `knowledge-packs/by-report/j-strategic-failure-and-diagnostic-analysis.md` (`27 KB`)
- `K` (`K-VAL`) — *K. System Reconstruction and Applied Strategic Method — Modeling Workflow, Validation, and Decision Support* → `knowledge-packs/by-report/k-system-reconstruction-and-applied-strategic-method.md` (`26 KB`)
- `L` (`L-ECO`) — *L. Institutional Evolution and Strategic Ecology — Long-Run Adaptation, Succession, and Civilizational Stability* → `knowledge-packs/by-report/l-institutional-evolution-and-strategic-ecology.md` (`32 KB`)

## Compiled Packs (`knowledge-packs/compiled-packs/`)

- **Volume 1 (A–C)** — *Foundations of Strategic Reality* (`A, B, C`) → `knowledge-packs/compiled-packs/knowledge-game-theory-vol-1-a-c-foundations-of-strategic-reality.md` (`75 KB`)
- **Volume 2 (D–G)** — *Major Operating Domains* (`D, E, F, G`) → `knowledge-packs/compiled-packs/knowledge-game-theory-vol-2-d-g-major-operating-domains.md` (`102 KB`)
- **Volume 3 (H–J)** — *Constraint and Specialization Layers* (`H, I, J`) → `knowledge-packs/compiled-packs/knowledge-game-theory-vol-3-h-j-constraint-and-specialization-layers.md` (`76 KB`)
- **Volume 4 (K–L)** — *Diagnostic and Execution Layers* (`K, L`) → `knowledge-packs/compiled-packs/knowledge-game-theory-vol-4-k-l-diagnostic-and-execution-layers.md` (`52 KB`)

## Omnibus (`knowledge-packs/omnibus/`)

- **Complete Omnibus (A–L)** → `knowledge-packs/omnibus/knowledge-game-theory-omnibus.md` (`308 KB`)

## Source Authority Notes

- Source reports (`knowledge-packs/by-report/`) are the canonical individual units and form the OKF v0.3 knowledge bundle root.
- Compiled packs and the omnibus are deterministically generated directly from the canonical source reports via `scripts/build_and_verify.py` without drift.
- `CITATION.cff` and `manifest.json` preserve machine-readable citation and release metadata alongside Zenodo DOI `10.5281/zenodo.21039265`.
