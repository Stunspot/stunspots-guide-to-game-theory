# Status

*Stunspot's Guide to Game Theory* is at **v1.2**: an **Open Knowledge Format (OKF) v0.3** conformant, cross-linked, mathematically reconciled, and deterministically packaged public release of the Strategic Systems Canon as a model-facing Markdown knowledge corpus.

## Release Facts

- Version: **1.2**
- Release date: **2026-12-24** (v1.1 reconciliation: **2026-12-22**; initial v1.0 release: **2026-06-28**)
- OKF specification conformance: **OKF v0.3** (`knowledge-packs/by-report/` bundle root; 0 errors, 0 warnings under upstream `validate.py --strict`)
- Source reports: **12** (`326 KB` total + `index.md` & `log.md`)
- Compiled packs: **4** (`305 KB` total, `52 KB`–`102 KB` each)
- Omnibus files: **1** (`308 KB`)
- License: **Creative Commons Attribution 4.0 International (CC BY 4.0)** (`CC-BY-4.0`)
- Author attribution: Sam “stunspot” Walker / Collaborative Dynamics
- Citation metadata: `CITATION.cff`
- Archive DOI: [`10.5281/zenodo.21039265`](https://doi.org/10.5281/zenodo.21039265)

## Maturity

This release is suitable for OKF v0.3 agent consumption, AI/RAG ingestion, source-level inspection, citation-aware retrieval, long-context reference, strategic modeling, and assistant-governance workflows.

The corpus is intentionally dense and model-facing. All 12 source reports carry OKF v0.3 YAML 1.2 frontmatter (`type`, `title`, `description`, `tags`, `status`, `generated`, `verified`, `sources` lineage edges, and `x-cd-*` canon metadata), inter-report Markdown cross-links across `A`–`L`, and a consistent operational architecture—inherited foundations, verified mathematical/game-theoretic benchmarks, failure-mode repair tables, before/after imitation patterns, RAG-ready artifacts (`A-ONT` through `L-ECO`), boundary discipline, source conflict maps, doctrine capsules, and curated primary anchor bibliographies—unified by Report L's three-tier runtime artifact registry and selective lens-trigger routing matrix.

All visual brand assets (`readme-hero.png`, `pages-hero.png`, `social-preview.png`) are committed in `docs/assets/brand/`.

## Directory Policy

- `docs/` is the navigation and GitHub Pages layer.
- `knowledge-packs/by-report/` is the **OKF v0.3 knowledge bundle root**, containing `index.md`, `log.md`, and the 12 canonical individual source reports.
- `knowledge-packs/compiled-packs/` contains the 4 recommended grouped upload packs deterministically generated from `by-report/` (outside the OKF bundle root to prevent duplicate ingestion).
- `knowledge-packs/omnibus/` contains the full-corpus bundle deterministically generated from `by-report/` (outside the OKF bundle root to prevent duplicate ingestion).
- `scripts/build_and_verify.py` deterministically compiles and checks exact parity, links, line endings, and OKF metadata consistency.
- `docs/reports/` is intentionally not used.

## Source of Authority

Source reports in `knowledge-packs/by-report/` are the canonical individual units. Compiled packs and the omnibus are deterministically generated convenience formats built directly from those source reports via `scripts/build_and_verify.py` (with YAML frontmatter stripped and relative sibling links rewritten to in-file anchors or cross-volume relative paths).

## Reliability Note

These materials are provided as-is for educational, research, design, strategy, and reference use. Verify high-impact claims before relying on them.
