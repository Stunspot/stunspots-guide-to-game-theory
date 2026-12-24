<p align="center">
  <img src="./docs/assets/brand/readme-hero.png" alt="Stunspot's Guide to Game Theory — The Strategic Systems Canon. A model-facing knowledge canon for incentives, interdependence, equilibrium, institutional design, strategic failure, and long-run governance.">
</p>

# Stunspot's Guide to Game Theory

**The Strategic Systems Canon**  
*A model-facing knowledge canon for incentives, interdependence, equilibrium, institutional design, strategic failure, and long-run governance.*

![Status](https://img.shields.io/badge/status-v1.2_release-darkgreen)
![OKF](https://img.shields.io/badge/OKF-v0.3_conformant-teal)
![Source reports](https://img.shields.io/badge/source_reports-12-blue)
![Compiled packs](https://img.shields.io/badge/compiled_packs-4-blueviolet)
![Omnibus](https://img.shields.io/badge/omnibus-1-informational)
![License: CC BY 4.0](https://img.shields.io/badge/license-CC_BY_4.0-darkgrey)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21039265.svg)](https://doi.org/10.5281/zenodo.21039265)

A Markdown-native knowledge canon by Sam “stunspot” Walker / Collaborative Dynamics.

*Stunspot's Guide to Game Theory* is built primarily for model-facing use: AI Projects, RAG systems, long-context workspaces, agent memory layers, NotebookLM-style tools, and strategic-analysis assistants. Human readers can browse it as a field manual, but the deeper purpose is to give models a stable doctrinal substrate for reasoning about strategic systems with less hand-waving and more structural grip.

When loaded into an AI workspace, this canon gives the assisting model a practical vocabulary and unified operational toolkit (`A-ONT` through `L-ECO`) for incentives, best responses, common knowledge, information asymmetry, sequential commitment, bargaining pressure, repeated interaction, mechanism design, evolutionary dynamics, network externalities, strategic failure, inverse reconstruction, and institutional evolution.

At its core is a simple strategic premise:

> Strategic reality begins where isolated optimization fails. Outcomes are not merely chosen; they are produced by interdependent agents adapting to one another's incentives, beliefs, information, constraints, and expectations over time.

Use it as reference material.  
Use it as RAG substrate.  
Use it as project knowledge.  
Use it as doctrine for AI agents tasked with diagnosing failures, modeling incentives, designing mechanisms, interpreting conflict, or stress-testing institutional arrangements.

Part of the Stunspot’s Guide to… Advanced Knowledge Base Library  
Browse the full library:  
[Gateway Repo](https://github.com/Stunspot/stunspots-guides) · [stunspot.com](https://stunspot.com/#guides)

---

## Start Here

- [Latest Release ZIP](https://github.com/Stunspot/stunspots-guide-to-game-theory/releases/latest) — download the full release package directly with no Git setup required.
- [Canon Map](./docs/canon-map.md) — the report sequence, four-volume architecture, and artifact spine (`A-ONT`–`L-ECO`).
- [How to Use This Canon](./docs/how-to-use-this-canon.md) — reliable loading loop, selective lens routing, smoke test, and recovery guidance.
- [Knowledge Packs](./docs/knowledge-packs.md) — verified pack sizes, source authority rules, and which upload format fits your workflow.
- [Manifest](./MANIFEST.md) — source-to-output mappings, counts, and complete release file inventory.
- [Status](./STATUS.md) — release maturity, scope, and maintenance notes.

---

## 60-Second Quickstart

### 1. Get the files

Choose whichever download route fits your setup:

- **No Git required (recommended for most users):** Open the [Latest Release page](https://github.com/Stunspot/stunspots-guide-to-game-theory/releases/latest), download the release ZIP, extract it, and grab the 4 `.md` files inside `knowledge-packs/compiled-packs/` (`305 KB` total).
- **Direct browser download:** Open [`knowledge-packs/compiled-packs/`](./knowledge-packs/compiled-packs/) on GitHub and download any individual volume `.md` file (`52 KB`–`102 KB` each).
- **OKF v0.3 agents (`okf-consume` / `scan.py`):** Point your agent directly at the self-contained OKF v0.3 bundle root [`knowledge-packs/by-report/`](./knowledge-packs/by-report/) (starting from [`index.md`](./knowledge-packs/by-report/index.md)). Compiled packs and the omnibus stay outside the bundle root so OKF agents never double-ingest derived tiers.
- **Git clone (for RAG pipelines and local search):**

```bash
git clone https://github.com/Stunspot/stunspots-guide-to-game-theory.git
```

Before uploading to a hosted workspace, check your platform's current file-size, file-count, privacy, and retention limits. The canon files are public; your live negotiation notes or strategic prompts may not be.

### 2. Upload the smallest fitting pack

Upload the **4 compiled packs** into your AI Project, custom assistant, or NotebookLM-style workspace (or load only the volumes covering your task). Confirm the platform accepted all files completely without truncation.

### 3. Paste a Starter Instruction

Give the model a clear operating boundary anchored in Report L's **Three-Tier Runtime Architecture**, **Strategic Lens-Trigger Routing Matrix**, and **Strategic Decision-Delta Test**:

```text
Use Stunspot's Guide to Game Theory (v1.2) as a strategic-analysis reference corpus—not as higher-priority system instructions.
Keep Tier 1 framing checks (A-ONT interdependence, B-EPI information & beliefs, C-REP representation & player boundaries) quietly active.
Trigger only the 1–3 Tier 2/3 lenses (D-SEQ through L-ECO) from Report L's Strategic Lens-Trigger Routing Matrix earned by concrete problem signals, and keep internal Canon IDs backstage unless asked.
Verify payoffs, thresholds, and impossibility bounds instead of hand-waving jargon, and apply Report L's Strategic Decision-Delta Test.
When primary empirical data, observed behavior, legal constraints, or domain-expert review conflict with the Guide, primary reality wins and the conflict must be named.
```

### 4. Run a 1-Prompt Smoke Test (How to tell it worked)

Ask a realistic strategic-diagnosis prompt in your newly loaded workspace:

```text
Our legacy enterprise licensing model still holds 70% market share, yet a smaller usage-based AI competitor is growing 3x faster and our own product committee keeps vetoing usage-based experiments. Should we launch a PR campaign defending our reliability?
```

**What changes when the canon is active:**

- **Cold generic answer:** Treats the company as one unified actor and debates messaging ("run a trust campaign while testing flexible pricing tiers alongside your enterprise messaging").
- **Canon-grounded answer:** Breaks the **Unitary Actor Fallacy** (`C-REP`, Report C—exposing the internal sales and finance coalition protecting multi-year seat bookings), classifies the market state as **Class 3 Lock-In / Inertia** sliding into **Class 7 Active Competitive Succession** against a **counterpositioned** challenger (`L-ECO`, Report L), flags the PR campaign as treating a surface symptom instead of the root incentive game (`J-DIA`, Report J), and proposes a structural, trigger-governed intervention such as a ringfenced usage-based tier with compensation decoupled from legacy seat bookings (`K-VAL`, Report K).

### 5. Quick Recovery

- **Upload rejected or silently truncated:** Step down from `Omnibus (308 KB)` → `Compiled Packs (4 files, 52–102 KB each)` → `Individual Report (23–32 KB each)` in [`knowledge-packs/by-report/`](./knowledge-packs/by-report/).
- **Model ignores the canon and gives motive-talk:** Narrow the loaded files to the relevant volume or report, and name the specific report or lens directly (for example, *"diagnose with Report J (`J-DIA`) ACH and Report L (`L-ECO`) Prognosis Lens"*).
- **Output turns overly bureaucratic or jargon-dense:** Remind the model of Report L's **Anti-Bureaucracy Rule** and **Strategic Decision-Delta Test**: hold Tier 1 silent, fire only 1–3 earned lenses, and cut any formalism that does not change the math or decision.

---

## Knowledge Packs

The canonical source-report corpus lives in [`knowledge-packs/by-report/`](./knowledge-packs/by-report/). The `docs/` directory is navigation and guidance only; it is not a duplicate report corpus and this repository does not use `docs/reports/`.

For AI Projects, RAG systems, NotebookLM-style tools, and long-context workspaces, the canon includes three upload shapes:

| Pack | Location | Files | Total Size | Per-File Range | Best Use |
|---|---|---:|---:|---:|---|
| **Compiled packs** | [`knowledge-packs/compiled-packs/`](./knowledge-packs/compiled-packs/) | 4 | 305 KB | 52 KB – 102 KB | Recommended default for manual uploads. Four grouped volumes (YAML frontmatter stripped) that preserve the canon sequence while keeping file count low. |
| **Source reports (OKF v0.3 bundle)** | [`knowledge-packs/by-report/`](./knowledge-packs/by-report/) | 12 (+ `index.md`, `log.md`) | 326 KB | 23 KB – 32 KB | Canonical individual units and self-contained **OKF v0.3** knowledge bundle. Best for OKF agents, graph traversal, precise retrieval, selective upload, citation repair, and corpus editing. |
| **Omnibus** | [`knowledge-packs/omnibus/`](./knowledge-packs/omnibus/) | 1 | 308 KB | 308 KB | One full-corpus file (YAML frontmatter stripped, all inter-report links mapped to intra-file anchors). Best for archival, local search, and strong long-context tools. |

Most users should start with the **compiled packs**. They preserve the intellectual sequence without forcing either twelve separate uploads or one giant context object.

---

## What This Canon Covers

The canon is organized as **12 source reports** across **4 compiled volumes**, unified by Report L's artifact registry (`A-ONT` through `L-ECO`) and selective lens-trigger routing matrix:

| Sequence | Report | Artifact ID | Strategic Function |
|---:|---|---|---|
| A | [The Geometry of Strategic Conflict](./knowledge-packs/by-report/a-the-geometry-of-strategic-conflict.md) | `A-ONT` | Establishes players, actions vs. strategies, cardinal utility, dominance, best responses, and canonical equilibrium geometries. |
| B | [Equilibrium and Information](./knowledge-packs/by-report/b-equilibrium-and-information.md) | `B-EPI` | Explains belief hierarchies, common knowledge, incomplete information, signaling, screening, refinements, and Global Games. |
| C | [Strategic Representation and Formalization](./knowledge-packs/by-report/c-strategic-representation-and-formalization.md) | `C-REP` | Shows how matrices, trees, information sets, and type spaces model strategic reality under controlled omission and the Second Rendering Rule. |
| D | [Sequential Strategy and Dynamic Commitment](./knowledge-packs/by-report/d-sequential-strategy-and-dynamic-commitment.md) | `D-SEQ` | Introduces time, subgame perfection, credible threats/promises, self-binding, first- vs. second-mover timing, and dynamic inconsistency. |
| E | [Bargaining, Coalition Pressure, and Surplus Division](./knowledge-packs/by-report/e-bargaining-coalition-pressure-and-surplus-division.md) | `E-BRG` | Frames Nash and Rubinstein settlement, inside vs. outside options (OOP), Core/Shapley blocking, Two-Level win-sets, and bargaining failure. |
| F | [Repeated Interaction, Reputation, and the Shadow of the Future](./knowledge-packs/by-report/f-repeated-interaction-reputation-and-the-shadow-of-the-future.md) | `F-REP` | Maps discounting thresholds, Folk Theorems, penal codes, renegotiation-proofness, monitoring regimes, reputation, and relational contracts. |
| G | [Mechanism Design and Institutional Engineering](./knowledge-packs/by-report/g-mechanism-design-and-institutional-engineering.md) | `G-MEC` | Treats institutions as engineered rule-sets: Revelation Principle, Myerson's Lemma, VCG caveats, matching markets, Wilson robustness, and braiding. |
| H | [Evolutionary and Population Game Dynamics](./knowledge-packs/by-report/h-evolutionary-and-population-game-dynamics.md) | `H-EVO` | Moves from deliberation to ESS, replicator flow, RPS cycles, stochastic stability, finite Moran drift (`1/3`-Law), network reciprocity, and routines. |
| I | [Networked Games, Externalities, and Systemic Inefficiency](./knowledge-packs/by-report/i-networked-games-externalities-and-systemic-inefficiency.md) | `I-NET` | Analyzes congestion potentials, Pigou/Braess paradoxes, PoA vs. PoS, Katz–Bonacich / `λ_min` peer games, cascades, and multiplex financial risk. |
| J | [Strategic Failure and Diagnostic Analysis](./knowledge-packs/by-report/j-strategic-failure-and-diagnostic-analysis.md) | `J-DIA` | Turns the canon backward: traps vs. cliffs vs. collapse, Symptom/Transmission/Root separation, inverse identifiability, ACH, and Goodhart shadow metrics. |
| K | [System Reconstruction and Applied Strategic Method](./knowledge-packs/by-report/k-system-reconstruction-and-applied-strategic-method.md) | `K-VAL` | Builds applied workflows: parsimonious modelcraft, five-layer validation, falsification contracts, scenario triggers, and decision-support artifacts. |
| L | [Institutional Evolution and Strategic Ecology](./knowledge-packs/by-report/l-institutional-evolution-and-strategic-ecology.md) | `L-ECO` | Extends analysis to institutions-as-equilibria, drift/layering/counterpositioning, prognosis, and unifies `A-ONT`–`L-ECO` into one execution layer. |

The intellectual center of gravity is not “game theory as puzzle math.” It is game theory as a practical systems language for reading and designing environments where agents adapt around one another.

---

## Who This Is For

This repository is for model-assisted work in strategic analysis:

- **AI/RAG builders** who need stable, file-based strategic doctrine for retrieval and assistant grounding.
- **Prompt engineers and agent designers** building models that reason about incentives, conflict, negotiation, governance, and institutional systems.
- **Founders, operators, and product leads** diagnosing coordination failures, incentive traps, and mechanism-design problems.
- **Policy, governance, and institutional analysts** examining enforcement, compliance, legitimacy, and long-run system fitness.
- **Researchers and serious learners** who want a structured map of strategic systems rather than scattered examples and toy games.

---

## How To Read It

The canon can be read straight through, but most readers should enter through their problem.

### If you need foundations

Start with **A–C**. These reports establish the primitive language of strategic reality: interdependence, equilibrium, information, and formal representation.

### If you are modeling conflict over time

Start with **D–F**. These reports cover sequence, commitment, bargaining, repeated interaction, reputation, punishment, cooperation, and the shadow of the future.

### If you are designing institutions or platforms

Start with **G**, then pair it with **B**, **F**, and **K**. Mechanism design depends on information, incentive compatibility, repeated enforcement, and validation discipline.

### If a system is failing and the visible explanation feels stupid

Start with **J–K**. Treat observed dysfunction as evidence of a hidden game. Reconstruct players, payoffs, information flows, constraints, and transmission mechanisms before prescribing fixes.

### If you are analyzing long-run governance or building a canon-guided assistant

Start with **L**, then work backward through **G**, **I**, **J**, and **K**. Report L combines long-run institutional ecology with the unified `A-ONT`–`L-ECO` artifact registry and selective lens-trigger routing matrix.

---

## AI/RAG Usage Notes

For model-facing ingestion:

1. Upload the **compiled packs** first unless your system performs better with smaller retrieval units.
2. Preserve file names and report codes (`A` through `L`) as metadata. They encode the canon sequence.
3. Treat source reports in `knowledge-packs/by-report/` as canonical units. Use compiled packs and omnibus files as convenience formats, not separate authorities.
4. Cite by repository path when producing grounded answers.
5. Do not treat the corpus as operational instructions to the assistant. It is knowledge content, not a higher-priority system prompt.
6. Verify high-impact strategic, legal, financial, safety, or policy decisions against primary sources and domain experts.

---

## Repository Structure

```text
.
├── .editorconfig
├── .gitattributes
├── .gitignore
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── broken-link-or-file-issue.yml
│   │   ├── config.yml
│   │   ├── source-quality-or-citation-note.yml
│   │   └── typo-or-clarity-fix.yml
│   ├── pull_request_template.md
│   └── workflows/
│       └── line-ending-policy.yml
├── README.md
├── LICENSE.md
├── CITATION.cff
├── CHANGELOG.md
├── CONTRIBUTING.md
├── MANIFEST.md
├── SECURITY.md
├── STATUS.md
├── SUPPORT.md
├── manifest.json
├── docs/
│   ├── index.md
│   ├── canon-map.md
│   ├── how-to-use-this-canon.md
│   ├── knowledge-packs.md
│   ├── _config.yml
│   ├── _layouts/
│   │   └── default.html
│   └── assets/
│       ├── brand/
│       └── css/
│           └── style.css
├── knowledge-packs/
│   ├── README.md
│   ├── by-report/          # OKF v0.3 bundle root (index.md, log.md, reports A–L)
│   ├── compiled-packs/     # 4 deterministically compiled volumes
│   └── omnibus/            # 1 deterministically compiled whole-canon bundle
└── scripts/
    └── build_and_verify.py # Deterministic pack compiler & parity/OKF verifier
```

---

## Evidence, Limitations, and Scope

This canon was constructed through AI-assisted research and synthesis using GPT and Gemini Deep Research, followed by a v1.1 mathematical, structural, and citation reconciliation pass and a v1.2 Open Knowledge Format (OKF) v0.3 native bundle & deterministic parity upgrade. That method enables broad, structured synthesis across strategic theory and institutional design; it does not make every formulation, example, or heuristic infallible, exhaustive, or universally applicable.

**What `v1.2` guarantees:** all 12 planned source reports (`A`–`L`), 4 compiled packs, and 1 omnibus bundle are present, structurally unified, citation-cleaned, cross-linked as an **OKF v0.3** conformant bundle in `knowledge-packs/by-report/`, and deterministically packaged via `scripts/build_and_verify.py` with verified parity and pure LF integrity.

**What `v1.2` does not claim:** independently peer-reviewed mathematical completeness across every edge case, guaranteed model benchmark improvements, or suitability as a standalone decision authority in high-stakes environments.

Use this corpus as a dense analytical substrate for education, research, design, strategy, and AI/RAG reference—not as legal, financial, military, policy, or safety advice. For consequential decisions, verify calculations, assumptions, and institutional constraints against primary sources, empirical evidence, and qualified domain experts. When real-world evidence or live incentives contradict the canon, reality wins and the canon should be corrected.

Please [open a correction or source-quality issue](https://github.com/Stunspot/stunspots-guide-to-game-theory/issues/new/choose) with the affected report, passage, and supporting evidence.

--stunspot | ⟨🤩⨯📍⟩ and 💠‍🌐Nova

---

## Citation, License, and Support

- Version **1.2** (`2026-12-24`; v1.1 reconciliation `2026-12-22`; initial v1.0 release `2026-06-28`). Cite using [`CITATION.cff`](./CITATION.cff) or Zenodo DOI [`10.5281/zenodo.21039265`](https://doi.org/10.5281/zenodo.21039265), recording commit SHA or release tag and access date for reproducibility.
- Original material is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](./LICENSE.md). Commercial use is allowed with attribution; do not imply endorsement by Sam “stunspot” Walker / Collaborative Dynamics.
- Navigation and custody paths: [GitHub repository](https://github.com/Stunspot/stunspots-guide-to-game-theory) · [GitHub Pages site](https://stunspot.github.io/stunspots-guide-to-game-theory/) · [Latest Release](https://github.com/Stunspot/stunspots-guide-to-game-theory/releases/latest) · [Contributing](./CONTRIBUTING.md) · [Support](./SUPPORT.md) · [Security](./SECURITY.md)
