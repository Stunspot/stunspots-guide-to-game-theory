---
title: "Knowledge Packs"
description: "Verified file sizes, upload recommendations, canonical source authority, and recovery steps for Stunspot's Guide to Game Theory."
---

# Knowledge Packs — Stunspot's Guide to Game Theory

This repository separates **navigation** from **corpus**.

- `docs/` contains GitHub Pages navigation and usage guidance.
- `knowledge-packs/by-report/` is the **OKF v0.3 knowledge bundle root**, containing `index.md`, `log.md`, and the **12 canonical individual source reports** (`326 KB` across the 12 concept files).
- `knowledge-packs/compiled-packs/` contains the **4 deterministically compiled upload packs** (`305 KB` total, YAML frontmatter stripped).
- `knowledge-packs/omnibus/` contains the **1 full-canon bundle** (`308 KB`, YAML frontmatter stripped, all inter-report links mapped to intra-file anchors).

Do not create or expect `docs/reports/`. The canonical source reports live in [`knowledge-packs/by-report/`](https://github.com/Stunspot/stunspots-guide-to-game-theory/tree/main/knowledge-packs/by-report).

**Canonical Source Authority:** Reports in `knowledge-packs/by-report/` are authoritative. Files in `compiled-packs/` and `omnibus/` are deterministically generated packaging copies. If a compiled pack or omnibus ever disagrees with a source report, **the source report wins**. Do not index both compiled packs and the omnibus (or source reports) into the same store unless your pipeline deduplicates cleanly.

For browser download without Git, grab the complete archive from the [Latest Release page](https://github.com/Stunspot/stunspots-guide-to-game-theory/releases/latest).

---

## Recommended Default

Use the **compiled packs** unless you are using an OKF v0.3 agent or have another specific reason to prefer atomic reports. Compiled packs preserve the canon's four-volume sequence while keeping upload count low (`4` files, `52 KB`–`102 KB` each). For OKF v0.3 agents (`okf-consume` / `scan.py`), point directly at [`knowledge-packs/by-report/`](https://github.com/Stunspot/stunspots-guide-to-game-theory/tree/main/knowledge-packs/by-report) so the agent reads `index.md`, YAML frontmatter, and inter-report links without ingesting duplicate compiled tiers.

Before uploading, check your platform's current file-size, file-count, retention, privacy, and context limits. Upload only the volumes relevant to your live task when possible.

| Pack Type | Files | Total Size | Per-File Range | Best Use | Access |
|---|---:|---:|---:|---|---|
| **Compiled packs** | 4 | 305 KB | 52 KB – 102 KB | Recommended default manual AI/RAG upload format. Balanced four-volume coverage with low file count. | [Open compiled packs](https://github.com/Stunspot/stunspots-guide-to-game-theory/tree/main/knowledge-packs/compiled-packs) |
| **Source reports (OKF v0.3)** | 12 (+ `index.md`, `log.md`) | 326 KB | 23 KB – 32 KB | Canonical OKF v0.3 bundle for agent graph traversal, precise retrieval, selective upload, citation, editing, and source repair. | [Open OKF bundle](https://github.com/Stunspot/stunspots-guide-to-game-theory/tree/main/knowledge-packs/by-report) |
| **Omnibus** | 1 | 308 KB | 308 KB | One-file import, local archive, full-corpus search, or strong long-context systems. | [Open omnibus](https://github.com/Stunspot/stunspots-guide-to-game-theory/tree/main/knowledge-packs/omnibus) |

---

## Volume-to-Pack Map

| Compiled Pack | Source Reports Included | File Size | Conceptual Role |
|---|---|---:|---|
| [Volume 1. A–C — Foundations of Strategic Reality](https://github.com/Stunspot/stunspots-guide-to-game-theory/blob/main/knowledge-packs/compiled-packs/knowledge-game-theory-vol-1-a-c-foundations-of-strategic-reality.md) | A, B, C | 75 KB | Strategic ontology, cardinal utility, equilibrium senses, belief hierarchies, information regimes, and formalization craft (`A-ONT`–`C-REP`). |
| [Volume 2. D–G — Major Operating Domains](https://github.com/Stunspot/stunspots-guide-to-game-theory/blob/main/knowledge-packs/compiled-packs/knowledge-game-theory-vol-2-d-g-major-operating-domains.md) | D, E, F, G | 102 KB | Sequence, credible commitment, bargaining, coalitions, repeated enforcement, relational contracts, and mechanism design (`D-SEQ`–`G-MEC`). |
| [Volume 3. H–J — Constraint and Specialization Layers](https://github.com/Stunspot/stunspots-guide-to-game-theory/blob/main/knowledge-packs/compiled-packs/knowledge-game-theory-vol-3-h-j-constraint-and-specialization-layers.md) | H, I, J | 76 KB | Evolutionary population dynamics, network congestion/cascades, Price of Anarchy, and forensic failure diagnosis (`H-EVO`–`J-DIA`). |
| [Volume 4. K–L — Diagnostic and Execution Layers](https://github.com/Stunspot/stunspots-guide-to-game-theory/blob/main/knowledge-packs/compiled-packs/knowledge-game-theory-vol-4-k-l-diagnostic-and-execution-layers.md) | K, L | 52 KB | Applied system reconstruction, five-layer validation, decision support, institutional ecology, and unified canon execution (`K-VAL`, `L-ECO`). |

---

## Use and Recovery

1. **Choose the smallest pack that covers your strategic task** (for example, Volumes 3 and 4 for forensic failure diagnosis and validation, or all 4 compiled packs for full strategic coverage).
2. **Confirm complete upload** so your workspace accepts every file without rejection or silent truncation.
3. **Run a targeted retrieval probe** asking for a named canon mechanism (such as Report E's Outside Option Principle, Report I's Braess paradox test, or Report L's 7-class Prognosis Lens).
4. **Verify the cited passage and math** before relying on a high-stakes recommendation.

If upload fails or retrieval becomes diffuse, step down cleanly: **Omnibus (`308 KB`)** → **Compiled Packs (`52–102 KB`)** → **Source Reports (`23–32 KB`)**. If responses grow bureaucratic, remind the model to obey Report L's Anti-Bureaucracy Rule and Strategic Decision-Delta Test.

For the full loading loop, starter instruction, and troubleshooting table, see [How to Use This Canon](./how-to-use-this-canon.md).

---

## Pack Selection by Workflow

| Workflow | Recommended Pack | Rationale |
|---|---|---|
| AI Project / custom assistant knowledge | Compiled packs (`4` files, `305 KB`) | Four files fit upload constraints cleanly while keeping volume sequence legible. |
| OKF v0.3 agent / skill-driven workspace | Source reports OKF bundle (`knowledge-packs/by-report/`) | Native `index.md`, `log.md`, YAML frontmatter (`type`, `sources`, `verified`, `x-cd-*`), and 107 inter-report links enable structured graph traversal. |
| NotebookLM-style corpus work | Compiled packs or source reports | Use compiled packs for fewer files; source reports when report-level citation matters most. |
| Vector database / RAG ingestion | Source reports (`12` files, `326 KB`) | Smaller canonical units with built-in YAML metadata make heading-aware chunking, metadata filtering, and citation auditing cleaner. |
| Long-context manual analysis | Omnibus (`1` file, `308 KB`) | One complete file reduces file handling friction. |
| Corpus editing or source repair | Source reports + `scripts/build_and_verify.py` | Always edit canonical source units, then run `--build` and `--check` to regenerate compiled packs, omnibus, and `index.md` without drift. |
| Local search or archive | Omnibus + manifest | One searchable file plus explicit source-to-output mappings. |

---

## Source Reports (`knowledge-packs/by-report/`)

These are the 12 canonical individual units (`23 KB`–`32 KB` each; `326 KB` total), packaged as an **OKF v0.3** knowledge bundle alongside [`index.md`](https://github.com/Stunspot/stunspots-guide-to-game-theory/blob/main/knowledge-packs/by-report/index.md) (`5 KB`) and [`log.md`](https://github.com/Stunspot/stunspots-guide-to-game-theory/blob/main/knowledge-packs/by-report/log.md) (`1 KB`):

- [A. The Geometry of Strategic Conflict — An Ontology of Incentives, Interdependence, and Equilibrium](https://github.com/Stunspot/stunspots-guide-to-game-theory/blob/main/knowledge-packs/by-report/a-the-geometry-of-strategic-conflict.md) (`27 KB`)
- [B. Equilibrium and Information — Stability, Beliefs, and Strategic Knowledge Systems](https://github.com/Stunspot/stunspots-guide-to-game-theory/blob/main/knowledge-packs/by-report/b-equilibrium-and-information.md) (`28 KB`)
- [C. Strategic Representation and Formalization — Modeling Strategic Reality with Matrices, Trees, Information Sets, and Type Spaces](https://github.com/Stunspot/stunspots-guide-to-game-theory/blob/main/knowledge-packs/by-report/c-strategic-representation-and-formalization.md) (`23 KB`)
- [D. Sequential Strategy and Dynamic Commitment — Timing, Credibility, and Subgame Structure](https://github.com/Stunspot/stunspots-guide-to-game-theory/blob/main/knowledge-packs/by-report/d-sequential-strategy-and-dynamic-commitment.md) (`27 KB`)
- [E. Bargaining, Coalition Pressure, and Surplus Division — Strategic Settlement Under Conflict and Mutual Dependence](https://github.com/Stunspot/stunspots-guide-to-game-theory/blob/main/knowledge-packs/by-report/e-bargaining-coalition-pressure-and-surplus-division.md) (`25 KB`)
- [F. Repeated Interaction, Reputation, and the Shadow of the Future — Cooperation, Punishment, and Relational Stability](https://github.com/Stunspot/stunspots-guide-to-game-theory/blob/main/knowledge-packs/by-report/f-repeated-interaction-reputation-and-the-shadow-of-the-future.md) (`26 KB`)
- [G. Mechanism Design and Institutional Engineering — Designing Rules So Incentives Produce Desired Outcomes](https://github.com/Stunspot/stunspots-guide-to-game-theory/blob/main/knowledge-packs/by-report/g-mechanism-design-and-institutional-engineering.md) (`30 KB`)
- [H. Evolutionary and Population Game Dynamics — Strategy Without Deliberation](https://github.com/Stunspot/stunspots-guide-to-game-theory/blob/main/knowledge-packs/by-report/h-evolutionary-and-population-game-dynamics.md) (`27 KB`)
- [I. Networked Games, Externalities, and Systemic Inefficiency — Coordination Failure, Congestion, and the Price of Anarchy](https://github.com/Stunspot/stunspots-guide-to-game-theory/blob/main/knowledge-packs/by-report/i-networked-games-externalities-and-systemic-inefficiency.md) (`29 KB`)
- [J. Strategic Failure and Diagnostic Analysis — Hidden Incentives, Fragility, and System Reconstruction](https://github.com/Stunspot/stunspots-guide-to-game-theory/blob/main/knowledge-packs/by-report/j-strategic-failure-and-diagnostic-analysis.md) (`27 KB`)
- [K. System Reconstruction and Applied Strategic Method — Modeling Workflow, Validation, and Decision Support](https://github.com/Stunspot/stunspots-guide-to-game-theory/blob/main/knowledge-packs/by-report/k-system-reconstruction-and-applied-strategic-method.md) (`26 KB`)
- [L. Institutional Evolution and Strategic Ecology — Long-Run Adaptation, Succession, and Civilizational Stability](https://github.com/Stunspot/stunspots-guide-to-game-theory/blob/main/knowledge-packs/by-report/l-institutional-evolution-and-strategic-ecology.md) (`32 KB`)

---

## Omnibus

- [Stunspot's Guide to Game Theory — Complete Omnibus](https://github.com/Stunspot/stunspots-guide-to-game-theory/blob/main/knowledge-packs/omnibus/knowledge-game-theory-omnibus.md) (`308 KB`, 1 file)

The omnibus is the whole canon in one file. Use it for archive, local search, and long-context systems that perform well with a single large source.

---

## Ingestion Notes

For RAG pipelines, attach metadata before heading-aware chunking where possible:

```json
{
  "canon": "Stunspot's Guide to Game Theory",
  "version": "1.2",
  "okf_version": "0.3",
  "pack_type": "source_report | compiled_pack | omnibus",
  "report_code": "A-L where applicable",
  "artifact_id": "A-ONT through L-ECO where applicable",
  "repository_path": "knowledge-packs/...",
  "license": "CC BY 4.0"
}
```

Preserving report codes and Canon Artifact IDs ensures that an assistant retrieving Report K or Report L inherits the exact definitions and failure guards established in Reports A–J.
