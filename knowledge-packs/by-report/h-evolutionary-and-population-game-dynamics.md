---
type: Reference
title: "H. Evolutionary and Population Game Dynamics — Strategy Without Deliberation"
description: "Relaxes hyper-rationality into population dynamics via ESS, Hawk-Dove, replicator flow, Rock-Paper-Scissors dynamical regimes, stochastic stability, finite Moran drift (1/3-Law), network reciprocity, organizational routines, and MARL."
tags:
  - game-theory
  - strategic-systems
  - evolutionary-games
  - replicator-dynamics
  - ess
  - population-dynamics
  - h-evo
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
  - id: zenodo-canon
    resource: "https://doi.org/10.5281/zenodo.21039265"
    title: "Stunspot's Guide to Game Theory (Zenodo archive)"
    author: "human:stunspot"
  - id: primary-anchor-bibliography
    resource: "Curated Primary Anchor Bibliography in Report H (18 canonical works)"
    title: "Primary Anchor Bibliography"
x-cd-canon: "Stunspot's Guide to Game Theory"
x-cd-canon-version: "1.2"
x-cd-report-code: "H"
x-cd-artifact-id: "H-EVO"
x-cd-volume: "Volume 3. H-J — Constraint and Specialization Layers"
x-cd-tier: "Tier 2"
---

# H. Evolutionary and Population Game Dynamics — Strategy Without Deliberation

## 1. Abstract

Report H opens **Volume III (Constraint and Specialization Layers)** by relaxing classical game theory's heaviest cognitive assumption: hyper-rational agents solving recursive belief hierarchies. In biological ecosystems, organizational routines, cultural conventions, and multi-agent reinforcement learning (MARL), strategic order emerges **without central design or deep deliberation**—driven by frequency-dependent fitness, selection, imitation, reinforcement, and random drift. Covering Maynard Smith and Price's **Evolutionarily Stable Strategy (ESS)**, verified **Hawk–Dove** math, **Replicator Dynamics** and the three **Rock–Paper–Scissors** regimes, cultural revision protocols, Skyrms's evolution of signaling, Young's **Stochastic Stability**, finite-population **Moran processes** and **Nowak's `1/3`-Law**, **Ohtsuki's `b/c > k` network reciprocity rule**, and Nelson–Winter organizational routines, Report H equips models with the `H-EVO` Population Dynamics Profile.

---

## 2. Inherited Foundations

- **From Reports A & B (`A-ONT`, `B-EPI`):** Payoff geometry, mixed strategies, Nash equilibrium, and the heavy epistemic/computational cost (PPAD-completeness) of solving equilibria by pure deduction.
- **From Reports D–G (`D-SEQ`, `E-BRG`, `F-REP`, `G-MEC`):** Repeated reciprocity (TFT, WSLS), fairness norms, and engineered rules contrasted here with decentralized, spontaneous strategic order.

Report H shifts the camera angle from **what one rational mind deduces** to **how a population of replicators flows over time**.

---

## 3. Frequency-Dependent Fitness and the Population Shift

**R. A. Fisher (1930)** noticed that evolutionary fitness is often **frequency-dependent**: the reproductive payoff of producing male versus female offspring depends on the current sex ratio of the population, driving ratios toward `50/50` where neither sex enjoys a rarity advantage. **John Maynard Smith and George Price (1973)** generalized this insight into **Evolutionary Game Theory (EGT)**.

| Dimension | Classical Non-Cooperative Theory | Evolutionary & Population Dynamics |
|---|---|---|
| **Primary Unit** | Deliberating rational player | Strategy carrier / **replicator** (gene, habit, routine, policy) |
| **Optimization Engine** | Recursive anticipation (*"I think you think..."*) | Differential survival, reproduction, imitation, or reward update |
| **Meaning of Payoff** | Cardinal utility | Growth rate / replication fitness `f_i(x)` |
| **Stability Concept** | Nash Equilibrium (NE) | **ESS**, asymptotic stability, stochastic stability |
| **Epistemic Burden** | Common knowledge & belief hierarchies | Minimal or zero—only local environmental feedback |

---

## 4. Evolutionarily Stable Strategies (ESS) and Verified Hawk–Dove Math

Ordinary Nash equilibrium is necessary but **insufficient** for evolutionary persistence: if a rare mutant strategy `μ` ties the incumbent `σ` against incumbents, neutral drift can let `μ` expand and destroy the resident convention.

### The Maynard Smith–Price Conditions (1973)
A symmetric strategy `σ` is an **Evolutionarily Stable Strategy (ESS)** if for every alternative mutant strategy `μ ≠ σ`, one of two conditions holds:
1. **Strict Nash Condition:** `π(σ, σ) > π(μ, σ)` — incumbents strictly outperform rare mutants against the resident crowd.
2. **Secondary Invasion Resistance:** If `π(σ, σ) = π(μ, σ)`, then `π(σ, μ) > π(μ, μ)` — incumbents strictly outperform mutants when encountering mutants, capping mutant expansion.

Equivalently, `σ` is an ESS iff it possesses a **uniform invasion barrier** `ε̄ > 0` such that any mutant population share `ε < ε̄` earns strictly lower fitness than `σ` (**Hofbauer & Sigmund 1998**).

### Verified Anchor Case: Hawk–Dove (Ritualized Restraint Without Treaties)
Two individuals contest a resource of value `V > 0` with injury cost `C > 0`. Hawks escalate until injured or the opponent retreats; Doves display and retreat if faced with a Hawk, sharing peacefully with another Dove:

| Player 1 \ Player 2 | Hawk (`H`) | Dove (`D`) |
|---|---|---|
| **Hawk (`H`)** | `(V - C) / 2` | `V` |
| **Dove (`D`)** | `0` | `V / 2` |

- **Case 1 (`V ≥ C`):** `H` dominates `D` (`(V - C)/2 ≥ 0` and `V > V/2`); **All-Hawk** is the unique ESS.
- **Case 2 (`0 < V < C`):** Neither pure state is an ESS (Hawks invade All-Dove since `V > V/2`; Doves invade All-Hawk since `0 > (V - C)/2`). Setting expected payoffs equal for Hawk fraction `p`:
  ```text
  E(H, p) = p · (V - C)/2 + (1 - p) · V   =   V - p(V + C)/2
  E(D, p) = p · 0         + (1 - p) · V/2 =   V/2 - pV/2
  E(H, p*) = E(D, p*)  ==>  V/2 = p* · C/2  ==>  p* = V / C
  ```
- **Numerical & Secondary-Condition Verification (`V = 4, C = 10`):** `p* = 4 / 10 = 0.4` (`40%` Hawk, `60%` Dove). Expected payoffs: `E(H) = 0.4(-3) + 0.6(4) = 1.2` and `E(D) = 0.4(0) + 0.6(2) = 1.2`. For any mutant mixture `q ≠ p*`, `E(p*, q) - E(q, q) = (C / 2) · (p* - q)² = 5(0.4 - q)² > 0`, confirming `p* = V / C` is the **unique ESS**.

---

## 5. Replicator Dynamics and the Three Rock–Paper–Scissors Regimes

**Taylor and Jonker (1978)** supplied the continuous-time dynamic showing *how* populations move across the strategy simplex `Δ`. With population share `x_i` for strategy `i`, expected fitness `f_i(x)`, and mean population fitness `f̄(x) = Σ_j x_j · f_j(x)`:

```text
dx_i / dt = x_i · [f_i(x) - f̄(x)]
```

### The Folk Theorem of Evolutionary Game Theory (Weibull 1995; Hofbauer & Sigmund 1998)
1. **Boundary Invariance:** Strategies absent from the population (`x_i = 0`) cannot appear without mutation or experimentation.
2. **NE ↔ Rest Points:** Every Nash equilibrium is a steady state of the replicator dynamic; every *interior* steady state, every *Lyapunov-stable* steady state, and every limit of an interior convergent trajectory is a Nash equilibrium.
3. **ESS ⇒ Asymptotic Stability (Converse Fails):** Every ESS is an asymptotically stable attractor under replicator dynamics—but in games with `≥ 3` strategies, an asymptotically stable rest point need not be an ESS!

### Rock–Paper–Scissors: Cycles Are Real Equilibrium Phenomena
Cyclic dominance reveals that evolutionary dynamics need not converge to a static rest point. For symmetric RPS with tie `= 0`, win `= w > 0`, and loss `= -l < 0`, the unique interior NE is `(1/3, 1/3, 1/3)`, yet its dynamic behavior splits into **three sharp regimes**:
- **Standard Zero-Sum RPS (`w = l = 1`):** `(1/3, 1/3, 1/3)` is **Lyapunov (neutrally) stable**—trajectories orbit forever in closed periodic cycles preserving `x_1 · x_2 · x_3 = const` (never converging, never exploding).
- **Good RPS (`w > l`, e.g., `w = 2, l = 1`):** Trajectories spiral **inward**—`(1/3, 1/3, 1/3)` is asymptotically stable (an ESS).
- **Bad RPS (`w < l`, e.g., `w = 1, l = 2`):** Trajectories spiral **outward** toward a boundary **heteroclinic cycle**—the population whipsaws endlessly near pure Rock, Paper, and Scissors extremes, never settling at Nash equilibrium.

---

## 6. Cultural Revision Protocols and Learning in the Dark

In human institutions and algorithmic populations, replication operates through **revision protocols** rather than biological death (**Sandholm 2010**):

| Revision Protocol | Local Update Rule | Cognitive Load | Key Dynamical Property |
|---|---|---|---|
| **Proportional Imitation** | Sample a peer; copy them with probability proportional to their payoff advantage | Low (observe one peer) | Large-population mean-field limit recovers the exact **Replicator Equation** (**Weibull 1995**) |
| **Best-Response / Fictitious Play** | Switch to the best response against current or empirical population shares | Moderate (estimate distribution) | Rapid convergence in potential games; can overshoot or cycle (Shapley game) |
| **Reinforcement Learning** | Increase action weights proportionally to realized personal reward | Low (own payoffs only) | Smooth adjustment; eliminates strictly dominated strategies (**Börgers & Sarin 1997**) |
| **Interactive Trial-and-Error (Aspiration)** | Stay when payoff meets aspiration (`Content`); search randomly when disappointed (`Discontent`) | Minimal (zero knowledge of game or opponents) | **Completely uncoupled** learning converges to pure Nash equilibria in generic games (**Young 2009**) |

---

## 7. Spontaneous Signaling, Stochastic Stability, and Punctuated Equilibrium

### Skyrms and the Evolution of Meaning (1996, 2010)
In Lewis sender–receiver signaling games with costless *"cheap talk,"* classical equilibrium analysis admits useless **babbling equilibria** alongside arbitrary mirrored signaling codes. Under replicator dynamics, tiny initial asymmetries break symmetry: successful sender–receiver correlations amplify through positive feedback until a shared code locks in without any central dictionary. In Stag Hunt games with pre-play cheap talk, honest signals stabilize Stag cooperation *only* when players can rewire interaction partners faster than deceptive Hare-hunters can invade.

### Stochastic Stability and Risk Dominance (Kandori, Mailath & Rob 1993; Young 1993, 1998)
When persistent tiny mutations or errors (`ε > 0`) perturb a population, deterministic basins can be crossed. A convention is **stochastically stable** if the population spends almost `100%` of its long-run time there as `ε → 0`.
- **Risk Dominance Wins:** In symmetric `2 × 2` coordination games (e.g., Stag Hunt), stochastic stability selects the **Risk-Dominant equilibrium** (the one with the wider basin of attraction, `x* < 1/2`) even when the rival equilibrium is strictly **Payoff-Dominant**!
- **Punctuated Equilibrium:** Social norms stay frozen for long periods until shocks or local clusters push adopters past the critical tipping threshold, triggering abrupt transition to a new convention.

---

## 8. Finite Populations, Drift, and Network Reciprocity

Deterministic differential equations assume infinite, well-mixed populations. Real groups are **finite** and **structured**.

### Finite Moran Processes and Nowak's `1/3`-Law (Nowak et al. 2004)
In a finite well-mixed population of size `N` evolving via a Moran birth–death process, random **drift** allows even inferior mutants to take over occasionally. Under neutral selection, a single mutant's fixation probability is `1 / N`.

Now consider a `2 × 2` **coordination game** (`a > c`, `d > b`)—for instance, **Tit-for-Tat (`A`) vs. Always-Defect (`B`)** in a *repeated* Prisoner's Dilemma (note: *not* a one-shot PD, where Defect strictly dominates and no interior equilibrium exists!). Let `x* = (d - b) / (a - b - c + d)` be the unstable interior threshold above which `A` outperforms `B` (so `A`'s basin of attraction has width `1 - x*`).
- **Nowak's `1/3`-Law (Large `N`, Weak Selection `w → 0`):** Selection favors a single `A` mutant invading and replacing an all-`B` population (`ρ_A > 1 / N`) **if and only if**:
  ```text
  x* < 1/3     <==>     a + 2b > c + 2d     <==>     A's basin of attraction (1 - x*) > 2/3
  ```
- Notice the sharp hierarchy of selection criteria in `2 × 2` coordination games:
  - **Risk Dominance (`x* < 1/2`, `A`'s basin `> 1/2`):** Governs long-run stochastic stability under persistent mutations.
  - **Nowak's `1/3`-Law (`x* < 1/3`, `A`'s basin `> 2/3`):** Required for weak selection to boost a *single* mutant's fixation probability above neutral drift `1/N`.

### Network Reciprocity: The `b / c > k` Rule (Ohtsuki et al. 2006)
In a well-mixed population, one-shot altruists (paying cost `c` to give benefit `b`) are wiped out by defectors. On a structured social network or lattice, cooperators survive in **assortative clusters** interacting mainly with neighbors. **Ohtsuki, Hauert, Lieberman, and Nowak (2006)** proved a crisp threshold for death–birth updating under weak selection on a degree-`k` regular graph: **natural selection favors cooperation over defection if and only if**:

```text
b / c > k    (benefit-to-cost ratio exceeds average number of neighbors)
```

Sparse, clustered neighborhoods sustain cooperation far more easily than dense anonymous crowds.

---

## 9. Organizational Routines and Multi-Agent Reinforcement Learning (MARL)

- **Organizational Routines as Replicators (Nelson & Winter 1982):** Firms are not unitary calculators; they are bundles of habitual **routines**—standard operating procedures acting as organizational "genes." Routines stabilize internal truces and encode tacit skill, while market competition selects among firms carrying different routine bundles and drives trial-and-error search when performance falls below aspiration.
- **MARL as Evolutionary Dynamics (Bloembergen et al. 2015):** Multi-agent reinforcement learners (Q-learning, policy gradient, fictitious self-play) update policies iteratively from local rewards without explicit belief hierarchies. Their learning dynamics map directly onto evolutionary dynamics—meaning MARL collectives can converge to Nash equilibria, fall into Bad-RPS cycles, lock into risk-dominant traps, or autonomously discover tacit collusion ([Report F](./f-repeated-interaction-reputation-and-the-shadow-of-the-future.md)).

---

## 10. Failure Modes and Repair Table

| Failure Mode | Mechanism | Analytical Distortion | Canon Repair Move |
|---|---|---|---|
| **One-Shot PD / `1/3`-Law Confusion** | Applying Nowak's `1/3`-Law to one-shot PD or reversing `x* < 1/3` as "basin `> 1/3`" | Claiming cooperation easily invades a well-mixed one-shot PD | Restrict `1/3`-Law to `2 × 2` coordination games (e.g., repeated TFT vs. AllD) and verify `x* < 1/3` (basin `> 2/3`) |
| **Well-Mixed Assumption Bias** | Treating clustered networks as uniform random mixing | Under-predicting local enclaves, viral subcultures, or network reciprocity | Check degree `k` and clustering (`b / c > k`) before ruling out cooperative pockets |
| **Static-Convergence Fallacy** | Assuming evolutionary systems always settle at a fixed point | Missing persistent cyclic dynamics in competitive or MARL ecosystems | Test for cyclic dominance (Good vs. Zero-Sum vs. Bad RPS) and boundary heteroclinic cycles |
| **Infinite-Population Drift Blindness** | Applying deterministic ODEs to small teams, boards, or niche markets (`N` small) | Ignoring random fixation of suboptimal strategies by finite drift | Evaluate effective population size `N_e` and Moran fixation probabilities |
| **Payoff-Dominance Optimism** | Expecting populations to evolve toward the highest-welfare equilibrium | Missing lock-in to inferior **risk-dominant** conventions | Check risk dominance (`x* < 1/2`), switching thresholds, and punctuated transition barriers |
| **Mutation-Free Boundary Blindness** | Forgetting replicator dynamics cannot invent absent strategies (`x_i = 0`) | Assuming better strategies appear automatically | Audit sources of experimentation, entry, R&D search, or institutional innovation |

---

## 11. Operational Doctrine for Strategic Analysis

1. **Switch to Population Dynamics When Cognition Is Shallow or Scale Is Large:** Use EGT instead of high-order belief refinements whenever behavior propagates by imitation, habit, market selection, or algorithmic gradient updates.
2. **Diagnose the Revision Protocol Explicitly:** Ask *how* agents switch—peer imitation (replicator), local best response, personal reinforcement, or aspiration search—because protocol choice alters both speed and stability.
3. **Check Risk Dominance vs. Payoff Dominance:** If an efficient norm has a narrow basin of attraction, random errors and timid imitators will drag the population back to the safer risk-dominant convention unless coordinated intervention pushes adoption across the tipping point.
4. **Separate Well-Mixed vs. Structured Interaction:** Verify whether cooperators or innovators can cluster locally (`b / c > k`) or are constantly exposed to global predation.
5. **Distinguish Finite Drift from Selection:** In small cohorts, luck and timing can fixate mediocre practices; do not mistake every surviving organizational routine for an optimal ESS.

---

## 12. Assistant Imitation Patterns

### Pattern 1: Diagnosing Sticky Mediocre Norms via Risk Dominance
- **Naive:** *"Our new collaborative workflow gives everyone a `20%` productivity gain over legacy email chains, so once a few teams adopt it, it will naturally spread across the entire company."*
- **Canon-Disciplined:** *"Workflow adoption is a **Stag Hunt** coordination game, not a dominant-strategy upgrade: adopting the new tool alone while colleagues stay on email incurs a heavy coordination loss. Even though the new workflow is **payoff-dominant**, legacy email is **risk-dominant** with a wide basin of attraction. Under imitation dynamics and occasional errors (Young's stochastic stability), isolated early adopters will get dragged back to email. To cross the tipping threshold, seed an entire interdependent cluster (`network reciprocity`) or enforce a synchronized cutover date."*

### Pattern 2: Reading Cyclic Competition Without Hunting for a Static Equilibrium
- **Naive:** *"Because competitors keep rotating between low-price bundling, premium unbundling, and freemium tiers every 18 months, executives must be making irrational mistakes."*
- **Canon-Disciplined:** *"That pattern matches **cyclic dominance (Rock–Paper–Scissors dynamics)**: unbundling beats bloated bundles, freemium beats unbundled subscriptions, and full-suite bundling beats freemium conversion. Under imitation and market selection, cyclic payoffs produce persistent **oscillations or outward heteroclinic cycles** around the mixed Nash point rather than a static equilibrium. Strategic advantage comes from anticipating the next phase transition—not searching for a permanently dominant pricing tier."*

---

## 13. RAG-Ready Artifacts

### Population & Evolutionary Dynamics Profile (`H-EVO`)

| Field | Allowed Values / Format | Operational Purpose |
|---|---|---|
| `replicator_unit` | `trait` \| `norm_convention` \| `org_routine` \| `marl_policy` | Identifies what actually copies and survives |
| `population_scale` | `large_deterministic` \| `finite_stochastic_drift (N_e)` | Flags whether ODE replicator or Moran fixation governs |
| `revision_protocol` | `imitation` \| `best_response` \| `reinforcement` \| `aspiration_trial_error` | Matches local behavioral updating to dynamical predictions |
| `stability_regime` | `pure_ESS` \| `mixed_ESS (p*)` \| `cyclic_RPS` \| `risk_dominant_stochastic` | Prevents mistaking cycles or metastable norms for static ESS |
| `assortment_topology` | `well_mixed` \| `clustered_network (b/c vs k)` | Checks whether local enclaves sustain cooperation or innovation |
| `invasion_barrier` | Threshold `x*` (`1/2` risk dominance; `1/3` weak-selection Moran) | Quantifies tipping-point mass required for norm shift |

### Evolutionary Population Checklist
1. What is the **replicator** (routine, norm, algorithm), and does a source of **variation/experimentation** exist to introduce missing strategies?
2. Is the population large enough for deterministic selection, or small enough for **finite drift**?
3. What **revision protocol** (imitation, reinforcement, aspiration) drives switching?
4. Is the system converging to an **ESS**, trapped in a **risk-dominant** inferior convention, or oscillating in a **cyclic dominance** loop?
5. Does **network clustering** protect minority cooperators or innovators (`b / c > k`)?

---

## 14. Boundary Discipline & Canon Continuity

| Concept | Report H Treatment | Deepened In |
|---|---|---|
| Network Graphs, Congestion, Cascades & Spectral Eigenvalues | Assortment & clustering preview (`b/c > k`) | **[Report I](./i-networked-games-externalities-and-systemic-inefficiency.md)** (Networked Games, Externalities, and Systemic Inefficiency) |
| Diagnosing Locked-In Traps & Organizational Routine Inertia | Routine evolution baseline | **[Report J](./j-strategic-failure-and-diagnostic-analysis.md)** (Strategic Failure and Diagnostic Analysis) |
| Multi-Level Selection Among Institutions & Governance Regimes | Strategy-level evolution | **[Report L](./l-institutional-evolution-and-strategic-ecology.md)** (Institutional Evolution and Strategic Ecology) |

---

## 15. Source Conflict Map

- **Adaptive Selection Optimism vs. Path-Dependent Lock-In:** Simple evolutionary metaphors assume *"survival of the fittest"* weeds out inefficiency; stochastic EGT and finite-population theory (Young 1998; Hofbauer & Sigmund 1998) prove selection routinely locks into **risk-dominant suboptimal conventions**, Bad-RPS cycles, or drift-fixated mediocre routines. **Canon Integration:** Never equate evolutionary survival with global optimality—treat ESS and stochastic stability as tests of *invasion resistance*, not social welfare.
- **Imitation Replicator vs. Uncoupled Aspiration Learning:** Replicator models assume agents observe peers' strategies and payoffs; many real systems hide peers' internal payoffs entirely. **Canon Integration:** When peer payoffs are opaque, switch from imitation dynamics to **aspiration / trial-and-error learning** (Young 2009) or reinforcement dynamics.

---

## 16. Doctrine Capsule

1. Strategic order does not require hyper-rational deliberation: frequency-dependent selection and imitation can solve games automatically.
2. An **ESS** beats Nash equilibrium by resisting rare mutant invasions (`π(σ, σ) > π(μ, σ)`, or tie + `π(σ, μ) > π(μ, μ)`).
3. In **Hawk–Dove** (`0 < V < C`), selection stabilizes a mixed equilibrium at `p* = V / C`—ritualized restraint without treaties.
4. Every ESS is asymptotically stable under replicator dynamics, yet **cyclic dominance (RPS)** can orbit forever or spiral into boundary chaos.
5. Under persistent small errors, **stochastic stability** selects **risk-dominant** conventions (`x* < 1/2`), even when payoff-dominant alternatives exist.
6. In large finite well-mixed coordination games under weak selection, **Nowak's `1/3`-Law** requires `x* < 1/3` (mutant's basin `> 2/3`) to beat neutral drift `1/N`.
7. **Network reciprocity** flips cooperation's fate when local clustering satisfies `b / c > k` (Ohtsuki et al. 2006).
8. Organizational routines and MARL policies act as replicators—audit what the selection environment actually rewards, not what the mission statement proclaims.

---

## 17. What Report H Gives the Canon

Report H adds the **Spontaneous-Order Engine** to the canon: explaining how norms, organizational routines, signaling codes, and algorithmic behaviors stabilize, cycle, or tip across populations without central design. [Report I](./i-networked-games-externalities-and-systemic-inefficiency.md) now opens the explicit geometry of **networks, externalities, congestion, cascades, and the Price of Anarchy**.

---

## Primary Anchor Bibliography

- Fisher, R. A. (1930). *The Genetical Theory of Natural Selection*. Clarendon Press.
- Maynard Smith, J., & Price, G. R. (1973). "The Logic of Animal Conflict." *Nature*, 246, 15–18.
- Taylor, P. D., & Jonker, L. B. (1978). "Evolutionary Stable Strategies and Game Dynamics." *Mathematical Biosciences*, 40(1–2), 145–156.
- Maynard Smith, J. (1982). *Evolution and the Theory of Games*. Cambridge University Press.
- Nelson, R. R., & Winter, S. G. (1982). *An Evolutionary Theory of Economic Change*. Harvard University Press.
- Kandori, M., Mailath, G. J., & Rob, R. (1993). "Learning, Mutation, and Long Run Equilibria in Games." *Econometrica*, 61(1), 29–56.
- Young, H. P. (1993). "The Evolution of Conventions." *Econometrica*, 61(1), 57–84.
- Weibull, J. W. (1995). *Evolutionary Game Theory*. MIT Press.
- Skyrms, B. (1996). *Evolution of the Social Contract*. Cambridge University Press.
- Börgers, T., & Sarin, R. (1997). "Learning Through Reinforcement and Replicator Dynamics." *Journal of Economic Theory*, 77(1), 1–14.
- Hofbauer, J., & Sigmund, K. (1998). *Evolutionary Games and Population Dynamics*. Cambridge University Press.
- Young, H. P. (1998). *Individual Strategy and Social Structure: An Evolutionary Theory of Institutions*. Princeton University Press.
- Nowak, M. A., Sasaki, A., Taylor, C., & Fudenberg, D. (2004). "Emergence of Cooperation and Evolutionary Stability in Finite Populations." *Nature*, 428, 646–650.
- Ohtsuki, H., Hauert, C., Lieberman, E., & Nowak, M. A. (2006). "A Simple Rule for the Evolution of Cooperation on Graphs and Social Networks." *Nature*, 441, 502–505.
- Young, H. P. (2009). "Learning by Trial and Error." *Games and Economic Behavior*, 65(2), 626–643.
- Sandholm, W. H. (2010). *Population Games and Evolutionary Dynamics*. MIT Press.
- Skyrms, B. (2010). *Signals: Evolution, Learning, and Information*. Oxford University Press.
- Bloembergen, D., Tuyls, K., Hennes, D., & Kaisers, M. (2015). "Evolutionary Dynamics of Multi-Agent Learning: A Survey." *Journal of Artificial Intelligence Research*, 53, 659–697.
