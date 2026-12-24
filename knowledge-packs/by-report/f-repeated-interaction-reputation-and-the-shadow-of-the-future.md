---
type: Reference
title: "F. Repeated Interaction, Reputation, and the Shadow of the Future — Cooperation, Punishment, and Relational Stability"
description: "Maps how continuation value sustains cooperation across discount thresholds, Friedman and Fudenberg-Maskin Folk Theorems, optimal penal codes, renegotiation-proofness, monitoring regimes, reputation, and relational contracts."
tags:
  - game-theory
  - strategic-systems
  - repeated-games
  - folk-theorem
  - reputation
  - relational-contracts
  - f-rep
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
  - id: zenodo-canon
    resource: "https://doi.org/10.5281/zenodo.21039265"
    title: "Stunspot's Guide to Game Theory (Zenodo archive)"
    author: "human:stunspot"
  - id: primary-anchor-bibliography
    resource: "Curated Primary Anchor Bibliography in Report F (20 canonical works)"
    title: "Primary Anchor Bibliography"
x-cd-canon: "Stunspot's Guide to Game Theory"
x-cd-canon-version: "1.2"
x-cd-report-code: "F"
x-cd-artifact-id: "F-REP"
x-cd-volume: "Volume 2. D-G — Major Operating Domains"
x-cd-tier: "Tier 2"
---

# F. Repeated Interaction, Reputation, and the Shadow of the Future — Cooperation, Punishment, and Relational Stability

## 1. Abstract

One-shot strategic conflicts trap rational players in mutual defection; repeated interaction transforms the stage game by turning **future continuation value** into present-day enforcement. Report F establishes the complete grammar of ongoing strategic relationships: discount factors and exact cooperation thresholds, finite-horizon unraveling and the Benoit–Krishna escape, **Friedman Nash Reversion vs. the Fudenberg–Maskin Minmax Folk Theorem**, **Abreu's Optimal Penal Codes**, **Farrell–Maskin Renegotiation-Proofness**, perfect vs. imperfect public (**APS Factorization**) vs. private monitoring regimes, **KMRW reputation building**, **Baker–Gibbons–Murphy relational contracts**, and large-group / algorithmic collusion limits—packaged operationally in the `F-REP` Relational Stability Card.

---

## 2. Inherited Foundations

- **From [Report A](./a-the-geometry-of-strategic-conflict.md) (`A-ONT`):** One-shot Prisoner's Dilemma (`T > R > P > S`), dominant-strategy Nash traps, and cardinal utility.
- **From [Report B](./b-equilibrium-and-information.md) (`B-EPI`):** Public vs. private signals, incomplete-information types, and Bayesian belief updating.
- **From [Report D](./d-sequential-strategy-and-dynamic-commitment.md) (`D-SEQ`):** Subgame Perfect Equilibrium (SPE), backward induction, and credible vs. non-credible punishment.
- **From [Report E](./e-bargaining-coalition-pressure-and-surplus-division.md) (`E-BRG`):** Inside vs. outside options and surplus-sharing stability.

Report F answers how cooperation, restraint, and unwritten relational norms self-enforce **without external courts**—and exactly why they unravel when horizons shorten, monitoring blurs, or noise sparks retaliation spirals.

---

## 3. Continuation Value and the Discount Factor (`δ`)

In a repeated game, a player evaluates not a single payoff but a discounted stream:

```text
V_i = Σ_{t=0}^∞ δ^t · u_i(a^t)     (normalized average payoff: (1 - δ) · V_i)
```

The **discount factor `δ ∈ (0, 1)`** encodes two distinct forces simultaneously:
1. **Patience:** `δ = 1 / (1 + r)` where `r` is the per-period interest or impatience rate.
2. **Continuation Probability:** The probability `p_cont` that the relationship survives into the next period (combining both: `δ_eff = p_cont / (1 + r)`).

### Verified Cooperation Threshold in the Infinitely Repeated Prisoner's Dilemma
Using [Report A](./a-the-geometry-of-strategic-conflict.md)'s canonical PD payoffs (`T = 5` Temptation, `R = 3` Reward, `P = 1` Punishment, `S = 0` Sucker) under **Grim Trigger** (cooperate until any defection occurs, then play `D` forever):
- **Value of Perpetual Cooperation:** `V_C = R / (1 - δ)`.
- **Value of One-Shot Deviation Followed by Permanent `(D, D)`:** `V_D = T + δ · P / (1 - δ)`.
- **Self-Enforcement Condition (`V_C ≥ V_D`):**
  ```text
  R / (1 - δ) ≥ T + δ · P / (1 - δ)
  R           ≥ T(1 - δ) + δ · P
  δ(T - P)    ≥ T - R
  δ           ≥ (T - R) / (T - P)
  ```
- **Numerical Check (`T=5, R=3, P=1`):** `δ ≥ (5 - 3) / (5 - 1) = 2 / 4 = 0.5`. At `δ = 0.5`: `V_C = 3 / 0.5 = 6`, and `V_D = 5 + 0.5 × (1 / 0.5) = 6`. Below `δ = 0.5`, the shadow of the future is too light and cooperation collapses; at or above `0.5`, mutual cooperation is an SPE!

---

## 4. Horizons: Finite Unraveling vs. the Folk Theorem

### Finite Horizons and Backward-Induction Unraveling
If a Prisoner's Dilemma is repeated for a **commonly known, fixed number of rounds `T`**:
- In round `T`, there is no tomorrow (`δ_eff = 0`), so both rational players play the unique stage-game Nash equilibrium `(D, D)`.
- Because round `T` play cannot depend on round `T - 1`, players defect in `T - 1` as well—unraveling all the way to round `1`.

**The Benoit–Krishna Escape (1985):** Unraveling depends on the stage game having a **unique** Nash equilibrium payoff. If the stage game has **multiple Nash equilibria yielding distinct payoffs** for the players, cooperation can be sustained through most of a finite horizon by promising the "good" stage-game NE in the final rounds after cooperation and threatening the "bad" stage-game NE after defection.

### Indefinite Horizons and Two Distinct Folk Theorems
When there is no fixed terminal round (indefinite repetition with `δ > 0`), backward-induction unraveling is blocked. **Crucially, keep two classic Folk Theorems distinct:**

| Theorem | Punishment Mechanism | Sustainable Payoff Set (for high `δ`) | Subgame Perfection Mechanism |
|---|---|---|---|
| **Friedman (1971) Nash Reversion** | Permanent reversion to a static **stage-game Nash equilibrium** (e.g., Grim Trigger to `(D, D)`) | Any feasible payoff vector **strictly dominating a static stage-game NE** | Automatically SPE because static NE played forever is an SPE |
| **Fudenberg & Maskin (1986) Minmax Folk Theorem** | Finite severe **minmax punishment** phase followed by reward phase (requiring full dimensionality for `n ≥ 3`) | **Every** feasible, strictly individually rational payoff above each player's **minmax** level | Punishers receive a slight post-punishment bonus if they carry out the minmax phase, ensuring credibility even when minmax is *not* a stage-game NE |

*Critical Correction:* In `2`-player Prisoner's Dilemma, static NE `(D, D)` happens to equal the minmax payoff `P`, so casual summaries confuse them. In general games (such as Cournot oligopoly or `n ≥ 3` games), reverting to a non-Nash minmax action *forever* is **not** subgame perfect—sustaining payoffs all the way down to minmax requires Fudenberg–Maskin / Abreu finite punishment-and-reward architectures.

---

## 5. Penal Codes, Forgiveness, and Renegotiation-Proofness

### Optimal Penal Codes: Abreu's Stick-and-Carrot (1986, 1988)
**Dilip Abreu** proved that any SPE payoff can be supported by **simple strategy profiles** using a **Stick-and-Carrot** penal code:
1. **The Stick:** A short, maximally harsh punishment phase driving the deviator's continuation value down to the worst sustainable SPE payoff.
2. **The Carrot:** Rapid return to the efficient cooperative path once the stick is endured.
3. **Recursive Enforcement:** Any player who fails to help punish the deviator becomes the immediate target of the exact same stick-and-carrot code.

### Noise Resilience: Tit-for-Tat vs. Win-Stay Lose-Shift (Pavlov)
Under implementation noise (occasional accidental defections), Grim Trigger is catastrophic—one typo destroys cooperation forever.
- **Tit-for-Tat (TFT, Axelrod 1984):** Provocable and forgiving, yet vulnerable to **echo vendettas** (`C/D` alternating loops) after a single random error unless softened into **Generous TFT** (forgiving with probability `p > 0`) or **Contrite TFT**.
- **Win-Stay Lose-Shift (WSLS / Pavlov, Nowak & Sigmund 1993):** Repeats an action after high payoffs (`R` or `T`) and switches after low payoffs (`P` or `S`). Self-corrects mutual-defection accidents in one step (`(D, D) → (C, C)`), though vulnerable to permanent exploitation by Always-Defect (`AllD`) in uncalibrated environments.

### The Renegotiation Problem (Farrell & Maskin 1989)
Permanent Nash reversion hurts the punisher just as much as the deviator. After a defection, both players have a mutual incentive to *"let bygones be bygones"* and renegotiate back to `(C, C)`—which destroys deterrence ex-ante!
- **Weakly Renegotiation-Proof (WRP):** No continuation payoff profile of the equilibrium strictly Pareto-dominates another continuation profile of the same equilibrium.
- **How WRP Punishes in PD (Asymmetric Penance):** Instead of punishing via mutually destructive `(D, D)`, the deviator serves `k` rounds of **asymmetric penance**—playing `C` while the punisher plays `D`, earning the punisher `T > R` (`5 > 3`)—before restoring `(C, C)`. Because the punisher *strictly profits* from executing penance, the deviator cannot talk the punisher into early forgiveness!

---

## 6. Monitoring Regimes: Perfect, Public, and Private

Continuation value deters defection only if defection can be detected and attributed:

| Monitoring Regime | What Players Observe | Analytical Structure & Key Result | Main Failure Mode |
|---|---|---|---|
| **Perfect Monitoring** | Exact actions of all players each round | Common history; standard Folk Theorem applies | Vulnerable to unmodeled noise and renegotiation |
| **Imperfect Public Monitoring** | Shared noisy public signal (e.g., market price in **Green & Porter 1984**) | **APS Factorization** (Abreu, Pearce & Stacchetti 1990): Perfect Public Equilibria (PPE) factor recursively into current payoff + continuation value; periodic price wars occur *on the equilibrium path* after bad demand shocks | Efficiency loss from unavoidable false-positive punishment triggers |
| **Imperfect Private Monitoring** | Distinct private noisy signals per player | No shared history; beliefs diverge rapidly; sustaining cooperation requires high correlation, explicit communication, or delicate belief-free equilibria (**Ely & Välimäki 2002**) | Asymmetric retaliation cycles where both sides perceive themselves as victims |

---

## 7. Reputation Effects and Relational Contracts

### The KMRW Reputation Effect (Kreps, Milgrom, Roberts & Wilson 1982)
Even in a **finitely repeated** game (such as Selten's Chain Store Paradox or finite PD), introducing an arbitrarily small prior probability `ε > 0` that a player is a committed "tough" or "TFT" type breaks backward-induction unraveling. A fully rational player profitably **masquerades** as the tough/cooperative type throughout most of the horizon to build posterior reputation `μ`, milking or abandoning the reputation only near the final rounds. Under noisy observation, reputation **decays** over time (**Cripps, Mailath & Samuelson 2004**), requiring periodic costly actions to renew credibility.

### Relational Contracts: Observability vs. Verifiability (Baker, Gibbons & Murphy 2002)
Organizations run on **relational contracts**—informal, self-enforcing agreements sustained by the shadow of the future when performance is **observable** to the trading partners but **unverifiable** to an outside court (e.g., subjective effort, quality, teamwork).
- **The Integration Trade-Off:** Comparing vertical integration (employee works with firm-owned asset) vs. non-integration (independent supplier owns the asset), **non-integration can sometimes support stronger relational contracts** when the supplier's ability to sell the asset elsewhere raises the supplier's fallback recourse and reduces the buyer's temptation to renege on informal promises! Conversely, when the supplier would exploit external spot-market windfalls by holding up the buyer, firm ownership stabilizes the relational contract.

---

## 8. Large Groups and Algorithmic Tacit Collusion

- **Large-Group Monitoring Bottleneck (Kandori 1992; Fudenberg, Levine & Pesendorfer 1998):** Sustaining cooperation in large populations requires either **community enforcement** with reliable personal reputation ledgers (matching institutions, credit bureaus, trade guilds) or sufficiently informative per-capita monitoring signals. When only coarse aggregate outcomes are visible across many anonymous agents, individual deviation disappears into noise and cooperation collapses unless monitoring is localized or tokenized.
- **Algorithmic Tacit Collusion (Calvano et al. 2020):** Independent Q-learning pricing algorithms interacting repeatedly in simulated oligopoly markets consistently learn **supra-competitive pricing** supported by finite-duration price-war punishments—achieving tacit collusion through reward-driven reinforcement without explicit communication or collusive programming. Governance must inspect learned punishment dynamics, not merely explicit message logs.

---

## 9. Failure Modes and Repair Table

| Failure Mode | Mechanism | Analytical Distortion | Canon Repair Move |
|---|---|---|---|
| **Endgame Unraveling** | Approaching a known terminal date (`δ_eff → 0`) | Sudden "grab-and-go" looting, vendor defection, or quality collapse near contract end | Mask/randomize termination, link reputation across a multi-game market, or add post-term escrows/clawbacks |
| **Noise-Triggered Echo Spiral** | Applying zero-tolerance Grim Trigger or strict TFT to noisy telemetry | Permanent destructive punishment triggered by a single innocent error | Build **lenience** (tolerance band), **forgiveness** (finite duration), and **public verification** into triggers |
| **Friedman / Minmax Confusion** | Assuming permanent non-Nash minmax reversion is subgame perfect | Claiming an equilibrium is self-enforcing when punishers would refuse to punish | Check whether the punishment phase is a stage-game NE (Friedman) or requires Abreu/Fudenberg–Maskin reward phases |
| **Renegotiation Collapse** | Relying on mutually ruinous punishment that both sides prefer to waive | Deterrence evaporates once deviators anticipate rational forgiveness | Use **asymmetric penance** (where the punisher gains during enforcement) or automated third-party penalties |
| **Asymmetric Future Stakes** | Pairing a long-horizon party with a short-horizon counterparty | Short-horizon partner raids surplus while long-horizon partner absorbs losses | Rebalance horizon via upfront bonds, staged milestones, or milestone-linked holdbacks |
| **Post-Award Governance Drop-Off** | Treating a long-term contract as finished once signed | Value leakage through unmonitored drift, unchallenged change orders, and eroded SLA compliance | Operate ongoing relational governance: clear observable KPIs, scheduled reviews, and credible renewal linkage |

---

## 10. Operational Doctrine for Strategic Analysis

1. **Test the Discount Threshold Numerically:** Estimate `(T - R) / (T - P)` before claiming a relationship will self-enforce; if short-term temptation dwarfs continuation value, informal trust will fail.
2. **Audit the Monitoring Architecture Before Prescribing Reciprocity:** Ask whether deviations are *publicly observed*, *privately and noisily observed*, or *invisible*. If monitoring is private and noisy, add a public reconciliation mechanism before relying on decentralized enforcement.
3. **Separate Observable from Verifiable Terms:** Use formal court-enforceable contracts for verifiable metrics and relational contracts (backed by continuation value and renewal options) for subjective quality—and watch how asset ownership changes fallback temptation (Baker–Gibbons–Murphy).
4. **Build Noise-Tolerant, Renegotiation-Proof Sanctions:** Avoid brittle nuclear punishments in noisy operations; prefer finite, calibrated, asymmetric penalties that the enforcer actually has an incentive to execute.
5. **Manage Horizon Endings Explicitly:** Whenever a contract, leadership term, or partnership approaches a visible sunset, install escrows, transition holdbacks, or external reputational linkages *before* endgame unraveling begins.

---

## 11. Assistant Imitation Patterns

### Pattern 1: Checking the Self-Enforcement Threshold & Endgame Risk
- **Naive:** *"Our 12-month vendor contract has a strong mutual relationship, so the vendor will keep staffing senior engineers through Month 12 even though we announced we are bringing the function in-house next year."*
- **Canon-Disciplined:** *"Announcing in-house insourcing drove the vendor's effective continuation probability (`δ_eff`) toward zero, triggering **finite-horizon endgame unraveling**. Once the renewal shadow vanishes, rotating senior engineers to new prospects becomes the vendor's dominant short-term best response. Restore continuation value immediately via a milestone-gated retention bonus, deliverable acceptance holdbacks, or an explicitly contracted transition-fee schedule."*

### Pattern 2: Fixing Private-Monitoring Retaliation Spirals
- **Naive:** *"Both regional sales teams should automatically match any rival discount they hear about from customers to deter undercutting."*
- **Canon-Disciplined:** *"Relying on customer-reported rumors puts the firms in **imperfect private monitoring**: customers have an incentive to exaggerate rival quotes, so noisy private signals trigger false-positive retaliation spirals where both sides believe the other defected first. Replace unilateral rumor-retaliation with a verifiable **public-signal audit** (requiring written competitor quotes) and a bounded, finite response rule rather than Grim Trigger escalation."*

---

## 12. RAG-Ready Artifacts

### Repeated-Interaction & Relational Stability Card (`F-REP`)

| Field | Allowed Values / Format | Operational Purpose |
|---|---|---|
| `horizon_regime` | `finite_known` \| `indefinite_stochastic` \| `endgame_approaching` | Detects backward-induction unraveling risk |
| `delta_threshold_check` | `δ ≥ (T-R)/(T-P)` status + stake symmetry | Verifies whether continuation value outweighs temptation |
| `monitoring_regime` | `perfect` \| `imperfect_public` \| `imperfect_private` \| `unobservable` | Determines whether synchronized punishment is feasible |
| `penal_code_design` | `nash_reversion` \| `stick_and_carrot` \| `forgiving_noisy` \| `wrp_asymmetric_penance` | Guards against noise spirals and renegotiation collapse |
| `contract_layer` | `formal_verifiable` \| `relational_observable` \| `braided` | Matches enforcement channel to evidentiary reality |
| `reputation_and_scale` | `bilateral_direct` \| `community_ledger` \| `algorithmic_high_freq` | Flags large-group attribution decay or algorithmic tacit collusion |

### Repeated-Game Stability Checklist
1. Is the relationship's end date **visible** (inviting endgame unraveling), or indefinite?
2. Does each party's **discounted continuation value** strictly exceed their one-shot temptation to defect?
3. Are deviations detected via a **shared public signal**, or noisy private impressions prone to echo spirals?
4. Would the punisher actually prefer executing the planned punishment—or **renegotiate** it away?
5. Are the performance dimensions **court-verifiable** (formal contract) or only **partner-observable** (relational contract)?

---

## 13. Boundary Discipline & Canon Continuity

| Concept | Report F Treatment | Deepened In |
|---|---|---|
| Formal Mechanisms, Escrows & Braided Contracts | Relational vs. formal boundary | **[Report G](./g-mechanism-design-and-institutional-engineering.md)** (Mechanism Design and Institutional Engineering) |
| Population-Level TFT/WSLS Evolution & Network Reciprocity | Bilateral repeated-strategy anchor | **[Report H](./h-evolutionary-and-population-game-dynamics.md)** (Evolutionary and Population Game Dynamics) |
| Networked Algorithmic Collusion & Supply-Chain Shadows | Bilateral & oligopoly monitoring | **[Report I](./i-networked-games-externalities-and-systemic-inefficiency.md)** (Networked Games, Externalities, and Systemic Inefficiency) |
| Diagnosing Endgame Collapse & Post-Award Leakage | Pathologies of repeated play | **[Report J](./j-strategic-failure-and-diagnostic-analysis.md)** (Strategic Failure and Diagnostic Analysis) |

---

## 14. Source Conflict Map

- **Folk Theorem Abundance vs. Empirical Equilibrium Selection:** The Folk Theorem proves that *almost anything* is an equilibrium for patient players—making the theorem weak at unique prediction on its own. **Canon Integration:** Combine Folk Theorem feasibility checks with renegotiation-proofness, focal norms, monitoring precision, and institutional design (Reports G and K) to narrow which equilibrium a real system actually inhabits.
- **Formal Contracts Crowding Out vs. Scaffolding Relational Trust:** Some behavioral studies show explicit monetary fines can crowd out intrinsic norms (Gneezy & Rustichini 2000), while relational-contracting theory (Baker, Gibbons & Murphy 2002; Hadfield & Bozovic 2016) shows formal clarity often *supports* informal trust. **Canon Integration:** Never replace a working norm with a weak fine that prices compliance cheaply; use formal contracts to make *what counts as breach* publicly observable so relational enforcement fires cleanly.

---

## 15. Doctrine Capsule

1. Repeated play converts a one-shot Nash trap into self-enforcing cooperation iff `δ ≥ (T - R) / (T - P)`.
2. A visible, known endpoint shrinks `δ_eff → 0` and triggers **endgame unraveling** unless multiple stage-game equilibria or external reputational linkages intervene.
3. Keep **Friedman Nash Reversion** distinct from the **Fudenberg–Maskin Minmax Folk Theorem**—permanent non-Nash punishment is not subgame perfect.
4. In noisy environments, zero-tolerance **Grim Trigger** self-destructs; use finite, noise-tolerant **Stick-and-Carrot** or forgiving protocols.
5. Guard against rational forgiveness (**Renegotiation-Proofness**) by designing asymmetric penalties the punisher is willing to execute.
6. **Public monitoring** supports synchronized equilibria (APS Factorization); **private noisy monitoring** fractures common history and triggers vendettas.
7. Informal **relational contracts** govern observable-but-unverifiable performance, and asset ownership shifts who is tempted to renege.
8. High-frequency learning algorithms can discover **tacit collusion** autonomously through learned punishment strategies—without ever exchanging a message.

---

## 16. What Report F Gives the Canon

Report F supplies the **Temporal Enforcement Engine**: exact patience thresholds, monitoring-regime architecture, reputation dynamics, and relational contract discipline. [Report G](./g-mechanism-design-and-institutional-engineering.md) now pivots from analyzing given repeated rules to **actively engineering institutions via Mechanism Design**.

---

## Primary Anchor Bibliography

- Friedman, J. W. (1971). "A Non-Cooperative Equilibrium for Supergames." *Review of Economic Studies*, 38(1), 1–12.
- Kreps, D. M., Milgrom, P., Roberts, J., & Wilson, R. (1982). "Rational Cooperation in the Finitely Repeated Prisoners' Dilemma." *Journal of Economic Theory*, 27(2), 245–252.
- Axelrod, R. (1984). *The Evolution of Cooperation*. Basic Books.
- Green, E. J., & Porter, R. H. (1984). "Noncooperative Collusion under Imperfect Price Information." *Econometrica*, 52(1), 87–100.
- Benoit, J.-P., & Krishna, V. (1985). "Finitely Repeated Games." *Econometrica*, 53(4), 905–922.
- Fudenberg, D., & Maskin, E. (1986). "The Folk Theorem in Repeated Games with Discounting or with Incomplete Information." *Econometrica*, 54(3), 533–554.
- Abreu, D. (1988). "On the Theory of Infinitely Repeated Games with Discounting." *Econometrica*, 56(2), 383–396.
- Farrell, J., & Maskin, E. (1989). "Renegotiation in Repeated Games." *Games and Economic Behavior*, 1(4), 327–360.
- Abreu, D., Pearce, D., & Stacchetti, E. (1990). "Toward a Theory of Discounted Repeated Games with Imperfect Monitoring." *Econometrica*, 58(5), 1041–1063.
- Kandori, M. (1992). "Social Norms and Community Enforcement." *Review of Economic Studies*, 59(1), 63–80.
- Nowak, M., & Sigmund, K. (1993). "A Strategy of Win-Stay, Lose-Shift that Outperforms Tit-for-Tat in the Prisoner's Dilemma Game." *Nature*, 364, 56–58.
- Fudenberg, D., Levine, D. K., & Maskin, E. (1994). "The Folk Theorem with Imperfect Public Information." *Econometrica*, 62(5), 997–1039.
- Fudenberg, D., Levine, D. K., & Pesendorfer, W. (1998). "When Are Nonanonymous Players Negligible?" *Journal of Economic Theory*, 79(1), 46–71.
- Gneezy, U., & Rustichini, A. (2000). "A Fine Is a Price." *Journal of Legal Studies*, 29(1), 1–17.
- Baker, G., Gibbons, R., & Murphy, K. J. (2002). "Relational Contracts and the Theory of the Firm." *Quarterly Journal of Economics*, 117(1), 39–84.
- Ely, J. C., & Välimäki, J. (2002). "A Robust Folk Theorem for the Prisoner's Dilemma." *Journal of Economic Theory*, 102(1), 84–105.
- Cripps, M. W., Mailath, G. J., & Samuelson, L. (2004). "Imperfect Monitoring and Impermanent Reputations." *Econometrica*, 72(2), 407–432.
- Mailath, G. J., & Samuelson, L. (2006). *Repeated Games and Reputations: Long-Run Relationships*. Oxford University Press.
- Hadfield, G. K., & Bozovic, I. (2016). "Scaffolding: Using Formal Contracts to Support Informal Relations in Support of Innovation." *Wisconsin Law Review*, 2016(5), 980–1032.
- Calvano, E., Calzolari, G., Denicolò, V., & Pastorello, S. (2020). "Artificial Intelligence, Algorithmic Pricing, and Collusion." *American Economic Review*, 110(10), 3267–3297.
