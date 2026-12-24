# Volume 1. A-C — Foundations of Strategic Reality

- [A. The Geometry of Strategic Conflict — An Ontology of Incentives, Interdependence, and Equilibrium](#a-the-geometry-of-strategic-conflict--an-ontology-of-incentives-interdependence-and-equilibrium)
- [B. Equilibrium and Information — Stability, Beliefs, and Strategic Knowledge Systems](#b-equilibrium-and-information--stability-beliefs-and-strategic-knowledge-systems)
- [C. Strategic Representation and Formalization — Modeling Strategic Reality with Matrices, Trees, Information Sets, and Type Spaces](#c-strategic-representation-and-formalization--modeling-strategic-reality-with-matrices-trees-information-sets-and-type-spaces)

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
| **Design / Governance** | *What rules make the desired outcome self-enforcing?* | Mechanism/rule architecture (deepened in [Report G](../by-report/g-mechanism-design-and-institutional-engineering.md)) | Moralizing behavior instead of altering incentives |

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
| Beliefs, Common Knowledge, Incomplete Information | Ontological preview | **[Report B](#b-equilibrium-and-information--stability-beliefs-and-strategic-knowledge-systems)** (Equilibrium and Information) |
| Matrices, Trees, Information Sets, Type Spaces | Anchor `2 × 2` examples | **[Report C](#c-strategic-representation-and-formalization--modeling-strategic-reality-with-matrices-trees-information-sets-and-type-spaces)** (Strategic Representation and Formalization) |
| Timing, Subgame Perfection, Credible Commitments | Entry-deterrence preview | **[Report D](../by-report/d-sequential-strategy-and-dynamic-commitment.md)** (Sequential Strategy and Dynamic Commitment) |
| Surplus Division, Coalitions, Core & Shapley | Non-cooperative boundary | **[Report E](../by-report/e-bargaining-coalition-pressure-and-surplus-division.md)** (Bargaining, Coalition Pressure, and Surplus Division) |
| Repeated PD, Discounting & Folk Theorem | One-shot PD baseline | **[Report F](../by-report/f-repeated-interaction-reputation-and-the-shadow-of-the-future.md)** (Repeated Interaction, Reputation, and the Shadow of the Future) |
| Designing Rules & Incentive Compatibility | Design register introduction | **[Report G](../by-report/g-mechanism-design-and-institutional-engineering.md)** (Mechanism Design and Institutional Engineering) |
| Selection Without Deliberation | Rational-player baseline | **[Report H](../by-report/h-evolutionary-and-population-game-dynamics.md)** (Evolutionary and Population Game Dynamics) |
| Inverse Diagnosis of Persistent Traps | Diagnostic register foundation | **[Report J](../by-report/j-strategic-failure-and-diagnostic-analysis.md)** (Strategic Failure and Diagnostic Analysis) |

**Scope Limits:** Where cognitive bounds are extreme, preferences shift rapidly mid-interaction through trauma or identity contagion, or players continually rewrite the rules themselves, static one-shot equilibrium becomes thin and must hand off to behavioral, evolutionary, or institutional-ecology lenses (Reports D, H, K, and L).

---

## 13. Source Conflict Map

- **Rational-Choice Idealization vs. Behavioral Realism:** Classical non-cooperative theory assumes hyper-rational expected-utility maximizers; behavioral game theory (Camerer, Kahneman, Tversky) documents framing effects, loss aversion, social preferences, and shallow Level-k depth. **Canon Integration:** Keep classical equilibrium as the structural benchmark that exposes incentive geometry, then layer behavioral depth and cognitive bounds explicitly when predicting live human play (Reports D, H, and K).
- **Non-Cooperative Methodological Individualism vs. Cooperative Coalition Primitives:** Cooperative theory models binding coalition agreements directly; non-cooperative theory demands micro-foundations showing why agreements self-enforce. **Canon Integration:** Use non-cooperative self-enforcement as the default test of durability, and bridge to cooperative benchmarks (Nash Bargaining, Core, Shapley Value) via the Nash Program in [Report E](../by-report/e-bargaining-coalition-pressure-and-surplus-division.md).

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

Report A provides the **Strategic Constitution**: the invariant vocabulary of players, strategies, cardinal utility, dominance, best responses, equilibrium senses, and analytical registers. Every later report inherits this geometry—first adding beliefs and hidden information in [Report B](#b-equilibrium-and-information--stability-beliefs-and-strategic-knowledge-systems), then formalizing representations in [Report C](#c-strategic-representation-and-formalization--modeling-strategic-reality-with-matrices-trees-information-sets-and-type-spaces).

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

---

# B. Equilibrium and Information — Stability, Beliefs, and Strategic Knowledge Systems

## 1. Abstract

Report B deepens the foundational ontology of [Report A](#a-the-geometry-of-strategic-conflict--an-ontology-of-incentives-interdependence-and-equilibrium) by treating **equilibrium and information as one coupled system**. In transparent, complete-information environments, equilibrium is a clean fixed point; in real strategic life, stability depends on what players observe, what they infer about hidden types, how deeply their belief hierarchies synchronize, and how off-path surprises are interpreted. Covering information partitions, higher-order beliefs, Aumann's Agreement Theorem, the Electronic Mail Game, Harsanyi's Bayesian transformation, Perfect Bayesian and Sequential Equilibria, signaling, screening, the Intuitive Criterion, Global Games, and epistemic foundations, Report B equips models with the `B-EPI` Information & Belief Regime Tag.

---

## 2. Inherited Foundations

From **[Report A](#a-the-geometry-of-strategic-conflict--an-ontology-of-incentives-interdependence-and-equilibrium) (`A-ONT`)**, this report inherits players, actions vs. complete contingent strategies, cardinal vNM utility, best-response correspondences, and Nash equilibrium as a candidate rest-state of mutual strategic fit.

Report B adds the epistemic layer: **equilibrium without information is sterile** (ignoring the inferential labor required to compute best responses), while **information without equilibrium is unanchored** (data means nothing until you know how strategic agents generate, conceal, and interpret signals).

---

## 3. The Four Informational Axes and the Information Set

Strategic reality shifts qualitatively across four orthogonal axes of information:

| Informational Axis | Distinction | Formal Meaning and Strategic Consequence |
|---|---|---|
| **History of Play** | Perfect vs. Imperfect | **Perfect:** every prior move is observed (chess). **Imperfect:** simultaneous or hidden moves require beliefs over nodes within an information set. |
| **Game Structure** | Complete vs. Incomplete | **Complete:** payoffs, action sets, and rules are commonly known. **Incomplete:** players face hidden *types* (costs, valuations, resolve, risk tolerance). |
| **Distribution** | Symmetric vs. Asymmetric | **Symmetric:** all players hold identical data. **Asymmetric:** creates incentives for *signaling* (informed moves first) or *screening* (uninformed moves first). |
| **Synchronization** | Public vs. Private | **Public signals** synchronize higher-order beliefs and create common knowledge. **Private signals** diverge belief hierarchies and destabilize coordination. |

In an extensive-form game, observability is encoded by **information sets**—partitions of a player's decision nodes that the player cannot distinguish when called upon to move. At any non-singleton information set, rational action requires a **belief** `μ` assigning probabilities across the nodes in that set, consistent in equilibrium with Nature's priors and opponents' strategies.

---

## 4. Belief Hierarchies, Common Knowledge, and Interactive Epistemology

In strategic conflict, what you believe about the physical world often matters less than what you believe others believe about it.

### Infinite Belief Hierarchies and Universal Type Spaces
An agent's epistemic state forms a hierarchy:
1. **First-Order Beliefs:** Beliefs about payoff-relevant fundamentals (*"demand is high"*) and opponents' actions.
2. **Second-Order Beliefs:** Beliefs about opponents' first-order beliefs (*"my rival thinks demand is low"*).
3. **Higher-Order Beliefs:** The recursive tower (*"I believe you believe I believe..."*).

**Mertens and Zamir (1985)** proved that any coherent infinite hierarchy of beliefs can be represented cleanly as a single **type** inside a *universal type space*, closing the infinite regress into a tractable mathematical object.

### Common Knowledge and Its Fragility (Rubinstein's Electronic Mail Game)
A fact `X` is **mutual knowledge** if everyone knows `X`; it is **common knowledge** if everyone knows `X`, everyone knows everyone knows `X`, and so on to every finite depth `K^m(X)`.

Finite mutual knowledge does **not** approximate common knowledge. In **Rubinstein's (1989) Electronic Mail Game**, two players earn a high payoff by coordinating on a risky attack only when the state is `B` (prob `< 1/2`), but suffer a heavy loss if one attacks alone. Player 1 observes state `B` and an automated system sends an email to Player 2; each received message triggers an automatic confirmation, with a small probability `ε > 0` that any message fails to arrive. Even if 1,000 confirmations succeed, **the unique equilibrium where both play safe in state `A` has neither player ever attacking in state `B`**. At the last received confirmation, the receiver cannot know whether their own confirmation arrived—and that tiny wedge of higher-order doubt unravels coordination all the way back to message zero. Public announcements synchronize common knowledge; private, asynchronous channels rarely do.

### Aumann's Agreement Theorem and the No-Trade Benchmark
**Aumann (1976)** proved that if two Bayesian agents share a **Common Prior** (identical beliefs before receiving private information) and their **posterior beliefs** about an event become **common knowledge**, those posteriors must be **identical**—rational Bayesian agents with a common prior cannot *"agree to disagree."*

Extending this logic, **Milgrom and Stokey (1982)** proved the **No-Trade Theorem**: starting from a Pareto-efficient allocation under a common prior and common knowledge of rationality and willingness to trade, the arrival of private information alone cannot generate strictly profitable speculative trade. Your willingness to bet against me signals private information adverse to me, collapsing the trade unless liquidity needs, hedging motives, or non-common priors exist.

### Epistemic Foundations: What Actually Yields Nash Equilibrium?
A pervasive error in informal game theory is claiming that *Common Knowledge of Rationality (CKR) implies Nash equilibrium*. **Aumann and Brandenburger (1995)** proved otherwise:
- **Common Belief / Knowledge of Rationality (CKR)** yields **Rationalizability** (Bernheim 1984; Pearce 1984)—strategies surviving Iterated Elimination of Strictly Dominated Strategies (for `2`-player games, rationalizability coincides with IESDS)—**not** Nash equilibrium.
- In a **2-player game**, **mutual knowledge** of payoff functions, rationality, and each player's *conjecture* about the other's play suffices for Nash equilibrium (common knowledge of conjectures is not even needed!).
- In **`n ≥ 3`-player games**, reaching Nash equilibrium requires a **Common Prior**, mutual knowledge of rationality and payoffs, **common knowledge of conjectures**, and **independence** of beliefs across opponents (without independence, players reach Aumann's **Correlated Equilibrium**, not necessarily Nash!).

---

## 5. Type Uncertainty and Bayesian Nash Equilibrium (BNE)

**John Harsanyi (1967–1968)** transformed games of **incomplete information** into games of **imperfect information** via the **Harsanyi Transformation**:
1. **Ex-Ante Stage:** Nature draws a type profile `t = (t_1, …, t_n)` from a commonly known prior distribution `P(t)`.
2. **Interim Stage:** Each player `i` privately observes their own type `t_i` and updates beliefs `P(t_-i | t_i)` via Bayes' rule.
3. **Play & Ex-Post Stage:** Each player executes strategy `s_i(t_i)` maximizing interim expected utility; ex-post payoffs `u_i(s(t), t)` are realized once all types and moves settle.

A **Bayesian Nash Equilibrium (BNE)** is a profile of type-contingent strategies `s*(t)` where, for every player `i` and every type `t_i`, `s*_i(t_i)` maximizes expected utility given `P(t_-i | t_i)` and `s*_-i(t_-i)`.

### Verified Benchmark: First-Price Sealed-Bid Auction (IPV)
Consider `n` **risk-neutral** bidders with **Independent Private Values (IPV)** drawn i.i.d. from `Uniform[0, 100]`.
- **Symmetric BNE:** `b*(v) = ((n - 1) / n) · v`.
- **Verification for `n = 2` (`b*(v) = v / 2`):** Suppose Bidder 2 uses `b_2(v_2) = v_2 / 2`. If Bidder 1 (with valuation `v_1`) bids `b ∈ [0, 50]`, Bidder 1 wins iff `v_2 / 2 ≤ b`, i.e., `v_2 ≤ 2b`, which happens with probability `2b / 100`. Expected payoff is:
  ```text
  EU_1(b | v_1) = (v_1 - b) · (2b / 100)
  d(EU_1)/db    = (2 / 100) · (v_1 - 2b) = 0  ==>  b* = v_1 / 2
  ```
- **Scope Condition:** This exact formula depends critically on **risk neutrality** and **independent private values**. Risk-averse bidders bid higher than `v/2` to insure against losing; under **common or affiliated values** (e.g., oil leases), winning conveys bad news about others' estimates (**the Winner's Curse**, Wilson 1977; Milgrom & Weber 1982), forcing steeper bid shading.

---

## 6. Dynamic Refinements: PBE, Sequential Equilibrium, and Off-Path Discipline

In dynamic games of incomplete information, raw BNE permits non-credible behavior at unreached information sets. Refinements discipline both actions and beliefs:

| Solution Concept | Game Class | Core Requirement | What It Eliminates |
|---|---|---|---|
| **Nash Equilibrium (NE)** | Complete / Static | Mutual best responses on path | Unilateral on-path deviations |
| **Subgame Perfect (SPE)** | Dynamic / Complete | NE in every proper subgame | Incredible threats in complete-info trees |
| **Bayesian Nash (BNE)** | Static / Incomplete | Interim best response for every type | Static type-misalignment |
| **Weak Perfect Bayesian (PBE)** | Dynamic / Incomplete | Assessment `(σ, μ)`: sequential rationality everywhere + Bayes' rule on path | On-path irrationality; still permits arbitrary off-path beliefs |
| **Sequential Equilibrium** | Dynamic / Incomplete | Kreps–Wilson consistency: `(σ, μ)` is the limit of totally mixed profiles `(σ_k, μ_k)` | Arbitrary "crazy" off-path beliefs ungrounded in a coherent tremble model |

---

## 7. Signaling, Screening, and Equilibrium Selection

Asymmetric information generates two complementary strategic architectures:

### Signaling (Informed Party Moves First): Spence's Job-Market Model
In **Spence (1973)**, a worker privately knows their productivity (High or Low) and selects an observable, costly education level `e`; firms observe `e` and offer a competitive wage `w(e)`. Crucially, education satisfies the **Single-Crossing (Spence–Mirrlees) Condition**: the marginal cost of signaling is strictly lower for High-productivity types than for Low types.
- **Separating PBE:** High types acquire `e* > 0`, Low types choose `e = 0`; wages match true productivity, even if education adds zero direct skill.
- **Pooling PBE:** Both types choose the same `e`, earning the population-average wage.
- **Semi-Separating (Hybrid) PBE:** One type randomizes, yielding partial information revelation.

### Refining Signaling: Intuitive Criterion, D1, and the Beer–Quiche Benchmark
Signaling games typically suffer from massive multiplicity because arbitrary off-path beliefs can sustain wasteful pooling equilibria. **Cho and Kreps (1987)** introduced the **Intuitive Criterion**: if a type `t` could *never* beat its equilibrium payoff by sending an off-path signal `m'`—even under the most favorable rational receiver response—then upon observing `m'`, the receiver must assign **zero probability** to type `t`. The stronger **D1 criterion** (Banks & Sobel 1987) puts full probability on whichever type gains over the strictly largest set of receiver best responses.

**Verified Benchmark — The Beer–Quiche Game (Cho & Kreps, 1987):**
- Player 1 is **Strong** (`P = 0.9`) or **Weak** (`P = 0.1`) and chooses **Beer** or **Quiche** for breakfast. Strong gets `+1` from Beer (`0` from Quiche); Weak gets `+1` from Quiche (`0` from Beer). Both get `+2` for avoiding a duel (`0` if dueled).
- Player 2 (Bully) wants to duel Weak (`+1`) and avoid dueling Strong (`-1`), getting `0` from not dueling. Because `P(Strong) = 0.9`, Player 2's expected payoff from dueling under the prior is `0.1(1) + 0.9(-1) = -0.8 < 0`, so Player 2 backs down whenever beliefs match the prior.
- **Two Pooling PBEs Exist:**
  1. **Beer-Pooling:** Both Strong and Weak drink Beer; Player 2 does not duel after Beer (and would duel after off-path Quiche). Here **Weak deliberately drinks Beer specifically to pool with Strong and fool Player 2** (getting `0 + 2 = 2 > 1 + 0 = 1`).
  2. **Quiche-Pooling:** Both Strong and Weak eat Quiche; Player 2 does not duel after Quiche, sustained by the off-path belief that a Beer drinker is likely Weak.
- **What the Intuitive Criterion Eliminates:** It kills **Quiche-pooling**, NOT Beer-pooling! In Quiche-pooling, Weak already earns `1 + 2 = 3` (Weak's global maximum payoff in the entire game), so Weak could *never* gain by deviating to Beer even if Player 2 refused to duel (`0 + 2 = 2 < 3`). Strong earns only `0 + 2 = 2` in Quiche-pooling and *would* gain by switching to Beer if not dueled (`1 + 2 = 3 > 2`). Therefore, seeing off-path Beer, Player 2 must assign probability `0` to Weak and `1` to Strong, decline to duel, and break Quiche-pooling. **Beer-pooling survives uniquely.**

### Screening (Uninformed Party Moves First): Rothschild–Stiglitz Insurance
In **Rothschild and Stiglitz (1976)**, uninformed insurers move first by offering menus of `(premium, deductible)` contracts to High-risk and Low-risk customers.
- **No Pooling Equilibrium Exists:** Any competitive pooling contract can be broken by a rival offering a *cream-skimming* partial-coverage contract at a slightly better rate that attracts only Low-risk types while leaving the pool bankrupt.
- **Conditional Separating Equilibrium:** High-risk types receive full insurance at high-risk actuarial rates; Low-risk types receive restricted coverage (high deductibles) just small enough to satisfy Incentive Compatibility so High-risk types do not mimic them. Notably, if the share of Low-risk types is sufficiently large, *even the separating equilibrium fails to exist* in pure strategies because a cross-subsidizing pool can profitably skim both types away!

---

## 8. Global Games: When Tiny Noise Selects a Unique Equilibrium

Complete-information coordination games (bank runs, currency attacks, technology runs) exhibit multiple self-fulfilling equilibria. **Carlsson and van Damme (1993)** and **Morris and Shin (1998, 2003)** showed that introducing arbitrarily small **private noisy signals** about underlying fundamentals (`θ`) destroys common knowledge of payoffs and forces players to forecast others' signals.

In `2 × 2` coordination games with binary actions, as private noise vanishes (`σ → 0`), iterated deletion of dominated strategies eliminates multiplicity and selects a **unique switching threshold `θ*`**—corresponding to the **Risk-Dominant** equilibrium rather than the Payoff-Dominant one. Strategic stability depends heavily on whether information arrives as a **public common signal** (which can trigger sudden sunspot shifts) or **dispersed private signals** (which anchor expectations around risk dominance).

---

## 9. Failure Modes and Repair Table

| Failure Mode | Mechanism | Analytical Distortion | Canon Repair Move |
|---|---|---|---|
| **CKR → Nash Conflation** | Assuming Common Knowledge of Rationality implies Nash equilibrium | Over-predicting coordinated equilibrium in games where only rationalizability holds | Separate CKR (rationalizability/IESDS) from conjecture alignment & common priors |
| **Almost-Common-Knowledge Illusion** | Treating `k` private confirmations as equivalent to public common knowledge | Assuming two parties with private backchannels will coordinate on a risky jump | Apply the Electronic Mail Game test; create a genuine **public signal** if coordination is required |
| **Unchecked Off-Path Beliefs** | Sustaining a desired PBE with implausible off-path "punishment" beliefs | Claiming an equilibrium is stable when one type could never profit from the deviation | Test off-path beliefs against Sequential consistency, Intuitive Criterion, or D1 |
| **Winner's Curse Blindness** | Applying IPV bid shading (`b = v/2`) to common-value auctions | Recommending aggressive bids that systematically lose money upon winning | Check whether values are private or affiliated/common; condition valuation on the *event of winning* |
| **Cheap-Signal Confusion** | Assuming any costly or visible badge separates types | Treating an easily mimicked credential as reliable proof of quality | Verify the **Single-Crossing Condition**: is the signal genuinely cheaper for High types than Low types? |
| **Common-Prior Blind Spot** | Ignoring divergent priors or computational limits | Assuming disagreement proves hidden data rather than conflicting world models | Audit whether agents share priors, and note **PPAD-completeness** of general-sum NE computation |

---

## 10. Operational Doctrine for Strategic Analysis

1. **Classify All Four Information Axes First:** Before solving any game, record Perfect/Imperfect, Complete/Incomplete, Symmetric/Asymmetric, and Public/Private signal status (`B-EPI`).
2. **Identify Who Moves First Under Asymmetry:** Informed-first means **signaling** (watch for pooling and off-path beliefs); uninformed-first means **screening** (design self-selecting menus and watch for cream-skimming).
3. **Audit Single-Crossing Before Trusting a Signal:** A signal separates types only if its marginal cost is strictly lower (or marginal benefit strictly higher) for the desirable type; otherwise it degenerates into pure waste or pooling.
4. **Distinguish Public Synchronization from Private Messaging:** If an intervention needs risky collective coordination, asynchronous private notifications will fail—engineer a simultaneous public signal.
5. **Respect Computational and Epistemic Bounds:** Finding a Nash equilibrium in general-sum `n`-player (and even `2`-player) normal-form games is **PPAD-complete** (Daskalakis, Goldberg & Papadimitriou 2009; Chen, Deng & Teng 2009), whereas `2`-player zero-sum games are polynomial-time solvable via linear programming. Never assume human or algorithmic agents effortlessly compute deep belief hierarchies.

---

## 11. Assistant Imitation Patterns

### Pattern 1: Exposing a Broken Signal (Single-Crossing Audit)
- **Naive:** *"Requiring vendors to submit a 40-page ESG and security narrative will separate high-reliability vendors from weak ones."*
- **Canon-Disciplined:** *"A 40-page narrative fails the Single-Crossing test because generative writing tools and consultants make prose cheap for low-reliability vendors too—producing a wasteful **pooling equilibrium**. To achieve separation, switch to a signal whose marginal cost is structurally lower for high-reliability vendors: e.g., verifiable SLA penalty escrows, third-party penetration-test attestations, or performance-contingent holdbacks."*

### Pattern 2: Electronic Mail Game vs. Public Synchronization
- **Naive:** *"If we privately notify each syndicate lender one by one that the restructuring is viable, everyone will roll over their credit lines."*
- **Canon-Disciplined:** *"Private sequential reassurance fails the Electronic Mail Game test: even if every lender privately believes fundamentals are sound, no lender has common knowledge that other lenders will refrain from running—leaving the risk-dominant 'run' equilibrium active (Global Games). Replace private calls with a **public, simultaneous standstill disclosure** and binding majority-commitment threshold that creates common knowledge."*

---

## 12. RAG-Ready Artifacts

### Information & Belief Regime Tag (`B-EPI`)

| Field | Allowed Values / Format | Operational Purpose |
|---|---|---|
| `history_observability` | `perfect` \| `imperfect_simultaneous` \| `imperfect_hidden` | Determines whether non-singleton information sets exist |
| `structure_knowledge` | `complete` \| `incomplete_types` | Routes to standard NE/SPE vs. Harsanyi Bayesian analysis |
| `asymmetry_direction` | `symmetric` \| `signaling_informed_first` \| `screening_uninformed_first` | Selects signaling vs. contract-menu mechanics |
| `signal_channel` | `public_common_knowledge` \| `private_noisy` \| `mixed` | Diagnoses coordination fragility and Global Games threshold risk |
| `solution_concept` | `IESDS_rationalizable` \| `NE` \| `BNE` \| `PBE` \| `sequential` \| `intuitive_D1` | Matches refinement strength to off-path credibility needs |
| `single_crossing_check` | `holds` \| `fails_pooling_risk` \| `unverified` | Verifies whether costly signals or menus can actually separate types |

### Epistemic Diagnostic Checklist
1. Is uncertainty about **opponents' actions** (strategic), **opponents' hidden types** (structural), or **what others know about what we know** (higher-order)?
2. Does coordination require **public common knowledge**, or are players relying on fragile private confirmations?
3. If a costly credential or behavior is treated as a signal, does **single-crossing** actually hold?
4. Do any predicted equilibria rely on arbitrary off-path beliefs that fail the **Intuitive Criterion** or **Sequential consistency**?

---

## 13. Boundary Discipline & Canon Continuity

| Concept | Report B Treatment | Deepened In |
|---|---|---|
| Drawing Trees, Information Sets & Type Spaces | Conceptual definitions | **[Report C](#c-strategic-representation-and-formalization--modeling-strategic-reality-with-matrices-trees-information-sets-and-type-spaces)** (Strategic Representation and Formalization) |
| Subgame Perfection, Credibility & Reputation Loops | Solution-concept hierarchy | **[Report D](../by-report/d-sequential-strategy-and-dynamic-commitment.md)** (Sequential Strategy) & **[Report F](../by-report/f-repeated-interaction-reputation-and-the-shadow-of-the-future.md)** (Repeated Interaction) |
| Auction Design, Screening Menus & Wilson Doctrine | IPV First-Price & Rothschild–Stiglitz anchors | **[Report G](../by-report/g-mechanism-design-and-institutional-engineering.md)** (Mechanism Design and Institutional Engineering) |
| Learning Dynamics Replacing Hyper-Rational Epistemics | Computational complexity critique | **[Report H](../by-report/h-evolutionary-and-population-game-dynamics.md)** (Evolutionary and Population Game Dynamics) |
| Contaminated Telemetry & Diagnostic Inversion | Signal noise vs. equilibrium inference | **[Report J](../by-report/j-strategic-failure-and-diagnostic-analysis.md)** (Strategic Failure and Diagnostic Analysis) |

---

## 14. Source Conflict Map

- **Equilibrium Refinement Program vs. Empirical Belief Measurement:** Classical theorists refined PBE through Sequential, Intuitive, D1, and Divinity criteria to prune multiplicity; critics note that refinements can yield conflicting predictions across slight game perturbations. **Canon Integration:** Use Sequential Equilibrium and the Intuitive Criterion to kill obviously absurd off-path threats, then resolve remaining multiplicity via empirical belief data, focal points, or institutional rules ([Report K](../by-report/k-system-reconstruction-and-applied-strategic-method.md)).
- **Common Prior Assumption (CPA) vs. Heterogeneous Priors:** Harsanyi's doctrine argues that rational agents with identical initial information should share priors; behavioral and epistemic critics (Gul, Morris) argue that genuinely differing world models produce real disagreement and speculative trade. **Canon Integration:** Treat CPA as a sharp diagnostic lens (asking *what private data could justify this disagreement?*) while explicitly relaxing CPA when ideological, cultural, or model-specification divergence drives real conflict.

---

## 15. Doctrine Capsule

1. Equilibrium and information are one coupled system—never solve payoffs without specifying what players know and when.
2. Common Knowledge of Rationality gives **rationalizability**, not Nash equilibrium.
3. Finite chains of private confirmations never equal public common knowledge (Electronic Mail Game).
4. Under a common prior, rational agents cannot make differing posteriors common knowledge (Aumann's Agreement Theorem).
5. Informed-first asymmetry is **signaling**; uninformed-first asymmetry is **screening**.
6. A signal separates types only when **single-crossing** makes mimicking strictly costlier for the weaker type.
7. Never trust a PBE until its off-path beliefs survive the Intuitive Criterion or Sequential consistency (remember Beer–Quiche: Weak *does* drink Beer in the surviving pooling equilibrium).
8. Tiny private noise in coordination games destroys payoff-dominant wishful thinking and selects the **risk-dominant** threshold (Global Games).

---

## 16. What Report B Gives the Canon

Report B builds the **Epistemic Engine** of the canon: distinguishing complete from incomplete information, common knowledge from finite mutual knowledge, signaling from screening, and credible off-path beliefs from arbitrary bluffs. [Report C](#c-strategic-representation-and-formalization--modeling-strategic-reality-with-matrices-trees-information-sets-and-type-spaces) now turns these primitives into disciplined formal modeling craft.

---

## Primary Anchor Bibliography

- Harsanyi, J. C. (1967–1968). "Games with Incomplete Information Played by 'Bayesian' Players, Parts I–III." *Management Science*, 14(3/5/7), 159–182, 320–334, 486–502.
- Spence, M. (1973). "Job Market Signaling." *Quarterly Journal of Economics*, 87(3), 355–374.
- Aumann, R. J. (1976). "Agreeing to Disagree." *Annals of Statistics*, 4(6), 1236–1239.
- Rothschild, M., & Stiglitz, J. (1976). "Equilibrium in Competitive Insurance Markets: An Essay on the Economics of Imperfect Information." *Quarterly Journal of Economics*, 90(4), 629–649.
- Kreps, D. M., & Wilson, R. (1982). "Sequential Equilibria." *Econometrica*, 50(4), 863–894.
- Milgrom, P., & Stokey, N. (1982). "Information, Trade and Common Knowledge." *Journal of Economic Theory*, 26(1), 17–27.
- Milgrom, P. R., & Weber, R. J. (1982). "A Theory of Auctions and Competitive Bidding." *Econometrica*, 50(5), 1089–1122.
- Bernheim, B. D. (1984). "Rationalizable Strategic Behavior." *Econometrica*, 52(4), 1007–1028.
- Pearce, D. G. (1984). "Rationalizable Strategic Behavior and the Problem of Perfection." *Econometrica*, 52(4), 1029–1050.
- Mertens, J.-F., & Zamir, S. (1985). "Formulation of Bayesian Analysis for Games with Incomplete Information." *International Journal of Game Theory*, 14(1), 1–29.
- Cho, I.-K., & Kreps, D. M. (1987). "Signaling Games and Stable Equilibria." *Quarterly Journal of Economics*, 102(2), 179–221.
- Banks, J. S., & Sobel, J. (1987). "Equilibrium Selection in Signaling Games." *Econometrica*, 55(3), 647–661.
- Rubinstein, A. (1989). "The Electronic Mail Game: Strategic Behavior Under 'Almost Common Knowledge'." *American Economic Review*, 79(3), 385–391.
- Carlsson, H., & van Damme, E. (1993). "Global Games and Equilibrium Selection." *Econometrica*, 61(5), 989–1018.
- Aumann, R., & Brandenburger, A. (1995). "Epistemic Conditions for Nash Equilibrium." *Econometrica*, 63(5), 1161–1180.
- Morris, S., & Shin, H. S. (1998). "Unique Equilibrium in a Model of Self-Fulfilling Currency Attacks." *American Economic Review*, 88(3), 587–597.
- Daskalakis, C., Goldberg, P. W., & Papadimitriou, C. H. (2009). "The Complexity of Computing a Nash Equilibrium." *SIAM Journal on Computing*, 39(1), 195–259.
- Chen, X., Deng, X., & Teng, S.-H. (2009). "Settling the Complexity of Computing Two-Player Nash Equilibria." *Journal of the ACM*, 56(3), 1–57.

---

# C. Strategic Representation and Formalization — Modeling Strategic Reality with Matrices, Trees, Information Sets, and Type Spaces

## 1. Abstract

Formalization in strategic analysis is not a clerical notation wrapper added after thinking is finished; it is the **primary theoretical commitment** deciding what a strategic problem *is*. Representing a conflict as a payoff matrix, an extensive-form tree, a Bayesian type space, or a state-transition game selects a specific analytical lens that makes certain causal forces unmistakable while quietly suppressing others. Closing Volume I, Report C establishes **modelcraft under controlled omission**: how to choose representational forms, define players and action spaces, place institutions inside rules versus payoffs, engineer information sets with perfect recall discipline, and enforce the **Second Rendering Rule** via the `C-REP` Representational Audit.

---

## 2. Inherited Foundations

- **From [Report A](#a-the-geometry-of-strategic-conflict--an-ontology-of-incentives-interdependence-and-equilibrium) (`A-ONT`):** Players, actions vs. complete contingent strategies, ordinal vs. cardinal vNM utility, best-response correspondences, dominance, and equilibrium registers.
- **From [Report B](#b-equilibrium-and-information--stability-beliefs-and-strategic-knowledge-systems) (`B-EPI`):** Information axes (perfect/imperfect, complete/incomplete, symmetric/asymmetric, public/private), information sets, belief hierarchies, Harsanyi type spaces, and equilibrium refinements.

Report C translates these primitives into **representational judgment**: encoding real strategic conflicts cleanly without erasing timing, agency, observability, or hidden types.

---

## 3. Representation as Theory Choice Under Controlled Omission

Every strategic model is a purposeful **fable** (Rubinstein 2012; Kreps 1990)—an abstract simplification that preserves load-bearing structure by discarding peripheral noise. A 1:1 map of reality is unusable; an over-compressed model generates crisp answers to the wrong game.

Modelcraft manages a permanent three-way tension:
1. **Descriptive Adequacy:** Retaining enough institutional, temporal, and informational texture that the model maps recognizably to the live situation.
2. **Analytic Tractability:** Keeping the state, action, and type spaces compact enough to verify dominance, equilibria, and comparative statics cleanly.
3. **Intervention Usefulness:** Exposing the exact variables—rules, timing, observability, defaults, transfers—that a decision-maker can actually change.

**Representation as Framing Governance:** How a strategic situation is framed—whether actors are labeled with adversarial vs. cooperative roles, or whether moves are presented simultaneously vs. sequentially—empirically alters both human and AI agent play even when underlying material payoffs are isomorphic (Tversky & Kahneman 1981; Camerer 2003). Formalization is therefore never neutral; the analyst must audit what the chosen representation hides.

---

## 4. The Four Major Representational Families

| Family | Formal Structure | Primary Analytical Lens | Controlled Loss / Blind Spot |
|---|---|---|---|
| **1. Normal (Strategic) Form** | `G = (N, S, u)`, where `S = ×_i S_i` and `u: S → R^n` | Simultaneous interdependence, strict dominance, mixed-strategy NE | Compresses timing and subgame boundaries; hides which threats are credible |
| **2. Extensive Form** | Game tree `(N, H, P, f_c, {I_i}, u)` with histories `H`, chance `f_c`, information sets `I_i` | Sequence, observability, subgames, backward induction, credible commitment | Combinatorial explosion as branches and horizons grow |
| **3. Bayesian / Type Space** | `(N, A, T, p, u)` with type profiles `t ∈ T` and interim beliefs `P(t_-i \| t_i)` | Hidden characteristics, signaling, screening, auctions, epistemic divergence | Abstracts away rich temporal rhythms unless combined with extensive trees |
| **4. Dynamic / State-Transition (Stochastic) Form** | State space `Ω`, transition kernel `q(ω' \| ω, a)`, per-stage payoffs `u_i(ω, a)` | Evolving physical, resource, capital, or ecological states under repeated play | Multiplicity and tractability barriers (Markov Perfect Equilibrium required) |

### Normal Form vs. Extensive Form & Kuhn's Theorem
Every finite extensive-form game has an associated normal-form representation where each row or column lists a complete contingent plan across all information sets. The normal form does *not* make contingency planning impossible—it makes **sequential subgame structure opaque**, so non-credible Nash equilibria look algebraically indistinguishable from subgame perfect ones.

**Perfect Recall and Kuhn's Theorem (1953):** In an extensive-form game with **perfect recall**, no player ever forgets their own past actions or prior observations. Kuhn proved that under perfect recall, every **mixed strategy** (randomizing once ex-ante over complete plans) has an outcome-equivalent **behavioral strategy** (randomizing locally at each information set), and vice versa. When perfect recall fails—as in Piccione and Rubinstein's (1997) *Absent-Minded Driver* or fragmented multi-agent teams sharing one identity without shared memory—mixed and behavioral strategies diverge, creating time-inconsistent decision paradoxes.

### Formal Bayesian Expected Utility
In a Bayesian type-space game, player `i` with realized type `t_i ∈ T_i` evaluates strategy `s_i` against opponents' type-contingent strategies `s_-i` via:

```text
EU_i(s_i | t_i) = Σ_{t_-i ∈ T_-i} P(t_-i | t_i) · u_i(s_i(t_i), s_-i(t_-i), t_i, t_-i)
```

A well-crafted type `t_i` is a **sufficient statistic** for player `i`'s private strategic reality—packaging only payoff parameters, constraints, and higher-order beliefs that actually alter best responses.

---

## 5. Modeling Primitives as Live Acts of Judgment

Amateur modelers treat players, action spaces, and rules as given facts. Expert modelcraft treats each choice as a falsifiable hypothesis:

### 1. Player Boundaries: Unitary Actor vs. Fractured Coalition
Modeling a corporation, ministry, or state as a **unitary actor** simplifies external rivalry—but becomes a fatal **representational lie** whenever internal principal-agent divergence, veto players, or departmental sabotage drives the outcome.

| Modeling Choice | When Justified | When Fatal |
|---|---|---|
| **Unitary Actor** | Tight internal alignment, single decision-maker, external rivalry dominates | Internal factions hold conflicting KPIs, veto power, or ratification rights |
| **Fractured Coalition** | Agency costs, two-level ratification, or internal holdout drives behavior | Over-splitting a unified actor adds noise without altering equilibria |

### 2. Action Space Granularity: Discrete vs. Continuous
- **Discrete actions** (`Enter / Stay Out`, `Cooperate / Defect`) expose sharp qualitative tipping points and dominance relations cleanly.
- **Continuous actions** (price `p ∈ [0, ∞)`, output `q`, effort `e`, timing `t`) capture graded adjustments, marginal best-response curves, and strategic substitutes vs. complements (Cournot vs. Bertrand)—which binary models can blur.

### 3. Placement of Institutions: Buried in Payoffs vs. Explicit in Rules
A fine, court, regulator, or platform policy can be modeled two ways:
- **Buried inside payoffs:** Subtracting an expected fine from `u_i(Defect)`. Compact, but hides whether enforcement is observable, probabilistic, corruptible, or strategic.
- **Elevated into explicit rules / players:** Modeling an auditor, court, or enforcement protocol with its own observability limits, cost of enforcement, and payoff incentives. Essential whenever institutional reform or gaming of enforcement is the subject of analysis.

---

## 6. Engineering Information Sets, Nature Moves, and Abstractions

### Merging vs. Splitting Information Sets
Placing two decision nodes in the same information set asserts formally that the moving player **cannot distinguish them**.
- **False Merging:** Collapsing nodes the player *can* actually observe destroys signaling and commitment channels.
- **False Splitting:** Assuming a player sees an unobservable move creates phantom subgames and spurious backward-induction predictions.

### Nature Moves vs. "Junk Drawers"
Nature (`Player 0`) encodes genuinely **exogenous stochastic uncertainty** with an explicit probability distribution (demand shocks, machine breakdowns, type draws). **Overloading Nature**—dumping rival reactions, institutional drift, or unmodeled player agency into a random shock—silently converts a strategic game back into parametric decision theory.

### Abstraction Pathologies: Why More Detail Can Make Strategies Worse
In large extensive-form games (such as poker or complex logistics), refining an abstraction by adding more buckets or states does **not** guarantee monotonically stronger play. **Waugh et al. (2009)** documented **abstraction pathologies** in extensive-form game solving: a finer abstraction can occasionally produce a *more exploitable* equilibrium strategy in the full game than a coarser one when local refinements unbalance imperfect-information correlations. Precision is not a linear climb; match granularity to the strategic burden and verify against the full interaction.

---

## 7. Translation Across Representations: The Second Rendering Rule

The single highest-leverage habit in modelcraft is the **Second Rendering Rule**: never trust a single formalization until you deliberately translate the problem into a second representational form to check what the first camera angle erased.

| Anchor Case | First Rendering (Blind Spot) | Second Rendering (Causal Reveal) | What Changed |
|---|---|---|---|
| **Entry Deterrence** | Normal-form matrix shows two symmetric-looking NE: `(Enter, Accommodate)` and `(Stay Out, Fight)` | Extensive-form tree exposes the post-entry subgame where `Accommodate (2) > Fight (-1)` | Eliminates incredible threat via subgame perfection |
| **Spence Labor Market** | Expanded normal-form table buries worker intent inside giant contingent columns | Bayesian extensive tree: Nature draws type → Worker signals `e` → Firm updates `μ` and pays `w(e)` | Makes single-crossing separation and off-path beliefs explicit |
| **Electronic Mail Game** | Informal finite-depth intuition assumes 1,000 confirmations approximate common knowledge | Epistemic type-space / Bayesian game over unbounded confirmation counts | Proves finite mutual knowledge `K^m` never bridges to common knowledge `C` |
| **Double-Bind Communication** | Static payoff matrix shows a flat no-win cell | Bayesian frame-uncertainty game where Sender holds private operative-frame type and penalizes meta-questions | Exposes how rational receivers lock into defensive compliance |

---

## 8. Failure Modes and Repair Table

| Failure Mode | Mechanism | Analytical Distortion | Canon Repair Move |
|---|---|---|---|
| **Collapsing Sequence into a Matrix** | Representing sequential moves as a simultaneous table | Treats idle bluffs as equivalent to credible commitments | Re-render as an extensive-form tree with explicit subgames |
| **Unitary Actor Fallacy** | Modeling a fractured organization or state as one utility maximizer | Misses internal veto players, departmental sabotage, and two-level traps | Split into principal/agent or coalition players whenever internal incentives diverge |
| **Overloading Nature** | Treating reactive strategic rivals as exogenous random shocks | Erases feedback loops and adversarial adaptation | Promote reactive actors from Nature to explicit strategic players |
| **Burying Rules in Payoffs** | Folding enforcement penalties into fixed payoff constants | Hides imperfect auditing, enforcer laziness, and rule-gaming | Elevate monitoring and adjudication into explicit rules or players |
| **Bloated Type Spaces** | Stuffing irrelevant personality trivia into player types | Destroys tractability and hides which parameter moves best responses | Prune types to the **sufficient statistic** that alters payoff orderings or beliefs |
| **Silent Imperfect Recall** | Allowing a single modeled "player" to act via uncoordinated sub-units | Violates Kuhn's Theorem; mixed and behavioral strategies become inconsistent | Split uncoordinated units into separate players with explicit communication edges |

---

## 9. Operational Doctrine for Strategic Analysis

1. **Begin With the Strategic Burden, Not a Favorite Format:** Choose Normal Form for simultaneous dominance/incentive alignment, Extensive Form for sequence/credibility, Bayesian Type Spaces for hidden traits/signaling, and State-Transition models when today's moves reshape tomorrow's state space.
2. **Audit Player Boundaries Before Drawing Payoffs:** Explicitly test whether any "single actor" contains internal factions whose incentives conflict with the stated collective goal.
3. **Name Your Controlled Omission:** State in one sentence what the model deliberately leaves out (timing, secondary stakeholders, continuous shading, institutional enforcement) and why that omission is safe—or tentative.
4. **Enforce the Second Rendering Rule on Consequential Calls:** Translate every load-bearing model into at least one alternative form (e.g., Matrix → Tree, or Unitary → Two-Level Coalition) and check whether the core conclusion survives.
5. **Keep Nature Honest:** Reserve Nature strictly for exogenous chance; never use stochastic noise to excuse unmodeled strategic reactions.
6. **Verify Perfect Recall:** If an organizational "player" has teams that act without knowing what other teams just did, model them as separate players or explicit imperfect-information nodes rather than a single omniscient agent.

---

## 10. Assistant Imitation Patterns

### Pattern 1: Applying the Second Rendering Rule
- **Naive:** *"In this supplier-buyer standoff, both (Buyer Switches, Supplier Cuts Price) and (Buyer Stays, Supplier Holds High Price) are Nash equilibria, so either outcome is equally plausible."*
- **Canon-Disciplined:** *"A simultaneous payoff matrix makes both outcomes look like symmetric Nash equilibria, but timing is load-bearing here. Re-rendering as an extensive-form tree (Second Rendering Rule): the supplier posts annual contract terms **first**, and the buyer decides whether to incur switching costs **second**. Once the supplier posts a high price, if the buyer's switching cost exceeds the savings, the buyer's threat to leave is **not subgame perfect**—unless the buyer first builds a credible dual-source outside option (Reports D and E)."*

### Pattern 2: Breaking the Unitary Actor Fallacy
- **Naive:** *"Why is Acme Corp resisting a software rollout that saves Acme USD 4 million per year? Acme is acting irrationally."*
- **Canon-Disciplined:** *"Treating 'Acme Corp' as a unitary player creates a false paradox. Re-modeling Acme as a fractured coalition separates the CFO (`+USD 4M` corporate savings) from regional operations directors (who bear `100%` of transition outage risk and lose headcount budget while capturing `0%` of the corporate savings). At the fractured-player level, quiet resistance is a rational best response; the fix requires redistributing transition risk and incentives across the internal coalition."*

---

## 11. RAG-Ready Artifacts

### Representational Camera & Second-Rendering Audit (`C-REP`)

| Field | Allowed Values / Format | Operational Purpose |
|---|---|---|
| `primary_form` | `normal` \| `extensive` \| `bayesian_type` \| `state_transition` \| `hybrid` | Makes the active theoretical lens explicit |
| `player_granularity` | `unitary_justified` \| `fractured_coalition` | Guards against the Unitary Actor Fallacy |
| `action_granularity` | `discrete` \| `continuous` | Checks whether graded effort or timing was artificially binarized |
| `institution_placement` | `buried_in_payoffs` \| `explicit_rule_or_player` | Ensures enforcement and auditability stay visible when relevant |
| `perfect_recall_status` | `verified` \| `split_into_distinct_agents` | Prevents silent Kuhn's-Theorem violations in team actors |
| `controlled_omission` | Concise list of deliberately excluded features | Keeps model limits auditable |
| `second_rendering_check` | Alternative form tested + whether main conclusion survived | Catches structural artifacts erased by the first form |

### Seven-Step Formalization Workflow
1. **State the Strategic Question:** What exact behavior, breakdown, or design choice must the model explain?
2. **Fix Player Boundaries:** Unitary or fractured? Who actually holds veto or execution power?
3. **Specify Timing & Actions:** Simultaneous or sequential? Discrete tipping points or continuous choices?
4. **Engineer Observability & Uncertainty:** Place information sets accurately; separate exogenous Nature from strategic hidden types.
5. **Choose the Revealing Form:** Pick the smallest representation preserving the causal burden.
6. **Run the Second Rendering Rule:** Re-express in a second form to catch hidden bluffs, coordination traps, or agency splits.
7. **Name the Controlled Omission:** State explicitly what was simplified away and what empirical observation would force re-modeling.

---

## 12. Boundary Discipline & Canon Continuity

| Concept | Report C Treatment | Deepened In |
|---|---|---|
| Subgame Perfection, Backward Induction & Commitment Devices | Extensive-form foundation | **[Report D](../by-report/d-sequential-strategy-and-dynamic-commitment.md)** (Sequential Strategy and Dynamic Commitment) |
| Two-Level Coalitions & Bargaining Protocols | Fractured-actor preview | **[Report E](../by-report/e-bargaining-coalition-pressure-and-surplus-division.md)** (Bargaining, Coalition Pressure, and Surplus Division) |
| Direct Mechanisms, Message Spaces & Rule Engineering | Institutions-as-rules distinction | **[Report G](../by-report/g-mechanism-design-and-institutional-engineering.md)** (Mechanism Design and Institutional Engineering) |
| Network Graphs & Adjacency Matrices | Multi-agent topology preview | **[Report I](../by-report/i-networked-games-externalities-and-systemic-inefficiency.md)** (Networked Games, Externalities, and Systemic Inefficiency) |
| Full Five-Layer Validation & Applied Reconstruction | Second-Rendering discipline | **[Report K](../by-report/k-system-reconstruction-and-applied-strategic-method.md)** (System Reconstruction and Applied Strategic Method) |

---

## 13. Source Conflict Map

- **Fable / Conceptual Minimalism vs. High-Fidelity Simulation:** Ariel Rubinstein and David Kreps emphasize parsimonious formal fables that isolate one clean causal mechanism; computational and operations-research modelers push toward rich agent-based or digital-twin simulations. **Canon Integration:** Start with the minimal formal fable (Report C) to identify the causal core and equilibrium geometry, then scale up to multi-agent simulation or digital twins ([Report K](../by-report/k-system-reconstruction-and-applied-strategic-method.md)) only once the structural mechanisms are understood—never substitute black-box simulation complexity for analytical clarity.
- **Discrete Toy Models vs. Continuous Game Formulations:** Discrete `2 × 2` games maximize pedagogical clarity but can obscure smooth reaction curves and continuous-time cooperation dynamics. **Canon Integration:** Use discrete forms to expose dominance and credibility traps, and move to continuous action/state spaces whenever marginal trade-offs (pricing, capacity, effort, congestion) carry the load.

---

## 14. Doctrine Capsule

1. Formalization is a theoretical commitment, not neutral clerical notation.
2. Every useful model practices **controlled omission**—explicitly name what you dropped.
3. Normal form exposes dominance and static NE; extensive form exposes timing, subgames, and credibility; Bayesian type spaces expose hidden traits and signaling.
4. Never trust a single camera angle: apply the **Second Rendering Rule** before acting on a model.
5. Break the **Unitary Actor Fallacy** whenever internal agency conflicts drive observed behavior.
6. Never overload **Nature** as a junk drawer for unmodeled strategic opponents.
7. More detail is not automatically better: watch for **abstraction pathologies** and preserve **perfect recall** discipline.
8. When evaluating institutional reforms, elevate enforcement and monitoring out of payoff constants into explicit rules and players.

---

## 15. What Report C Gives the Canon

Report C closes **Volume I (Foundations of Strategic Reality)** by converting the ontology of [Report A](#a-the-geometry-of-strategic-conflict--an-ontology-of-incentives-interdependence-and-equilibrium) and the epistemic structures of [Report B](#b-equilibrium-and-information--stability-beliefs-and-strategic-knowledge-systems) into disciplined **modelcraft**. With primitives, beliefs, and formalization locked in, Volume II (Reports D–G) moves into the major operating domains of time, bargaining, repetition, and institutional engineering.

---

## Primary Anchor Bibliography

- Kuhn, H. W. (1953). "Extensive Games and the Problem of Information." In H. W. Kuhn & A. W. Tucker (Eds.), *Contributions to the Theory of Games, Vol. II* (pp. 193–216). Princeton University Press.
- Tversky, A., & Kahneman, D. (1981). "The Framing of Decisions and the Psychology of Choice." *Science*, 211(4481), 453–458.
- Kreps, D. M. (1990). *Game Theory and Economic Modelling*. Oxford University Press.
- Osborne, M. J., & Rubinstein, A. (1994). *A Course in Game Theory* (Ch. 2, 6, 11). MIT Press.
- Piccione, M., & Rubinstein, A. (1997). "On the Interpretation of Decision Problems with Imperfect Recall." *Games and Economic Behavior*, 20(1), 3–24.
- Camerer, C. F. (2003). *Behavioral Game Theory: Experiments in Strategic Interaction*. Princeton University Press.
- Waugh, K., Schnizlein, D., Bowling, M., & Szafron, D. (2009). "Abstraction Pathologies in Extensive Games." *Proceedings of AAMAS 2009*.
- Waugh, K., Zinkevich, M., Johanson, M., Kan, M., Schnizlein, D., & Bowling, M. (2009). "A Practical Use of Imperfect Recall." *Proceedings of SARA 2009*.
- Rubinstein, A. (2012). *Economic Fables*. Open Book Publishers.
- Shapley, L. S. (1953). "Stochastic Games." *Proceedings of the National Academy of Sciences*, 39(10), 1095–1100.
