---
type: Playbook
title: "K. System Reconstruction and Applied Strategic Method — Modeling Workflow, Validation, and Decision Support"
description: "Converts forensic diagnosis into applied modeling workflows via parsimonious modelcraft, counterfactual lever comparison, five-layer validation, falsification contracts, Progressive Disclosure of Uncertainty, and revision triggers."
tags:
  - game-theory
  - strategic-systems
  - validation
  - modeling-workflow
  - decision-support
  - falsification
  - k-val
status: stable
generated:
  by: "team:collaborative-dynamics"
  at: "2026-12-22T09:30:00Z"
verified:
  - by: "process:cd-canon-v1.1-reconciliation"
    at: "2026-12-22T09:30:00Z"
sources:
  - id: canon-a-ont
    resource: "/a-the-geometry-of-strategic-conflict.md"
    title: "A. The Geometry of Strategic Conflict — An Ontology of Incentives, Interdependence, and Equilibrium"
  - id: canon-b-epi
    resource: "/b-equilibrium-and-information.md"
    title: "B. Equilibrium and Information — Stability, Beliefs, and Strategic Knowledge Systems"
  - id: canon-c-rep
    resource: "/c-strategic-representation-and-formalization.md"
    title: "C. Strategic Representation and Formalization — Modeling Strategic Reality with Matrices, Trees, Information Sets, and Type Spaces"
  - id: canon-d-seq
    resource: "/d-sequential-strategy-and-dynamic-commitment.md"
    title: "D. Sequential Strategy and Dynamic Commitment — Timing, Credibility, and Subgame Structure"
  - id: canon-e-brg
    resource: "/e-bargaining-coalition-pressure-and-surplus-division.md"
    title: "E. Bargaining, Coalition Pressure, and Surplus Division — Strategic Settlement Under Conflict and Mutual Dependence"
  - id: canon-f-rep
    resource: "/f-repeated-interaction-reputation-and-the-shadow-of-the-future.md"
    title: "F. Repeated Interaction, Reputation, and the Shadow of the Future — Cooperation, Punishment, and Relational Stability"
  - id: canon-g-mec
    resource: "/g-mechanism-design-and-institutional-engineering.md"
    title: "G. Mechanism Design and Institutional Engineering — Designing Rules So Incentives Produce Desired Outcomes"
  - id: canon-h-evo
    resource: "/h-evolutionary-and-population-game-dynamics.md"
    title: "H. Evolutionary and Population Game Dynamics — Strategy Without Deliberation"
  - id: canon-i-net
    resource: "/i-networked-games-externalities-and-systemic-inefficiency.md"
    title: "I. Networked Games, Externalities, and Systemic Inefficiency — Coordination Failure, Congestion, and the Price of Anarchy"
  - id: canon-j-dia
    resource: "/j-strategic-failure-and-diagnostic-analysis.md"
    title: "J. Strategic Failure and Diagnostic Analysis — Hidden Incentives, Fragility, and System Reconstruction"
  - id: zenodo-canon
    resource: "https://doi.org/10.5281/zenodo.21039265"
    title: "Stunspot's Guide to Game Theory (Zenodo archive)"
    author: "human:stunspot"
  - id: primary-anchor-bibliography
    resource: "Curated Primary Anchor Bibliography in Report K (8 canonical works)"
    title: "Primary Anchor Bibliography"
x-cd-canon: "Stunspot's Guide to Game Theory"
x-cd-canon-version: "1.2"
x-cd-report-code: "K"
x-cd-artifact-id: "K-VAL"
x-cd-volume: "Volume 4. K-L — Diagnostic and Execution Layers"
x-cd-tier: "Tier 3"
---

# K. System Reconstruction and Applied Strategic Method — Modeling Workflow, Validation, and Decision Support

## 1. Abstract

Report K opens **Volume IV (Diagnostic and Execution Layers)** by turning [Report J](./j-strategic-failure-and-diagnostic-analysis.md)'s forensic diagnosis into an executable, falsifiable, decision-ready strategic model. Real-world strategic modeling fails at two opposite extremes: under-specified stories that hide behind fluent prose, and over-fitted simulations that collapse into pseudo-precision. Synthesizing controlled omission (**Gabaix & Laibson 2008**; **Rubinstein 2012**), the **Second Rendering Rule**, counterfactual intervention comparison, a **five-layer validation hierarchy** (Face, Internal/Mathematical, Cross-Model, External/Historical, and Out-of-Sample Predictive), Lakatosian and strategic-expert falsification, and **decision-support artifacts with Progressive Disclosure of Uncertainty**, Report K equips assistants with the `K-VAL` Reconstruction, Validation & Decision-Support Packet.

---

## 2. Inherited Foundations

- **From Reports A–C (`A-ONT`, `B-EPI`, `C-REP`):** Strategic primitives, epistemic regimes, controlled omission, fractured-coalition boundaries, and representational translation across matrices, trees, type spaces, and state-transition models.
- **From Reports D–I (`D-SEQ`, `E-BRG`, `F-REP`, `G-MEC`, `H-EVO`, `I-NET`):** Domain mechanisms for sequential credibility, bargaining leverage, repeated relational enforcement, mechanism design, population dynamics, and networked externalities.
- **From [Report J](./j-strategic-failure-and-diagnostic-analysis.md) (`J-DIA`):** Systemic-state classification (Trap / Metastable / Collapse), triadic layer separation, ACH competing-hypothesis ranking, Goodhart-aware telemetry, and candidate minimal levers.

Report K governs the bridge from **diagnosis** (*what hidden game explains the failure?*) to **validated intervention** (*how do we model, test, compare, communicate, and monitor the fix without fooling ourselves?*).

---

## 3. Useful Modelcraft: Seven Properties and Controlled Omission

An applied strategic model is not judged by how many equations or variables it packs in; it is judged by whether it clarifies a real decision under unavoidable abstraction loss. Adapting **Gabaix and Laibson (2008)**, a decision-grade strategic model balances seven properties:

1. **Parsimony:** Minimal free parameters—never add an extra player, type, or payoff parameter unless it moves a load-bearing equilibrium prediction.
2. **Tractability:** Simple enough to solve transparently, check algebraically, and inspect comparative statics.
3. **Conceptual Insightfulness:** Exposes *why* the mechanism works (e.g., which unilateral deviation penalty traps actors).
4. **Generalizability:** Transfers cleanly across nearby regimes without collapsing on minor parameter perturbations (Wilson Doctrine).
5. **Falsifiability:** Commits upfront to observable patterns that would **disprove** the model.
6. **Empirical Consistency:** Matches documented behavior, historical shocks, and institutional constraints.
7. **Predictive Precision:** Sharp enough to rank candidate interventions and define concrete operational trigger thresholds.

### The Abstraction Trade-Off in Applied Reconstruction
Remember [Report C](./c-strategic-representation-and-formalization.md)'s **Standard of Controlled Omission** and **abstraction pathologies**: adding detail does not monotonically improve accuracy. An over-parameterized model can fit every historical quirk while predicting future interventions horribly. Lock three abstraction boundaries explicitly before running comparative statics:
- **Player Granularity:** Keep unitary unless internal coalition incentives or veto points (`E-BRG`, `J-DIA`) alter the target lever.
- **Action & Time Granularity:** Use discrete moves for qualitative dominance/credibility traps; move to continuous choices or state transitions whenever marginal pricing, congestion convexity, or gradual accumulation drives the outcome.
- **Second Rendering Parity:** Re-render every high-stakes model in a second form (e.g., Normal → Extensive, Static → Repeated, Unitary → Two-Level) to confirm that the recommended intervention does not vanish under a different camera angle.

---

## 4. Comparing Candidate Interventions Counterfactually

An intervention is valid only if it alters the equilibrium **after** rational or adaptive agents re-optimize around the new rule. Compare candidate levers systematically across five criteria:

| Evaluation Criterion | Core Strategic Question | Failure Mode If Skipped |
|---|---|---|
| **1. Equilibrium Shift** | Does the new rule make the desired action a best response (or narrow the bad basin)? | Cosmetic compliance; agents route around the patch |
| **2. Exploitability & Adaptation** | How will adversarial, Sybil, or Goodhart-optimizing agents game the new rule? | New Nash trap worse than the original problem |
| **3. Transition & Tipping Cost** | Can the system cross the switching threshold without stalling or collapsing mid-flight? | Good steady state unreachable from today's starting point |
| **4. Reversibility & Shock Valves** | If assumptions prove wrong, can the lever be adjusted or rolled back cleanly? | Brittle lock-in under unforeseen regime shifts |
| **5. Operational Attachment** | Do live data preconditions, legal authority, and operator workflows actually support it? | Mechanism sits inert on paper (`G-MEC`, `J-DIA`) |

### Simulation, Wargaming, and Digital Twins (When Earned)
When analytic closed-form models hit multi-agent, nonlinear, or network complexity (e.g., supply-chain ramping limits, multiplex financial shocks, or multi-stage auctions), pair the minimal analytic core with **stress-testing environments**:
- **Tabletop Strategic Wargames:** Reveal human Level-k heuristics, coalition vetoes, and relational hesitations (such as suppliers refusing to hire for transient demand surges) that sterile equations omit.
- **Controlled Micro-Pilots / Natural Experiments:** Generate genuine **off-equilibrium trajectory data** that resolves [Report J](./j-strategic-failure-and-diagnostic-analysis.md)'s inverse identifiability problem before system-wide rollout.
- **Validated Digital Twins:** Data-driven operational replicas updated with live telemetry—valuable strictly when their behavioral assumptions are calibrated against historical shocks rather than assumed static.

---

## 5. The Five-Layer Validation Hierarchy

A model fit to steer real money, policy, or governance must pass **five distinct layers of validation**—not merely look elegant on a whiteboard:

| Validation Layer | Core Verification Question | Primary Failure Caught | Concrete Verification Method |
|---|---|---|---|
| **1. Face Validity** | Do domain operators recognize the players, moves, payoffs, and constraints? | Ivory-tower misrepresentation of real workflows | Structured adversarial walkthrough with frontline operators |
| **2. Internal / Mathematical Validity** | Are every payoff matrix, dominance check, equilibrium calculation, and boundary condition algebraically exact? | Arithmetic slips, missing spectral/domain conditions, non-SPE bluffs | Independent re-derivation, extreme-value boundary tests, sensitivity sweeps |
| **3. Cross-Model Validity** | Do two distinct representations (e.g., formal tree vs. agent simulation) agree on the lever's sign and mechanism? | Artifact of one modeling convenience or discretization | **Second Rendering Rule** (`C-REP`) & multi-model parity check |
| **4. External / Historical Validity** | Does the model retrodict documented shocks, tipping points, or anchor cases without arbitrary post-hoc utility tweaks? | Curve-fitting / narrative substitution | Out-of-context historical shock replay & ACH disconfirmation |
| **5. Out-of-Sample Predictive Validity** | Do pre-committed prospective predictions hold on fresh data or pilot rollouts? | Overfitting, regime drift, and unmodeled adaptation | Pre-registered pilot metrics, holdout periods, and trigger audits |

### Falsification and Non-Manipulable Expert Claims
Following **Lakatos (1970)**, a stronger strategic model must corroborate **novel empirical expectations** rather than endlessly patching anomalies with ad-hoc utility adjustments (*"they must have suddenly cared about prestige"*).

Moreover, strategic forecasting faces a subtle evaluation trap (**Olszewski & Sandroni 2008**; **Al-Najjar & Weinstein 2008**): an uninformed or self-interested expert can pass naive long-run statistical calibration tests by issuing cleverly hedged or randomized probabilistic forecasts. Defensible strategic validation therefore requires **pre-committed, finite-horizon discriminating tests**—explicitly stating *before* rollout what observable signal (in both target metrics and unincentivized shadow metrics) will **falsify** the model and trigger revision.

---

## 6. Decision-Support Artifacts and Uncertainty Communication

Decision-makers rarely act on raw game trees; they act on structured **decision-support artifacts** that make incentives, trade-offs, and uncertainty unmistakable without burying judgment in jargon.

### Core Decision-Support Suite
1. **Actor–Incentive Map:** Concise table naming every load-bearing player (split where fractured), their true payoff drivers, outside options, and veto power.
2. **Equilibrium & Lever Comparison Matrix:** Side-by-side comparison of Status Quo vs. 2–3 candidate interventions across equilibrium shift, exploit surface, reversibility, and workflow fit.
3. **Scenario Narratives (Baseline / Upside / Downside):** Explicit structural branches—replacing illusory single-point forecasts with clearly articulated assumptions and causal pathways.
4. **Progressive Disclosure of Information (PDI):** Present the executive recommendation, key structural trade-off, and **concrete decision triggers** first (e.g., *"If verified complaint rate exceeds 2.5% or supplier lead time crosses 14 days for two consecutive weeks, activate dual-source contingency B"*), keeping full matrices, parameter sweeps, and ACH tables cleanly accessible on drill-down.

### Monitoring, Shadow Metrics, and Pre-Committed Revision Rules
Deployment does not end modeling—because agents adapt to the new game (`A-ONT`, `G-MEC`). Every intervention packet must specify:
- **Primary Operational Indicators** (specific, measurable, time-bound outcomes).
- **Decoupled Shadow Metrics** (blind spot checks immune to Goodhart gaming of the primary KPI).
- **Pre-Committed Revision & Kill Triggers** (exact empirical thresholds that halt rollout, adjust parameters, or escalate to human governance *before* failure compounds).

---

## 7. Twelve-Step Applied Strategic Method (End-to-End Workflow)

1. **Anchor the Decision Question:** Name the decision-maker, authority scope, stakes, and reversibility.
2. **Ingest the Forensic Diagnosis (`J-DIA`):** Import systemic state (Trap / Metastable / Collapse), Symptom–Transmission–Root map, and top ACH hypotheses.
3. **Lock Controlled Omission (`C-REP`):** Define minimal player boundaries (unitary vs. fractured), action granularity, and explicit institutional rules.
4. **Build the Primary Minimal Model:** Formalize in the most revealing representation (Matrix, Tree, Type Space, Population, or Network).
5. **Verify Internal Math:** Check every dominance relation, equilibrium calculation, discount threshold, spectral bound, and impossibility constraint.
6. **Execute the Second Rendering Rule:** Re-express in an alternative form to test whether hidden timing, coalition, or informational effects break the conclusion.
7. **Design 2–3 Candidate Minimal Levers:** Derive levers strictly from the reconstructed game's binding constraints—never from generic intuition.
8. **Red-Team Post-Intervention Adaptation:** Stress-test each lever against rival best responses, Sybil/collusion gaming, Goodhart drift, and workflow friction.
9. **Stress-Test via Simulation / Pilot (When Stakes Warrant):** Compare scenarios across baseline, upside, and downside shocks; run small off-equilibrium pilots when identifiability is weak.
10. **Lock Falsification Criteria:** State upfront which concrete observables would refute the model.
11. **Package via Progressive Disclosure (`K-VAL`):** Deliver concise executive recommendation, scenario bands, explicit trigger thresholds, and drill-down appendix.
12. **Monitor & Revise:** Track primary + shadow metrics post-deployment and execute pre-committed revision rules when triggers fire.

---

## 8. Failure Modes and Repair Table

| Failure Mode | Mechanism | Analytical Distortion | Canon Repair Move |
|---|---|---|---|
| **Pseudo-Precision Overfitting** | Building elaborate 50-parameter simulations to match past noise | Fragile forecasts that shatter on first regime shift | Start with a parsimonious Gabaix–Laibson core; add complexity only when it changes a decision |
| **Single-Point Forecast Illusion** | Reporting one crisp equilibrium number without uncertainty bands | Induces false leadership confidence and hides tail cliffs | Deliver Baseline / Upside / Downside scenarios with explicit trigger thresholds |
| **Post-Hoc Utility Patching** | Inventing new preference terms whenever a prediction misses | Renders the model unfalsifiable (degenerative Lakatosian program) | Lock falsification criteria upfront; reject and rebuild when disconfirming observables appear |
| **Unvalidated Black-Box Twin** | Trusting an agent simulation whose equations and behavioral rules were never verified | Shipping garbage-in-garbage-out recommendations disguised as engineering | Require all five validation layers—especially Internal Math and Cross-Model parity |
| **Static Post-Launch Neglect** | Stopping analysis once the new policy or mechanism ships | Missing adaptive gaming, Goodhart drift, and endgame decay | Attach decoupled **shadow metrics** and pre-committed revision triggers to every launch |
| **Authority / Model Mismatch** | Designing levers the commissioning decision-maker lacks authority to enact | Elegant memos with zero real-world leverage | Audit decision rights and ratification boundaries (Step 1) before optimizing levers |

---

## 9. Operational Doctrine for Strategic Analysis

1. **Match Model Weight to Decision Stakes:** Do not build a 12-stage simulation for a reversible minor choice; do not rely on a napkin sketch for an irreversible structural reform.
2. **Never Ship Unverified Math:** Re-derive every payoff comparison, threshold inequality, and sensitivity boundary before writing recommendations.
3. **Always Compare Against a Do-Nothing / Rival-Adaptation Baseline:** Evaluate every intervention against how rivals will *best-respond* once the rule changes, not against a frozen status quo.
4. **Separate What Is Estimated from What Is Structural Unknown:** Mark parameter uncertainty separately from missing players, unverified types, or endogenous rule shifts.
5. **Pre-Commit Kill and Revision Triggers:** A plan without explicit falsification thresholds and shadow metrics is an advocacy document, not decision support.

---

## 10. Assistant Imitation Patterns

### Pattern 1: Progressive Disclosure with Explicit Triggers & Shadow Metrics
- **Naive:** *"Our game-theoretic model predicts that switching to a tiered usage fee will increase net retention by 14.3% next year with high certainty."*
- **Canon-Disciplined:** *"Recommendation: pilot a two-tier usage structure on `15%` of new accounts first rather than an all-at-once cutover. **Strategic trade-off:** tiered pricing mitigates heavy-user congestion (`I-NET`) and screens willingness-to-pay (`G-MEC`), yet risks competitive undercutting if our closest rival keeps flat pricing (`D-SEQ`). **Scenario bands:** Baseline `+6–10%` net revenue; Downside `-4%` if mid-tier churn spikes. **Falsification & trigger rule:** halt expansion and adjust tier ceilings if 60-day pilot churn exceeds baseline by `> 2.0` percentage points or if shadow telemetry (support downgrade inquiries and API-throttling workarounds) rises `> 15%`."*

### Pattern 2: Enforcing Cross-Model & Internal Validation Before Launch
- **Naive:** *"Our multi-agent simulation showed the new marketplace reputation score reduced spam by 80%, so we're ready to deploy globally."*
- **Canon-Disciplined:** *"Before global rollout, pass two missing validation layers (`K-VAL`): (1) **Cross-model audit**—did the simulation test adversarial **Sybil account farming** and **seller collusion** (`G-MEC`), or only static non-adapting spammers? (2) **Controlled micro-pilot**—run a regional A/B release with decoupled shadow metrics (blind manual review of top-ranked listings) to verify that sellers do not game the new reputation formula faster than automated filters detect."*

---

## 11. RAG-Ready Artifacts

### Reconstruction, Validation & Decision-Support Packet (`K-VAL`)

| Field | Allowed Values / Format | Operational Purpose |
|---|---|---|
| `decision_context` | Owner, authority scope, stakes, reversibility | Ensures candidate levers are actually enactable |
| `abstraction_spec` | Primary form + controlled omission + Second Rendering parity | Prevents representational blind spots and pseudo-precision |
| `lever_comparison` | Status Quo vs. 2–3 minimal levers across shift, gaming, transition, reversibility | Evaluates interventions post-adaptation |
| `validation_stack` | Status across Face / Internal-Math / Cross-Model / External / Predictive | Exposes unverified claims before launch |
| `falsification_contract` | Concrete disconfirming observables + pilot design | Prevents post-hoc goalpost moving |
| `pdi_triggers_and_shadows` | Scenario bands + quantitative action triggers + decoupled shadow metrics | Enables disciplined governance after deployment |

### Model Readiness Checklist
1. Does the decision-maker actually hold authority to pull the proposed lever?
2. Has every payoff, threshold, and equilibrium been algebraically checked (**Internal Validity**) and cross-checked in a second representation (**Cross-Model Validity**)?
3. Have we red-teamed how rivals or insiders will **adapt and game** the intervention after rollout?
4. Are uncertainty bands, **explicit action triggers**, and **falsification conditions** stated plainly?
5. Are **shadow metrics** wired in to catch Goodhart contamination post-launch?

---

## 12. Boundary Discipline & Canon Continuity

| Concept | Report K Treatment | Deepened In |
|---|---|---|
| Representational Camera & Controlled Omission | Applied inside end-to-end modeling workflow | **[Report C](./c-strategic-representation-and-formalization.md)** (Strategic Representation and Formalization) |
| Forensic Diagnosis & ACH Matrix | Ingested as Step 2 input (`J-DIA`) | **[Report J](./j-strategic-failure-and-diagnostic-analysis.md)** (Strategic Failure and Diagnostic Analysis) |
| Long-Run Institutional Fitness, Drift, Succession & Full Canon Execution | Hands off validated single-intervention packets (`K-VAL`) | **[Report L](./l-institutional-evolution-and-strategic-ecology.md)** (Institutional Evolution and Strategic Ecology) |

**Scope Limits:** Applied modeling loses traction when decision authority is absent, preferences shift chaotically under acute crisis or symbolic politics, or rapid endogenous rule-rewriting outruns validation cycles—handing off to [Report L](./l-institutional-evolution-and-strategic-ecology.md)'s long-run ecological lens.

---

## 13. Source Conflict Map

- **Strict Deductive Formalism vs. Pragmatic Decision Engineering:** Academic game theory rewards airtight proofs under strong assumptions; executive and policy decisions require timely choices under radical uncertainty where exact equilibria are intractable. **Canon Integration:** Preserve deductive rigor in **Internal Validity** (never ship broken math), while scoping models parsimoniously and using controlled pilots, scenario bands, and trigger rules to navigate residual structural uncertainty.
- **Simulation Richness vs. Analytic Transparency:** Agent-based models and digital twins capture heterogeneity and network details that closed-form math misses, yet easily conceal bugs and brittle tuning. **Canon Integration:** Require every simulation or digital twin to be anchored by a transparent parsimonious core model (**Cross-Model Validity**) that explains the mechanism in plain causal terms.

---

## 14. Doctrine Capsule

1. A good applied model is a **decision instrument**, not a 1:1 replica—govern abstraction by controlled omission and Gabaix–Laibson parsimony.
2. Always evaluate candidate levers **post-adaptation**, after rivals and insiders best-respond to the new rules.
3. Enforce the **Second Rendering Rule** before trusting any consequential recommendation.
4. Validate across all five layers: **Face, Internal/Mathematical, Cross-Model, External/Historical, and Out-of-Sample Predictive**.
5. Lock **falsification criteria upfront** so anomalies force model revision rather than post-hoc utility excuses.
6. Communicate uncertainty via **Scenario Narratives** and **Progressive Disclosure**—lead with decision trade-offs and quantitative action triggers, never single-point illusions.
7. Pair every live KPI with **decoupled shadow metrics** and **pre-committed kill/revision rules**.
8. Match analytical depth to stakes and reversibility—lightweight checks for reversible tweaks, full pilots and red-teaming for irreversible reforms.

---

## 15. What Report K Gives the Canon

Report K supplies the **Applied Modeling & Validation Workbench**: converting [Report J](./j-strategic-failure-and-diagnostic-analysis.md)'s forensic diagnosis into verified, falsifiable, trigger-governed decision support (`K-VAL`). [Report L](./l-institutional-evolution-and-strategic-ecology.md) now closes Volume IV and the entire canon—expanding to **long-run institutional evolution and strategic ecology**, and uniting Reports A through K into **one coherent runtime execution and governance architecture**.

---

## Primary Anchor Bibliography

- Lakatos, I. (1970). "Falsification and the Methodology of Scientific Research Programmes." In I. Lakatos & A. Musgrave (Eds.), *Criticism and the Growth of Knowledge* (pp. 91–196). Cambridge University Press.
- Kreps, D. M. (1990). *Game Theory and Economic Modelling*. Oxford University Press.
- Heuer, R. J., Jr. (1999). *Psychology of Intelligence Analysis*. Center for the Study of Intelligence, CIA.
- Al-Najjar, N. I., & Weinstein, J. (2008). "Comparative Testing of Experts." *Econometrica*, 76(3), 541–559; and Olszewski, W., & Sandroni, A. (2008). "Manipulability of Future-Independent Tests." *Econometrica*, 76(6), 1437–1466.
- Gabaix, X., & Laibson, D. (2008). "The Seven Properties of Good Models." In A. Caplin & A. Schotter (Eds.), *The Foundations of Positive and Normative Economics: A Handbook* (pp. 292–299). Oxford University Press.
- Rubinstein, A. (2012). *Economic Fables*. Open Book Publishers.
- Sargent, R. G. (2013). "Verification and Validation of Simulation Models." *Journal of Simulation*, 7(1), 12–24.
- Spiegelhalter, D., Pearson, M., & Short, I. (2011). "Visualizing Uncertainty About the Future." *Science*, 333(6048), 1393–1400.
