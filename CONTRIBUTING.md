# Contributing

Thanks for your interest in improving *Stunspot's Guide to Game Theory*.

This repository is a curated, model-facing knowledge canon. Useful contributions include mathematical or game-theoretic verification fixes, typo corrections, clarity improvements, broken-link repair, metadata alignment, citation-quality notes, corpus-hygiene concerns, and source-traceability improvements.

## Repository Policy

Preserve the directory structure:

- `docs/` is navigation and GitHub Pages guidance.
- `knowledge-packs/by-report/` is the **OKF v0.3 knowledge bundle root**, containing `index.md`, `log.md`, and the 12 canonical individual source reports.
- `knowledge-packs/compiled-packs/` contains the 4 deterministically compiled upload packs (outside the OKF bundle root).
- `knowledge-packs/omnibus/` contains the deterministically compiled whole-corpus bundle (outside the OKF bundle root).
- `scripts/build_and_verify.py` builds derived packs/index and verifies parity, links, line endings, and OKF metadata.
- Do not create `docs/reports/`.

## Contribution Notes

- Keep file paths valid and stable, and preserve pure LF (`\n`) line endings across all text files.
- Preserve author attribution, `CC BY 4.0` license terms, and committed brand assets in `docs/assets/brand/`.
- When changing corpus content, edit the canonical source report in `knowledge-packs/by-report/`, update `knowledge-packs/by-report/log.md` if warranted, and run `python scripts/build_and_verify.py --build` followed by `python scripts/build_and_verify.py --check` so `by-report/index.md`, compiled packs, omnibus, and documented file sizes stay in exact parity.
- Explain clearly why a change improves mathematical accuracy, strategic precision, clarity, or model/RAG ingestion quality.
- Contributions are provided under the same license unless otherwise agreed in writing.
