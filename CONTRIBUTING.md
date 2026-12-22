# Contributing

Thanks for your interest in improving *Stunspot's Guide to Game Theory*.

This repository is a curated, model-facing knowledge canon. Useful contributions include mathematical or game-theoretic verification fixes, typo corrections, clarity improvements, broken-link repair, metadata alignment, citation-quality notes, corpus-hygiene concerns, and source-traceability improvements.

## Repository Policy

Preserve the directory structure:

- `docs/` is navigation and GitHub Pages guidance.
- `knowledge-packs/by-report/` contains the 12 canonical individual source reports.
- `knowledge-packs/compiled-packs/` contains the 4 deterministically compiled upload packs.
- `knowledge-packs/omnibus/` contains the deterministically compiled whole-corpus bundle.
- Do not create `docs/reports/`.

## Contribution Notes

- Keep file paths valid and stable, and preserve pure LF (`\n`) line endings across all text files.
- Preserve author attribution, `CC BY 4.0` license terms, and committed brand assets in `docs/assets/brand/`.
- When changing corpus content, edit the canonical source report in `knowledge-packs/by-report/` and regenerate the affected compiled pack and omnibus so source-to-pack parity remains exact.
- Explain clearly why a change improves mathematical accuracy, strategic precision, clarity, or model/RAG ingestion quality.
- Contributions are provided under the same license unless otherwise agreed in writing.
