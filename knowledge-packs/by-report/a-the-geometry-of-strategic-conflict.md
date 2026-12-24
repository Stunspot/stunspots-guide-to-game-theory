---
type: Reference
title: "A. The Geometry of Strategic Conflict — An Ontology of Incentives, Interdependence, and Equilibrium"
description: "Establishes the ontological primitives of strategic interdependence: players, actions vs. strategies, ordinal vs. cardinal utility, dominance, best responses, four senses of equilibrium, and verified 2x2 canonical geometries."
tags:
  - game-theory
  - strategic-systems
  - ontology
  - equilibrium
  - dominance
  - utility
  - a-ont
status: stable
generated:
  by: "team:collaborative-dynamics"
  at: "2026-12-22T09:30:00Z"
verified:
  - by: "process:cd-canon-v1.1-reconciliation"
    at: "2026-12-22T09:30:00Z"
sources:
  - id: zenodo-canon
    resource: "https://doi.org/10.5281/zenodo.21039265"
    title: "Stunspot's Guide to Game Theory (Zenodo archive)"
    author: "human:stunspot"
  - id: primary-anchor-bibliography
    resource: "Curated Primary Anchor Bibliography in Report A (9 canonical works)"
    title: "Primary Anchor Bibliography"
x-cd-canon: "Stunspot's Guide to Game Theory"
x-cd-canon-version: "1.2"
x-cd-report-code: "A"
x-cd-artifact-id: "A-ONT"
x-cd-volume: "Volume 1. A-C — Foundations of Strategic Reality"
x-cd-tier: "Tier 1"
---

# A. The Geometry of Strategic Conflict — An Ontology of Incentives, Interdependence, and Equilibrium

## 1. Abstract

This report establishes the **ontological constitution** for *Stunspot's Guide to Game Theory* (the Strategic Systems Canon). It defines the foundational shift from isolated parametric optimization to recursive strategic interdependence. Synthesizing non-cooperative game theory from von Neumann and Morgenstern through Nash, Schelling, Selten, Harsanyi, and Aumann, Report A supplies the load-bearing primitives—players, actions, strategies, ordinal vs. cardinal utility, information structures, dominance, best-response correspondences, and equilibrium—together with verified canonical payoff geometries, failure-mode repairs, and the `A-ONT` Strategic Field Frame.

---

## 2. Executive Orientation & Foundational Thesis

Game theory is often caricatured as puzzle math for parlor games. In model-facing strategic analysis, it is something far more useful: an **ontology of interdependent systems**. When an AI assistant explains institutional failure, market competition, negotiation breakdown, or organizational dysfunction with vague motive-talk (*"they are irrational"*, *"management is greedy"*, *"the market panicked"*), it has failed to read the game underneath.

**Foundational Thesis:** *Strategic reality begins where isolated optimization fails. Outcomes are not merely chosen; they are jointly produced by interdependent agents whose incentives, beliefs, and actions recursively condition one another—so an incentive is never a standalone reward, only a best response inside a field of other choosers.*

---

## 3. The Ontological Shift: From Parametric Choice to Strategic Interdependence

Traditional decision theory models a **game against nature**: the environment is static or stochastic, but indifferent to the observer's reasoning. A farmer deciding when to plant based on a weather forecast optimizes against exogenous probabilities; the rain does not anticipate the farmer's schedule.

Strategic interaction begins when the environment contains other deliberating agents whose choices jointly determine payoffs. Uncertainty ceases to be merely **parametric** (ignorance or noise) and becomes **strategic** (no single agent controls the outcome, and every agent knows that every other agent is reasoning about them).

| Feature | Parametric Decision Theory | Strategic Game Theory (Non-Cooperative) |
|---|---|---|
| **Agent Focus** | Isolated optimizer facing an indifferent environment | Interacting agents whose choices mutually determine outcomes |
| **Event Probabilities** | Exogenous moves of Nature or fixed distributions | Endogenous consequences of mutual anticipation and play |
| **Recursive Reasoning** | Absent; the environment does not model the agent | Central; players model how others model them |
| **Core Analytical Problem** | Expected-value / expected-utility choice under risk | Mutual consistency of best responses under interdependence |
| **Canonical Example** | Choosing crop timing against rainfall forecasts | Setting a competitive price against a rival who watches your price |

This shift rewires how an analyst reads incentives. An agent does not have an unqualified incentive to *"cooperate"* or *"comply"*; an agent has an incentive to cooperate **if and only if** the expected utility of cooperating—after accounting for others' best responses and retaliatory or rewarding rules—meets or exceeds the utility of every available deviation.

---

## 4. Primitives of the Strategic Ontology

Non-cooperative game theory treats five elements as primitive building blocks. Every downstream report in the canon inherits these definitions without redefinition.

### Players and Agency
A **player** is an autonomous unit of decision-making equipped with preferences over outcomes and a set of feasible actions. Players need not be human individuals; they may be firms, states, bureaus, biological lineages, or software agents. Non-cooperative game theory practices **methodological individualism**: even when groups appear to cooperate, the theory demands an account of why each constituent agent has an individual incentive to uphold the arrangement without assuming costless external enforcement.

### Actions vs. Strategies
An **action** (`a_i`) is a discrete or continuous move taken at a single decision point (e.g., setting a price today or moving a rook). A **strategy** (`s_i`) is a **complete contingent plan** specifying which action player `i` will choose at *every* information set where player `i` might be called upon to move—including contingencies that never occur along the equilibrium path.
- A **pure strategy** picks one definite action at each information set.
- A **mixed strategy** (`σ_i`) assigns a probability distribution over pure strategies, capturing deliberate unpredictability or population-level heterogeneity.

### Material Payoffs vs. Utility (Ordinal vs. Cardinal)
A **payoff** is the raw material or observable outcome of play (dollars, territory, market share, prison years). **Utility** (`u_i`) is a numerical representation of player `i`'s preference ordering over outcomes.
- **Ordinal utility** ranks deterministic outcomes (`A ≻ B ≻ C`) and is invariant under any strictly increasing transformation; it suffices for pure-strategy dominance and deterministic best responses.
- **Cardinal (von Neumann–Morgenstern) expected utility** is required whenever risk, lotteries, or mixed strategies enter. It is invariant only under **positive affine transformations** (`a · u_i + b` with `a > 0`), because ratios of payoff differences govern risk aversion and mixed-strategy indifference.

Utility does not assume narrow selfishness. It readily encodes altruism, spite, fairness preferences, status costs, or internalized guilt—provided those preferences are stable enough across the modeled interaction to discipline predictions rather than serve as post-hoc excuses.

### Information Structure
The **information structure** specifies what players know when they act:
- **Perfect vs. Imperfect Information:** Whether every prior move is observable (chess) or some moves are hidden or simultaneous (poker, sealed bids).
- **Complete vs. Incomplete Information:** Whether the game's payoff functions and player types are commonly known, or players face uncertainty about opponents' hidden costs, valuations, or motives.

### Best Responses, Dominance, and Equilibrium
Given opponents' strategy profile `s_-i`, player `i`'s **best-response correspondence** `BR_i(s_-i)` is the set of strategies maximizing `u_i(s_i, s_-i)`.
- **Strict Dominance:** Strategy `s_i` strictly dominates `s'_i` if `u_i(s_i, s_-i) > u_i(s'_i, s_-i)` for *every* possible opponent profile `s_-i`. Rational players never play strictly dominated strategies; iteratively removing them (**IESDS**) solves dominance-solvable games without assuming equilibrium conjectures.
- **Weak Dominance:** Strategy `s_i` weakly dominates `s'_i` if it is always at least as good and strictly better against at least one `s_-i`. Unlike strict dominance, the order of eliminating weakly dominated strategies can alter surviving outcomes.
- **Nash Equilibrium (NE):** A strategy profile `s*` (pure or mixed) such that `s*_i ∈ BR_i(s*_-i)` for every player `i`—no player can strictly improve expected utility by deviating unilaterally.

---

## 5. Four Senses of Equilibrium and Four Analytical Registers

Treating Nash equilibrium as a magical prophecy causes half the bad criticism—and half the bad application—of game theory. Keep its **four senses** distinct:
1. **Mathematical Fixed Point:** The intersection of best-response correspondences (guaranteed to exist in mixed strategies for every finite game by Nash's 1950/1951 theorem via Kakutani/Brouwer fixed points).
2. **Behavioral Prediction:** A candidate rest-state toward which rational or adapting agents may converge under stable rules and sufficient learning.
3. **Diagnostic Resting Point:** An explanation for why a dysfunctional pattern (price war, arms race, bureaucratic corruption) persists—because unilateral deviation hurts the deviator.
4. **Modeling Benchmark:** A disciplined baseline against which behavioral deviations, framing effects, and learning dynamics can be measured.

Across the canon, game theory operates in **four distinct analytical registers**:

| Register | Core Question | Operational Output | Primary Risk if Confused |
|---|---|---|---|
| **Predictive** | *What will agents actually do?* | Forecast calibrated with behavioral/learning limits | Mistaking idealized NE for guaranteed human play |
| **Diagnostic / Interpretive** | *What hidden game makes this mess stable?* | Identification of Nash traps and incentive geometry | Post-hoc rationalization by inventing arbitrary utilities |
| **Normative / Advisory** | *What should this player do against rational rivals?* | Best-response strategy, dominance check, commitment move | Assuming rivals are hyper-rational when they are Level-k |
| **Design / Governance** | *What rules make the desired outcome self-enforcing?* | Mechanism/rule architecture (deepened in [Report G](./g-mechanism-design-and-institutional-engineering.md)) | Moralizing behavior instead of altering incentives |

---

## 6. Historical Spine: From Zero-Sum to Institutional Design

1. **von Neumann & Morgenstern (1928, 1944):** Established the Minimax Theorem for two-person zero-sum games and axiomatized cardinal expected utility (`Theory of Games and Economic Behavior`). Proved that strictly competitive games have a unique value and optimal mixed strategies.
2. **Nash (1950, 1951):** Generalized equilibrium beyond zero-sum conflict to arbitrary finite `n`-player non-cooperative games—opening mixed-motive conflict, coordination, and market competition to unified analysis.
3. **Schelling (1960):** Demonstrated that focal points, credible commitments, threats, promises, and self-binding shape real-world equilibrium selection far beyond bare payoff matrices.
4. **Selten, Harsanyi & Aumann (1965–1987):** Extended the ontology across time (Subgame Perfection), private types (Bayesian games), and interactive epistemology (Common Knowledge, Correlated Equilibrium, Agreement Theorem).
5. **Mechanism Design, Evolutionary & Algorithmic Turns (1970s–Present):** Inverted the field into institutional engineering (Hurwicz, Myerson, Maskin, Milgrom, Roth), relaxed hyper-rationality via evolutionary/behavioral dynamics (Maynard Smith, Axelrod, Camerer, Young), and quantified computational and network limits (Roughgarden, Nisan, Daskalakis).

---

## 7. Verified Anchor Cases: Four Canonical Geometries

Every strategic analyst should hold four baseline `2 × 2` payoff geometries in working memory, with every equilibrium verified explicitly. (Row = Player 1, Column = Player 2; cells list `(u_1, u_2)`.)

### 1. Prisoner's Dilemma (Incentive Conflict & the Nash Trap)

| P1 \ P2 | Cooperate (`C`) | Defect (`D`) |
|---|---|---|
| **Cooperate (`C`)** | `(3, 3)` | `(0, 5)` |
| **Defect (`D`)** | `(5, 0)` | `(1, 1)` |

- **Verification:** Against `C`, `5 > 3` favors `D`; against `D`, `1 > 0` favors `D`. Thus `D` strictly dominates `C` for both players.
- **Unique NE:** `(D, D)` yielding `(1, 1)`—strictly Pareto-dominated by `(C, C)` yielding `(3, 3)`.
- **Lesson:** Collective misery can be individually rational and stable without malice or stupidity. Escaping a Nash trap requires changing the game (repetition, binding contracts, monitoring, or payoffs), not lecturing the players.

### 2. Matching Pennies (Pure Opposition & Mixed-Strategy Indifference)

| P1 \ P2 | Heads (`H`) | Tails (`T`) |
|---|---|---|
| **Heads (`H`)** | `(1, -1)` | `(-1, 1)` |
| **Tails (`T`)** | `(-1, 1)` | `(1, -1)` |

- **Verification:** Zero-sum (`u_1 + u_2 = 0` in every cell); no pure-strategy NE exists because one player always wants to switch. In mixed strategies, Player 1 plays `H` with probability `p` to leave Player 2 indifferent: `E_2(H) = -p + (1 - p) = 1 - 2p` equals `E_2(T) = p - (1 - p) = 2p - 1` when `p = 1/2`. Symmetrically `q = 1/2`.
- **Unique NE:** `(1/2 H + 1/2 T, 1/2 H + 1/2 T)`, expected payoff `(0, 0)`.
- **Lesson:** In strictly competitive games, predictability is exploitable; equilibrium randomization makes the opponent indifferent rather than chasing a static optimum.

### 3. Battle of the Sexes (Divergent Coordination & Multiplicity)

| P1 \ P2 | Opera (`O`) | Boxing (`B`) |
|---|---|---|
| **Opera (`O`)** | `(3, 2)` | `(0, 0)` |
| **Boxing (`B`)** | `(0, 0)` | `(2, 3)` |

- **Verification:** Two pure-strategy NE: `(O, O)` yielding `(3, 2)` and `(B, B)` yielding `(2, 3)`. One mixed-strategy NE: Player 1 chooses `p = P(O)` to equate `E_2(O) = 2p` with `E_2(B) = 3(1 - p)`, giving `5p = 3 ⇒ p = 3/5 (0.6)`. Player 2 chooses `q = P(O)` to equate `E_1(O) = 3q` with `E_1(B) = 2(1 - q)`, giving `5q = 2 ⇒ q = 2/5 (0.4)`. Expected payoffs are `(6/5, 6/5) = (1.2, 1.2)` with miscoordination probability `0.6 × 0.6 + 0.4 × 0.4 = 0.52`.
- **Lesson:** Payoff logic alone cannot select among multiple equilibria; real coordination relies on focal points, conventions, communication, or timing.

### 4. Static Entry Deterrence (Why Equilibrium Alone Misses Credibility)

| Entrant \ Incumbent | Accommodate (`A`) | Fight (`F`) |
|---|---|---|
| **Enter (`E`)** | `(2, 2)` | `(-1, -1)` |
| **Stay Out (`O`)** | `(0, 5)` | `(0, 5)` |

- **Verification:** Two pure-strategy NE in the simultaneous matrix: `(E, A)` (since `2 > 0` and `2 > -1`) and `(O, F)` (since `0 > -1` and `5 ≥ 5`).
- **Lesson:** Static Nash equilibrium admits `(O, F)` even though fighting after entry yields `-1 < 2`. Exposing why `Fight` is an incredible threat requires the sequential game tree and Subgame Perfection (Reports C and D).

---

## 8. Failure Modes and Repair Table

| Failure Mode | Mechanism | Typical Analytical Mistake | Canon Repair Move |
|---|---|---|---|
| **Atomistic / Parametric Error** | Treating a strategic rival as passive Nature | Forecasting revenue after a price cut while assuming rivals hold prices fixed | Compute rival best responses `BR_-i(a_i)` before projecting outcomes |
| **Motive Speculation** | Explaining stable bad outcomes as stupidity or evil | *"Teams keep hoarding data because they don't care about the company"* | Check whether hoarding is a Nash best response to local KPIs or risk asymmetry |
| **Equilibrium Prophecy** | Treating a single NE as a guaranteed empirical forecast | Predicting instant convergence in a multi-equilibrium or high-complexity game | State equilibrium sense (benchmark vs. prediction), check multiplicity, and verify learning/focal-point support |
| **Ordinal/Cardinal Collapse** | Using ordinal rankings inside expected-utility or mixed-strategy math | Ranking outcomes `1, 2, 3` and solving mixed-strategy indifference probabilities from arbitrary ranks | Confirm cardinal vNM utility (positive affine scale) before computing mixtures or risk trade-offs |
| **Register Mixing** | Blending normative advice, empirical prediction, and moral condemnation | Switching mid-analysis from *"what maximizes profit"* to *"why they failed morally"* | Explicitly declare the active register (Predictive, Diagnostic, Normative, or Design) |
| **Action/Strategy Collapse** | Describing a single observed move as a complete strategy | Calling *"they cut prices"* a strategy without specifying reactions to rival contingencies | Specify contingent responses across all relevant information sets |

---

## 9. Operational Doctrine for Strategic Analysis

1. **Test for Interdependence First:** Before applying single-agent optimization, ask whether any other actor's response changes the value of your choice. If yes, leave parametric analysis immediately.
2. **Name the Register:** State whether the task is Predictive, Diagnostic, Normative, or Design; each requires different evidence and outputs.
3. **Separate Material Payoffs from Effective Utility:** Account for risk aversion, time horizons, reputation, and institutional penalties explicitly—never smuggle unexplained motives into post-hoc utility scores.
4. **Check Dominance Before Searching for Equilibria:** Strictly dominated strategies collapse the problem immediately; never confuse weak-dominance elimination with order-independent strict elimination.
5. **Respect Multiplicity:** When multiple equilibria exist (as in Battle of the Sexes or Stag Hunt), never declare a single winner from the matrix alone—surface the convention, focal point, or institutional rule doing the selection work.
6. **Diagnose Traps Before Blaming People:** When a suboptimal outcome persists across personnel turnover, treat it as a candidate Nash trap and map the unilateral deviation penalty before prescribing training or exhortation.

---

## 10. Assistant Imitation Patterns

### Pattern 1: Escaping the Atomistic Error
- **Naive:** *"If we cut subscription prices by 20% and demand elasticity is −1.5, our volume will surge and market share will expand permanently."*
- **Canon-Disciplined:** *"That elasticity estimate treats the market parametrically—as if competitors were weather. Because your main rival matches price cuts rapidly (strategic complements in Bertrand-style pricing), compute the best-response equilibrium: a 20% cut is likely to trigger a matching cut, moving both firms into a lower-margin Nash trap unless you differentiate the offer or hold a verifiable cost advantage."*

### Pattern 2: Diagnosing a Nash Trap Without Moralizing
- **Naive:** *"Sales and engineering keep throwing half-baked features over the wall because both teams lack collaborative culture; we should run a teamwork workshop."*
- **Canon-Disciplined:** *"Persistent cross-team friction surviving multiple hires points to a Prisoner's Dilemma payoff geometry, not a culture deficit. Sales is compensated on quarterly bookings (`+5` for shipping promises immediately), while engineering absorbs post-launch outage penalties (`-1` when resisting, `-3` when absorbing silent debt). A workshop leaves the payoff matrix untouched; shift the rules—for example, tie a share of sales commission to 90-day implementation acceptance—so cooperation becomes each team's best response."*

### Pattern 3: Handling Multiplicity Honestly
- **Naive:** *"Game theory proves both platforms will converge on the superior open technical standard."*
- **Canon-Disciplined:** *"Standard adoption has a Battle-of-the-Sexes / coordination payoff geometry with multiple Nash equilibria: both on Standard A, both on Standard B, or costly miscoordination. Superior technical merit alone does not guarantee convergence if an installed base or dominant vendor anchors expectations on Standard B. To predict or steer adoption, identify the focal point, switching-cost asymmetry, and pre-commitment moves (Reports D and I)."*

---

## 11. RAG-Ready Artifacts

### Strategic Field & Payoff Frame (`A-ONT`)

| Field | Allowed Values / Format | Operational Purpose |
|---|---|---|
| `decision_regime` | `parametric` \| `strategic_noncooperative` \| `mixed_nature_and_strategic` | Prevents applying single-agent optimization to reactive rivals |
| `active_register` | `predictive` \| `diagnostic` \| `normative` \| `design` | Prevents mixing empirical forecasts with moral or design claims |
| `players` | Named list of autonomous decision units (flag unitary vs. coalition risk) | Anchors agency explicitly |
| `utility_scale` | `ordinal` (pure deterministic) \| `cardinal_vnm` (risk/mixed strategies) | Blocks invalid expected-utility arithmetic on ordinal ranks |
| `geometry_archetype` | `dominance_pd` \| `zero_sum_opposition` \| `coordination_multi` \| `sequential_credibility` \| `custom` | Routes quickly to relevant structural failure modes |
| `equilibrium_status` | `unique_dominant` \| `unique_mixed` \| `multiple_equilibria` \| `unverified` | Prevents false certainty when selection requires focal points or dynamics |

### Ontological Intake Checklist
1. Whose response changes my payoff, and am I modeling them as an optimizing agent rather than passive Nature?
2. Are we specifying complete contingent **strategies**, or merely isolated **actions**?
3. Do mixed strategies or risk trade-offs require **cardinal vNM utility** rather than ordinal preference ranks?
4. Is the observed dysfunction a **Nash trap** (stable because unilateral deviation loses) rather than mere error or malice?
5. If multiple equilibria exist, what non-payoff mechanism (focal point, timing, convention, rule) selects among them?

---

## 12. Boundary Discipline & Canon Continuity

| Concept | Report A Treatment | Deepened In |
|---|---|---|
| Beliefs, Common Knowledge, Incomplete Information | Ontological preview | **[Report B](./b-equilibrium-and-information.md)** (Equilibrium and Information) |
| Matrices, Trees, Information Sets, Type Spaces | Anchor `2 × 2` examples | **[Report C](./c-strategic-representation-and-formalization.md)** (Strategic Representation and Formalization) |
| Timing, Subgame Perfection, Credible Commitments | Entry-deterrence preview | **[Report D](./d-sequential-strategy-and-dynamic-commitment.md)** (Sequential Strategy and Dynamic Commitment) |
| Surplus Division, Coalitions, Core & Shapley | Non-cooperative boundary | **[Report E](./e-bargaining-coalition-pressure-and-surplus-division.md)** (Bargaining, Coalition Pressure, and Surplus Division) |
| Repeated PD, Discounting & Folk Theorem | One-shot PD baseline | **[Report F](./f-repeated-interaction-reputation-and-the-shadow-of-the-future.md)** (Repeated Interaction, Reputation, and the Shadow of the Future) |
| Designing Rules & Incentive Compatibility | Design register introduction | **[Report G](./g-mechanism-design-and-institutional-engineering.md)** (Mechanism Design and Institutional Engineering) |
| Selection Without Deliberation | Rational-player baseline | **[Report H](./h-evolutionary-and-population-game-dynamics.md)** (Evolutionary and Population Game Dynamics) |
| Inverse Diagnosis of Persistent Traps | Diagnostic register foundation | **[Report J](./j-strategic-failure-and-diagnostic-analysis.md)** (Strategic Failure and Diagnostic Analysis) |

**Scope Limits:** Where cognitive bounds are extreme, preferences shift rapidly mid-interaction through trauma or identity contagion, or players continually rewrite the rules themselves, static one-shot equilibrium becomes thin and must hand off to behavioral, evolutionary, or institutional-ecology lenses (Reports D, H, K, and L).

---

## 13. Source Conflict Map

- **Rational-Choice Idealization vs. Behavioral Realism:** Classical non-cooperative theory assumes hyper-rational expected-utility maximizers; behavioral game theory (Camerer, Kahneman, Tversky) documents framing effects, loss aversion, social preferences, and shallow Level-k depth. **Canon Integration:** Keep classical equilibrium as the structural benchmark that exposes incentive geometry, then layer behavioral depth and cognitive bounds explicitly when predicting live human play (Reports D, H, and K).
- **Non-Cooperative Methodological Individualism vs. Cooperative Coalition Primitives:** Cooperative theory models binding coalition agreements directly; non-cooperative theory demands micro-foundations showing why agreements self-enforce. **Canon Integration:** Use non-cooperative self-enforcement as the default test of durability, and bridge to cooperative benchmarks (Nash Bargaining, Core, Shapley Value) via the Nash Program in [Report E](./e-bargaining-coalition-pressure-and-surplus-division.md).

---

## 14. Doctrine Capsule

1. Strategic reality starts the moment another chooser's reaction alters your best move.
2. An incentive is never an isolated reward; it is a best response inside a web of mutual expectations.
3. Keep **actions** (single moves) distinct from **strategies** (complete contingent plans).
4. Use **ordinal** ranks only for deterministic orderings; use **cardinal vNM utility** for risk and mixed strategies.
5. Equilibrium is a candidate rest-state—never an automatic prophecy.
6. A persistent mess that survives personnel turnover is usually a **Nash trap**, not a character defect.
7. Never let a single payoff matrix settle a multi-equilibrium game without naming the selection mechanism.
8. Change the rules, payoffs, or information when you want behavior to change durably; exhortation leaves best responses intact.

---

## 15. What Report A Gives the Canon

Report A provides the **Strategic Constitution**: the invariant vocabulary of players, strategies, cardinal utility, dominance, best responses, equilibrium senses, and analytical registers. Every later report inherits this geometry—first adding beliefs and hidden information in [Report B](./b-equilibrium-and-information.md), then formalizing representations in [Report C](./c-strategic-representation-and-formalization.md).

---

## Primary Anchor Bibliography

- von Neumann, J., & Morgenstern, O. (1944). *Theory of Games and Economic Behavior*. Princeton University Press.
- Nash, J. F. (1950). "Equilibrium Points in *n*-Person Games." *Proceedings of the National Academy of Sciences*, 36(1), 48–49; and (1951). "Non-Cooperative Games." *Annals of Mathematics*, 54(2), 286–295.
- Luce, R. D., & Raiffa, H. (1957). *Games and Decisions: Introduction and Critical Survey*. Wiley.
- Schelling, T. C. (1960). *The Strategy of Conflict*. Harvard University Press.
- Fudenberg, D., & Tirole, J. (1991). *Game Theory*. MIT Press.
- Gibbons, R. (1992). *Game Theory for Applied Economists*. Princeton University Press.
- Osborne, M. J., & Rubinstein, A. (1994). *A Course in Game Theory*. MIT Press.
- Camerer, C. F. (2003). *Behavioral Game Theory: Experiments in Strategic Interaction*. Princeton University Press.
- Myerson, R. B. (1991). *Game Theory: Analysis of Conflict*. Harvard University Press.
