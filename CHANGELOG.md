# Changelog

## v1.2 — 2026-12-24

Open Knowledge Format (OKF) v0.3 native bundle adoption, inter-report concept graph cross-linking, and deterministic build/parity verification across all packs and manifests.

- **OKF v0.3 Native Knowledge Bundle (`knowledge-packs/by-report/`):**
  - Established `knowledge-packs/by-report/` as the self-contained OKF v0.3 bundle root (`index.md` with `okf_version: "0.3"`, `title`, `description`, `license: CC-BY-4.0`, and `x-cd-*` canon identifiers; `log.md` chronological update history without frontmatter).
  - Kept `compiled-packs/` and `omnibus/` strictly outside the OKF bundle root so OKF-aware agents never double-ingest derived packaging tiers.
  - Added conformant YAML 1.2 frontmatter (`type: Reference` for foundational/domain canons `A`–`I` and `type: Playbook` for diagnostic/validation/execution workflows `J`–`L`, plus `title`, `description`, `tags`, `status: stable`, `generated`, `verified`, internal canon `sources` provenance edges + Zenodo DOI + Primary Anchor Bibliography scope descriptors, and `x-cd-*` extension keys) to all 12 source reports (`A`–`L`).
  - Converted 107 standalone inter-report prose mentions across `A`–`L` into standard relative Markdown links (`./<slug>.md`), forming a traversable OKF v0.3 concept graph (61 frontmatter provenance edges + 107 body links).
  - Verified zero errors, zero warnings, and zero info findings under upstream `open-knowledge-format` `validate.py --strict` and clean indexing under `scan.py`.
- **Deterministic Build & Parity Enforcement (`scripts/build_and_verify.py`):**
  - Added `scripts/build_and_verify.py` (`--build` / `--check`) to deterministically regenerate `knowledge-packs/by-report/index.md`, all 4 `compiled-packs/*.md`, and `omnibus/knowledge-game-theory-omnibus.md` directly from the 12 canonical source reports—stripping YAML frontmatter cleanly, rewriting in-file links to GFM anchors (`#...`) and cross-volume links to `../by-report/...`, and enforcing pure LF (`\n`) line endings.
  - Reconciled all counts, verified KB sizes (`326 KB` source reports, `305 KB` compiled packs, `308 KB` omnibus), and version metadata (`v1.2`, `2026-12-24`) across `manifest.json`, `MANIFEST.md`, `CITATION.cff`, `STATUS.md`, `README.md`, `knowledge-packs/README.md`, and `docs/*.md`.
- **AI/Web Discovery & CI Automation Standards:**
  - Added `docs/llms.txt` (`llmstxt.org` index), root `AGENTS.md` (cross-harness agent contract), `context7.json` (deduplicated indexing rules), and `.zenodo.json` (`cc-by-4.0` archival metadata).
  - Added Schema.org `Dataset` JSON-LD, `rel="canonical"`, `rel="alternate"` (`llms.txt`), `jekyll-sitemap`, `docs/robots.txt`, and `.github/workflows/verify-canon.yml` CI verification gate.

## v1.1 — 2026-12-22

Comprehensive mathematical, game-theoretic, epistemic-hygiene, citation, packaging, and architectural unification pass across all 12 source reports, 4 compiled packs, omnibus, docs, and repository metadata.

- **Repository & Packaging Hygiene:**
  - Removed non-public editorial handoff file `COPY_CONTEXT.md` and duplicate `README copy.md`.
  - Synchronized `README.md`, `MANIFEST.md`, `manifest.json`, `CITATION.cff`, `STATUS.md`, `CONTRIBUTING.md`, `docs/*`, and `knowledge-packs/README.md` to v1.1 (`2026-12-22`) under `CC BY 4.0` while preserving Zenodo DOI `10.5281/zenodo.21039265`.
  - Updated `MANIFEST.md` with the complete file inventory (including `.editorconfig`, `.github/workflows/line-ending-policy.yml`, committed brand imagery, and `knowledge-packs/README.md`), clean compiled-pack labels, and accurate Zenodo archive references.
  - Cleaned raw `[[KNOWLEDGE] - ...]` link labels in `docs/knowledge-packs.md` and `knowledge-packs/README.md`, normalized all text files to pure LF (`\n`), and deterministically regenerated all 4 compiled packs and the omnibus with clean H1 titles and valid GFM TOC anchors.
- **Substantive Mathematical, Game-Theoretic & Continuity Repairs (Reports A–L):**
  - **Report A (`A-ONT`):** Added explicit cardinal (vNM) vs. ordinal utility distinction, strict vs. weak dominance, and verified `2 × 2` payoff matrices and mixed-strategy calculations for Prisoner's Dilemma, Matching Pennies, Battle of the Sexes, and static Entry Deterrence.
  - **Report B (`B-EPI`):** Fixed the CKR→Nash conflation (citing Aumann & Brandenburger 1995: CKR yields rationalizability, not NE), corrected the inverted Cho–Kreps **Beer–Quiche** punchline (Weak *does* drink Beer in the surviving pooling equilibrium; Intuitive Criterion eliminates Quiche-pooling), specified IPV/risk-neutrality bounds on first-price `b(v) = ((n-1)/n)v` bidding, clarified Rothschild–Stiglitz conditional separating non-existence and general-sum PPAD-completeness, fixed typo `"collapsess"`, and purged stray footnote lines.
  - **Report C (`C-REP`):** Added Kuhn's Theorem and Perfect Recall discipline, corrected the Electronic Mail Game's formal rendering (epistemic type space vs. finite mutual knowledge), removed unverified preprint percentage claims, and purged bizarre literal search-match citations (camera-angle psychology, e-waste junk drawers, webcam placement).
  - **Report D (`D-SEQ`):** Added verified Stackelberg vs. Cournot numerical proof (`(18, 9)` vs. `(16, 16)`), corrected the Contract-Enforcement Institution claim (creates a unique-SPE cooperation game, not a multi-equilibrium coordination game), fixed sequential complexity bounds (explicit trees solve in linear time vs. succinct PSPACE-hard games), repaired broken `### ---` heading, and corrected wrong numeric report references (`Report 11` → `Report J`).
  - **Report E (`E-BRG`):** Derived and verified the general asymmetric Rubinstein formula `x*_1 = (1 - δ_2)/(1 - δ_1 δ_2)`, clarified positive affine invariance for Nash Bargaining, added horizontal coalition theory (**The Core**, empty-core majority-rule proof, **Shapley Value**), expanded **Hold-Up** alongside **Holdout**, and sharpened the Outside Option Principle.
  - **Report F (`F-REP`):** Corrected the **Friedman (1971) Nash Reversion vs. Fudenberg–Maskin (1986) Minmax Folk Theorem** conflation, added verified Prisoner's Dilemma threshold `δ ≥ (T - R)/(T - P) = 0.5`, spelled out WRP asymmetric penance, grounded algorithmic tacit collusion in Calvano et al. (2020), and purged vendor-blog procurement stats.
  - **Report G (`G-MEC`):** Fixed mangled markdown subscript syntax (`theta*-i`), added **Myerson's Lemma**, explicit **VCG real-world caveats** (Ausubel–Milgrom), exact **Gibbard–Satterthwaite** ordinal/no-transfer scope, **Revenue Equivalence** symmetry condition plus verified Myerson optimal reserve math (`1/3 → 5/12`), **Roth (1982)** two-sided matching impossibility, and purged automotive ECU/clinical-screening search detritus.
  - **Report H (`H-EVO`):** Fixed the **Nowak `1/3`-Law** error (applies to `2 × 2` coordination games such as repeated TFT vs. AllD, NOT one-shot PD, and requires `x* < 1/3` meaning the mutant's basin of attraction exceeds `2/3`), added verified Hawk–Dove `p* = V/C` matrix and ESS proof, distinguished all three Rock–Paper–Scissors dynamical regimes (zero-sum Lyapunov orbits, good-RPS inward spiral, bad-RPS outward heteroclinic cycle), added **Ohtsuki et al. (2006) `b / c > k`** network reciprocity, and removed copy-paste procurement phrasing.
  - **Report I (`I-NET`):** Corrected Pigou wording (`33.3%` cost increase / `25%` avoidable waste), added verified **Braess's Paradox** diamond proof (`1.5 → 2.0`), fixed the PoA table mislabeling `(3 + √5)/2 ≈ 2.618` (weighted atomic affine congestion, vs. `5/2` unweighted Pure/Mixed/CCE), distinguished non-atomic (`Θ(d/ln d)`) vs. atomic (`d^{Θ(d)}`) polynomial PoA growth, added the spectral-radius gate `δ · λ_max(G) < 1` for Katz–Bonacich centrality, added Morris `q ≤ 1/2` and Kempe–Kleinberg–Tardos `1 - 1/e` bounds, fixed reversed Reports J/K cross-references, and removed all 5 stray footnote lines.
  - **Report J (`J-DIA`):** Purged crank preprints (`"Fiscal Epistemology"`, `"Synaptic Drift / 2048-Sample Paradox"`), personal-injury lawyer URLs, Scribd homework, and garbled DNS-for-supply-chains mashups; grounded Kodak properly in cannibalization and coalition-veto theory (Henderson; Lucas & Goh); sharpened inverse identifiability, ACH disconfirmation, and Goodhart/Campbell shadow metrics.
  - **Report K (`K-VAL`):** Removed 8 leaked personal-location references, removed rural water-pipe `"hydraulic convergence"` contamination, fixed `"evalualbe"` typo, removed duplicated sections and smashed single-paragraph glossary, and structured five-layer validation, strategic-expert falsification, and Progressive Disclosure decision support.
  - **Report L (`L-ECO`) & Execution-Layer Unification:** Removed kidney-injury nephrology citation leak (`"maladaptive remodeling / persistent inflammation"`), grounded institutional theory properly in North, Ostrom, Aoki, Greif & Kingston, Streeck & Thelen, Lubell, and Helmer, and rebuilt Report L to unify all 12 operational artifacts (`A-ONT` through `L-ECO`) into one three-tier runtime execution architecture with the **Strategic Lens-Trigger Routing Matrix**, **Five-Stage Execution Loop**, and **Strategic Decision-Delta Test**.
- **Citation Hygiene & Source Reconciliation:**
  - Purged 659 noisy Google-Docs Works Cited links (including Reddit, Scribd, Medium, Quora, Blogspot, vendor blogs, mismatched search hits, and 800+ fused/stray inline footnote numbers) and replaced them with curated, verifiable **Primary Anchor Bibliographies** across all 12 reports.

## v1.0 — 2026-06-28

Initial public release of *Stunspot's Guide to Game Theory*.

- Added 12 canonical source reports in `knowledge-packs/by-report/`.
- Added 4 compiled upload packs in `knowledge-packs/compiled-packs/`.
- Added 1 omnibus bundle in `knowledge-packs/omnibus/`.
- Added GitHub Pages navigation in `docs/`.
- Added manifest, citation, status, support, security, contribution, and issue-template files (`CITATION.cff` and Zenodo DOI `10.5281/zenodo.21039265`).
- Established the directory policy: `docs/` is navigation; corpus files live in `knowledge-packs/`.
