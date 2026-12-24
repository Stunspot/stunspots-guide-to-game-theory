---
type: Reference
title: "E. Bargaining, Coalition Pressure, and Surplus Division — Strategic Settlement Under Conflict and Mutual Dependence"
description: "Bridges axiomatic benchmarks (Nash Bargaining, Core, Shapley Value) and strategic bargaining (asymmetric Rubinstein offers, Outside Option Principle, Two-Level win-sets, holdout, and hold-up) for surplus division."
tags:
  - game-theory
  - strategic-systems
  - bargaining
  - coalitions
  - rubinstein
  - outside-options
  - e-brg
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
  - id: zenodo-canon
    resource: "https://doi.org/10.5281/zenodo.21039265"
    title: "Stunspot's Guide to Game Theory (Zenodo archive)"
    author: "human:stunspot"
  - id: primary-anchor-bibliography
    resource: "Curated Primary Anchor Bibliography in Report E (15 canonical works)"
    title: "Primary Anchor Bibliography"
x-cd-canon: "Stunspot's Guide to Game Theory"
x-cd-canon-version: "1.2"
x-cd-report-code: "E"
x-cd-artifact-id: "E-BRG"
x-cd-volume: "Volume 2. D-G — Major Operating Domains"
x-cd-tier: "Tier 2"
---

# E. Bargaining, Coalition Pressure, and Surplus Division — Strategic Settlement Under Conflict and Mutual Dependence

## 1. Abstract

Bargaining occupies the exact intersection of cooperation and conflict: parties depend on one another to create a joint surplus, yet collide over how to divide it. Report E bridges axiomatic benchmarks (**Nash Bargaining Solution**, **Core**, **Shapley Value**) with non-cooperative sequential protocols (**Rubinstein Alternating Offers**, **Outside Option Principle**), **Putnam's Two-Level Games**, multidimensional **issue linkage vs. ringfencing**, and structural bargaining failures (**asymmetric information, shifting-power commitment problems, holdout, and hold-up**). Equipped with verified equilibrium algebra and the `E-BRG` Bargaining Surplus & Leverage Profile, models can diagnose why settlements converge, skew, stall, or collapse.

---

## 2. Inherited Foundations

- **From [Report A](./a-the-geometry-of-strategic-conflict.md) (`A-ONT`):** Cardinal vNM utility (positive affine invariance), Pareto frontier vs. Nash equilibrium, and strategic interdependence.
- **From [Report B](./b-equilibrium-and-information.md) (`B-EPI`):** Incomplete information about reservation values, signaling, and screening under asymmetric types.
- **From [Report C](./c-strategic-representation-and-formalization.md) (`C-REP`):** Fractured coalitions vs. unitary actors and representation of institutional ratification rules.
- **From [Report D](./d-sequential-strategy-and-dynamic-commitment.md) (`D-SEQ`):** Subgame Perfect Equilibrium (SPE), backward induction, first-mover commitment, and credible vs. non-credible threats.

Report E governs how **the cost of no deal**, **relative patience**, **exit credibility**, and **coalition veto structure** jointly dictate the division of cooperative surplus.

---

## 3. Primitives of the Bargaining Field

A bargaining situation exists whenever three conditions hold simultaneously:
1. **Mutual Benefit (Non-Empty ZOPA):** Feasible agreements exist that strictly improve every party's payoff over the disagreement status quo (`U` contains points strictly dominating `d`).
2. **Conflict of Interest:** No single agreement maximizes every party's payoff simultaneously; along the Pareto frontier, one party's gain is another's concession.
3. **Mutual Veto Power:** No agreement can be imposed unilaterally; any essential participant can block settlement and force disagreement or delay.

---

## 4. The Axiomatic Benchmark: Nash Bargaining Solution

**John Nash (1950)** abstracted away from offers and counter-offers to ask what unique settlement `(u*_1, u*_2)` satisfies four axioms over a convex, compact feasible utility set `U` and disagreement point `d = (d_1, d_2)`:
1. **Pareto Efficiency:** No feasible agreement makes both parties strictly better off (settlement lies on the frontier).
2. **Symmetry:** If `U` and `d` are symmetric between players, both receive equal utility.
3. **Invariance to Positive Affine Utility Transformations:** Rescaling `u_i → a_i u_i + b_i` (`a_i > 0`) leaves the predicted physical agreement unchanged. *(Note: strictly ordinal nonlinear rescaling DOES change the solution—cardinal vNM utility is essential.)*
4. **Independence of Irrelevant Alternatives (IIA):** Removing unchosen feasible options from `U` does not alter which outcome is selected.

**Result:** The unique solution maximizes the **Nash Product** over `u ∈ U, u ≥ d`:

```text
Symmetric NBS:   max (u_1 - d_1) · (u_2 - d_2)
Asymmetric NBS:  max (u_1 - d_1)^α · (u_2 - d_2)^(1 - α)    (0 < α < 1)
```

For dividing a linear pie of size `1` with disagreement payoffs `d_1, d_2` (`d_1 + d_2 < 1`), symmetric Nash Bargaining yields **split-the-difference**: `u*_i = d_i + (1 - d_1 - d_2) / 2`.

---

## 5. Strategic Bargaining: Time, Patience, and the Rubinstein Model

Because the simultaneous Nash Demand Game produces a continuum of equilibria (any split `x_1 + x_2 = 1`), **Ariel Rubinstein (1982)** bridged the **Nash Program** by modeling infinite-horizon **alternating offers** with costly delay.

### Exact General Equilibrium and Verification
Two players divide a pie of size `1`. Player 1 proposes `(x_1, 1 - x_1)` at `t = 0`; if Player 2 rejects, the pie shrinks according to discount factors `δ_1, δ_2 ∈ (0, 1)` and Player 2 proposes at `t = 1`, alternating indefinitely.

In the **unique Subgame Perfect Equilibrium (SPE)**, agreement occurs **immediately at `t = 0`** with shares:

```text
x*_1 = (1 - δ_2) / (1 - δ_1 · δ_2)
x*_2 = δ_2 · (1 - δ_1) / (1 - δ_1 · δ_2)
```

- **Verification:** Player 2 accepts any `x_2 ≥ δ_2 · y*_2`, where `y*_2 = 1 - δ_1 · x*_1` is what Player 2 demands when proposing at `t = 1`. Substituting gives `x*_1 = 1 - δ_2(1 - δ_1 x*_1) ⇒ x*_1(1 - δ_1 δ_2) = 1 - δ_2`. Notice `x*_1 + x*_2 = (1 - δ_2 + δ_2 - δ_1 δ_2) / (1 - δ_1 δ_2) = 1`.
- **Worked Numerical Check:** If `δ_1 = 0.9` (more patient) and `δ_2 = 0.8` (less patient), then `x*_1 = 0.2 / (1 - 0.72) = 5/7 ≈ 71.4%` and `x*_2 = 0.08 / 0.28 = 2/7 ≈ 28.6%`. Patience translates directly into surplus share.
- **Symmetric Case (`δ_1 = δ_2 = δ`):** `x*_1 = 1 / (1 + δ)` and `x*_2 = δ / (1 + δ)`.
- **Convergence to Nash Bargaining (Binmore, Rubinstein & Wolinsky 1986):** Writing `δ_i = exp(-r_i Δ)` where `r_i` is player `i`'s discount rate and `Δ` is the time between offers, as `Δ → 0` the first-mover advantage vanishes and `x*_1 → r_2 / (r_1 + r_2)`—recovering the **Asymmetric Nash Bargaining Solution** with bargaining weight `α = r_2 / (r_1 + r_2)` (and `1/2` when `r_1 = r_2`).

---

## 6. Fallback Leverage: Inside Options vs. The Outside Option Principle

One of the most frequent errors in negotiation and law-and-economics analysis is conflating **inside options** with **outside options** (**Binmore, Shaked & Sutton 1989**).

| Fallback Type | Strategic Mechanics | Effect on Equilibrium Split (Symmetric Limit `δ → 1`) |
|---|---|---|
| **Inside Option (Disagreement Flow `d_i`)** | Payoff received *while talks remain stalled* (strike pay, interim operations); reversible | **Split-the-Difference:** Every dollar added to `d_i` raises `u*_i` by `0.50` (`d_i + (1 - d_1 - d_2)/2`) |
| **Outside Option (Permanent Exit `w_i`)** | Alternative available *only by permanently terminating* negotiation (backup buyer); irreversible | **Outside Option Principle (OOP):** Non-binding if `w_i ≤ 1/2` (zero effect!); binding floor if `w_i > 1/2` (`u*_i = w_i`, rival takes `1 - w_i`) |

**Why the Outside Option Principle Kills Amateur Leverage Bluffs:** Suppose two symmetric parties negotiate over `100` (`50/50` Rubinstein limit) and Seller has a backup buyer offering `w_S = 40`. Threatening to walk away is **non-credible** (`40 < 50`), so the `40` backup offer yields **zero extra leverage**. Now suppose Seller's backup buyer offers `w_S = 70` (with Buyer's `w_B = 0`, so `70 + 0 < 100` preserves positive surplus). Buyer matches Seller's credible floor at `70` and captures the remaining `30`—**not** split-the-difference `(85, 15)`!

---

## 7. Coalition Pressure: The Core, Shapley Value, and Two-Level Games

Real negotiations rarely involve two isolated individuals. Coalition pressure operates through two distinct mechanisms: **coalitional blocking (horizontal)** and **domestic ratification (vertical)**.

### Horizontal Coalitions: The Core and Shapley Value
In an `n`-player cooperative game with characteristic function `v(S)` (the total surplus coalition `S ⊆ N` can guarantee on its own):
- **The Core (Gillies 1959):** The set of efficient payoff vectors `x` (`Σ_{i ∈ N} x_i = v(N)`) such that **no sub-coalition `S` can block it** by walking away to secure strictly more (`Σ_{i ∈ S} x_i ≥ v(S)` for all `S ⊆ N`).
- **Empty-Core Instability (Verified Example):** Three legislators divide `1` dollar by simple majority rule: `v(S) = 1` if `|S| ≥ 2`, else `0`. For *any* allocation `(x_1, x_2, x_3)` summing to `1`, the two smallest shares sum to at most `2/3 < 1`—so those two players can always form a blocking coalition to take the whole dollar! The Core is **empty**, explaining chronic coalition cycling unless institutional agenda rules or veto players stabilize it.
- **The Shapley Value (Shapley 1953):** Assigns each player their expected **marginal contribution** `v(S ∪ {i}) - v(S)` averaged uniformly over all `n!` coalition-formation orderings—providing a unique, symmetric, efficient benchmark for surplus contribution even when the Core is empty or wide.

### Vertical Coalitions: Putnam's Two-Level Games and the Paradox of Weakness
In **Robert Putnam (1988)**, a chief negotiator sits simultaneously at **Level I** (external negotiation) and **Level II** (domestic stakeholders, board, union membership, or legislature who must ratify the deal).
- **Win-Set (`W_i`):** The set of Level-I deals ratifiable at Level II. Agreement requires **non-empty win-set overlap (`W_1 ∩ W_2 ≠ ∅`)**.
- **The Schelling Conjecture (Paradox of Weakness):** A negotiator with a **narrower** domestic win-set can credibly refuse concessions (*"my board / Senate will kill that deal"*), pulling the settlement toward their preferred edge—at the heightened risk of **involuntary defection** (ratification collapse) if the win-sets cease to overlap.

---

## 8. Multidimensional Bargaining: Agenda Control, Linkage, and Ringfencing

When parties negotiate across multiple issues with asymmetric priorities, **log-rolling** expands the Pareto frontier by trading low-priority concessions for high-priority gains.
- **Issue Linkage:** Bundling multiple domains into one comprehensive settlement borrows enforcement power from high-value domains (e.g., trade access) to stabilize low-compliance domains (e.g., environmental or compliance standards) and acts as mutual insurance when **shocks are uncorrelated or negatively correlated** across domains.
- **Ringfencing:** Keeping agreements modular and separate dominates when parties face **correlated common shocks**—preventing failure in one distressed domain from triggering contagion that destroys the entire relationship.
- **Agenda Sequencing (Fershtman 1990):** Negotiating issues sequentially alters patience and threat points along the path; negotiators frequently prefer placing lower-priority or mutually easy items early to build surplus cushions or anchor leverage before tackling core distributive conflicts.

---

## 9. Structural Pathologies of Bargaining Failure

Why do rational actors endure costly strikes, lawsuits, deadlocks, or wars when mutually superior settlements lie on the frontier? **Fearon (1995)** and non-cooperative bargaining theory identify four structural causes:

| Pathology | Structural Mechanism | Classic Manifestation | Structural Remedy |
|---|---|---|---|
| **Asymmetric Information & Strategic Delay** | Private reservation values create incentives to misrepresent toughness; waiting functions as a costly screening signal (**Admati & Perry 1987**) | Prolonged strikes, slow counter-offers, collapsed M&A talks | Independent verification, credible audits, mediated disclosure, screening deadlines |
| **Shifting-Power Commitment Problem** | Rapid future power shifts stop a rising actor from credibly promising not to renegotiate later (**Powell 2006**) | Preventive war, preemptive litigation, refusal to disarm | Third-party guarantees, escrow/collateral, institutionalized power-sharing |
| **Holdout Problem** | Multiple complementary asset owners each hold a veto over an indivisible assembly project | Stalled urban/infrastructure assembly, distressed sovereign debt holdouts | Collective-action clauses (CACs), contingent all-or-nothing tenders, statutory buyout rules |
| **Hold-Up Problem** | Ex-ante relationship-specific sunk investment creates quasi-rents vulnerable to ex-post renegotiation (**Williamson 1985; Grossman & Hart 1986**) | Chronic under-investment by specialized suppliers | Long-term fixed contracts, vertical integration, joint ownership, escrow |

*Note on Indivisibility:* Seemingly indivisible assets (sovereignty, IP ownership, unique land) are frequently resolvable via side payments, joint-governance shares, lotteries, or linked concessions—genuine indivisibility is rare once issue linkage is explored.

---

## 10. Failure Modes and Repair Table

| Failure Mode | Mechanism | Analytical Distortion | Canon Repair Move |
|---|---|---|---|
| **Inside/Outside Option Conflation** | Applying split-the-difference to an irreversible backup offer | Overestimating leverage from weak backup offers (`w_i <` Rubinstein share) | Test whether `w_i` actually exceeds the no-exit equilibrium share (OOP) |
| **Unitary Negotiator Blindness** | Ignoring Level-II ratification principals | Misdiagnosing a ratification trap as personal stubbornness | Map Level-II win-sets explicitly; test whether `W_1 ∩ W_2` is empty |
| **Ordinal Utility in Nash Bargaining** | Plugging arbitrary preference ranks into `(u_1 - d_1)(u_2 - d_2)` | Producing mathematically meaningless settlement splits | Require cardinal vNM utilities (or explicit risk attitudes/patience rates) |
| **Empty-Core Neglect** | Assuming a stable multi-party split exists under majority voting | Failing to predict endless coalition defection and renegotiation | Check Core non-emptiness; introduce agenda/veto rules or Shapley benchmarks |
| **Holdout/Hold-Up Swap** | Conflating multi-owner assembly veto with post-investment exploitation | Prescribing vertical integration for a multi-party veto problem (or vice versa) | Diagnose complementary-veto holdout vs. sunk-investment hold-up separately |
| **Ignoring Fairness Focal Points** | Predicting razor-thin `99/1` Ultimatum splits in human deals | Getting rejected by real counterparts who punish perceived exploitation | Account for evolutionary/normative focal points (e.g., `50/50` equity norms; Binmore) |

---

## 11. Operational Doctrine for Strategic Analysis

1. **Map ZOPA, Inside Options, and Outside Options Separately:** Never lump ongoing delay costs (`d_i`) and permanent walk-away alternatives (`w_i`) into one generic "BATNA" number—they obey different equilibrium laws.
2. **Compute Relative Patience Before Making First Offers:** Estimate `δ_1, δ_2` (cash burn, deadline urgency, political clock); the more patient party captures a disproportionate share even without moving first.
3. **Check Win-Set Overlap Before Pushing Harder:** Pushing a counterparty past their Level-II ratification boundary does not extract more surplus—it triggers involuntary defection and kills the deal.
4. **Match Linkage vs. Ringfencing to Shock Correlation:** Bundle issues to borrow enforcement or trade across asymmetric priorities; ringfence when common shocks risk cross-domain contagion.
5. **Diagnose Deadlock by Mechanism:** Determine whether delay is driven by private information (use verification/screening), shifting power (build commitment), holdout (remove individual vetoes), or hold-up (protect sunk investments before commitment).

---

## 12. Assistant Imitation Patterns

### Pattern 1: Applying the Outside Option Principle Correctly
- **Naive:** *"Our competitor offered the vendor USD 400k, and our joint deal generates USD 1M in surplus—so by Nash bargaining we have to give the vendor USD 400k plus half the remaining USD 600k (USD 700k total)."*
- **Canon-Disciplined:** *"That confuses an **inside option** with an **outside option**. Because taking the competitor's USD 400k offer requires permanently terminating talks with you, the **Outside Option Principle** applies: USD 400k is strictly below the vendor's symmetric Rubinstein share of USD 500k, so it is **non-binding** and adds zero credible leverage beyond the USD 500k split. An outside option shifts your price only if it exceeds USD 500k—and even then, it sets a floor (`w_i`), not a split-the-difference base."*

### Pattern 2: Diagnosing a Two-Level Ratification Trap
- **Naive:** *"The union negotiators are acting irrationally by rejecting a package that clearly beats a strike."*
- **Canon-Disciplined:** *"Apply Putnam's Two-Level Game: the bargaining committee (Level I) may see that the package beats a strike, yet a vocal skilled-trades faction holding ratification veto power (Level II) loses under the proposed pension tier—leaving the Level-II win-set empty (`W_1 ∩ W_2 = ∅`). Restructuring the package via **issue linkage** (preserving the pension tier while trading work-rule flexibility that management values highly) expands the win-set into overlap."*

---

## 13. RAG-Ready Artifacts

### Bargaining Surplus & Leverage Profile (`E-BRG`)

| Field | Allowed Values / Format | Operational Purpose |
|---|---|---|
| `zopa_and_disagreement` | Estimated surplus + reversible inside options `(d_1, d_2)` | Anchors feasible frontier and split-the-difference baseline |
| `patience_profile` | Relative `δ_1, δ_2` (urgency, burn rate, deadlines) | Computes Rubinstein share `(1 - δ_2)/(1 - δ_1 δ_2)` |
| `outside_option_status` | `non_binding` \| `binding_floor (w_i)` | Applies OOP rigorously instead of naive BATNA math |
| `coalition_structure` | `bilateral` \| `two_level_winset` \| `multilateral_core_check` | Exposes ratification vetoes and empty-core cycling risks |
| `issue_architecture` | `single_issue` \| `linked_bundle` \| `ringfenced_modular` | Aligns bundling with asymmetric priorities and shock correlation |
| `failure_diagnosis` | `asymmetric_info` \| `commitment_shift` \| `holdout` \| `hold_up` \| `none` | Routes directly to the matching structural remedy |

### Bargaining Analysis Checklist
1. Is the fallback position an **inside option** (active during deadlock) or an **outside option** (permanent exit, subject to OOP)?
2. Who holds greater **patience** (`δ_i`), and does an explicit deadline shift power to the final proposer?
3. Are there **Level-II ratification principals** or **blocking sub-coalitions** that could sink a Level-I agreement?
4. Would **issue linkage** expand the ZOPA—or expose healthy domains to correlated-shock contagion?
5. If settlement is stalled, is the obstacle **private information**, a **shifting-power commitment gap**, **multi-party holdout**, or **sunk-investment hold-up**?

---

## 14. Boundary Discipline & Canon Continuity

| Concept | Report E Treatment | Deepened In |
|---|---|---|
| Indefinite Relational Contracts & Reputational Enforcement | Bargaining agreement stability preview | **[Report F](./f-repeated-interaction-reputation-and-the-shadow-of-the-future.md)** (Repeated Interaction, Reputation, and the Shadow of the Future) |
| Bilateral Trade Impossibility (Myerson–Satterthwaite) & Auctions | Incomplete-info bargaining boundary | **[Report G](./g-mechanism-design-and-institutional-engineering.md)** (Mechanism Design and Institutional Engineering) |
| Evolutionary Emergence of `50/50` Fairness Focal Points | Behavioral bargaining note | **[Report H](./h-evolutionary-and-population-game-dynamics.md)** (Evolutionary and Population Game Dynamics) |
| Diagnosing Hidden Veto Players & Ratification Traps | Two-Level Game foundation | **[Report J](./j-strategic-failure-and-diagnostic-analysis.md)** (Strategic Failure and Diagnostic Analysis) |

---

## 15. Source Conflict Map

- **Axiomatic Cooperative Benchmarks vs. Non-Cooperative Protocols:** Axiomatic solutions (Nash, Kalai–Smorodinsky, Shapley) yield clean fairness/contribution rules without institutional detail; non-cooperative models (Rubinstein, Binmore) show that subtle protocol changes (who moves first, exit timing, inside vs. outside options) drastically alter shares. **Canon Integration:** Use axiomatic tools (NBS, Core, Shapley) to benchmark structural contribution and blocking stability, and non-cooperative protocols to predict exact splits under live timing and exit rules.
- **Pure Strategic Equilibrium vs. Behavioral Fairness Norms:** In Ultimatum and asymmetric outside-option experiments, human players often reject unequal offers or split `50/50` even when SPE predicts steep skews. **Canon Integration:** Treat Rubinstein/OOP as the strategic power baseline and test whether social equity norms create an informal Level-II rejection threshold (Binmore 2005; Camerer 2003).

---

## 16. Doctrine Capsule

1. Bargaining requires three ingredients simultaneously: **mutual gain, distributive conflict, and mutual veto**.
2. In Rubinstein alternating offers, patience is power: `x*_1 = (1 - δ_2) / (1 - δ_1 δ_2)`, converging to Nash Bargaining as delay friction vanishes.
3. **Inside options** shift splits via split-the-difference; **outside options** obey the Outside Option Principle—invisible below equilibrium share, acting purely as a floor above it.
4. Always check **the Core** in multilateral bargaining: an empty core predicts chronic coalition cycling unless agenda rules or veto rights intervene.
5. In **Two-Level Games**, domestic weakness (a tight win-set) can win external concessions—right up to the cliff of ratification collapse.
6. Link issues to borrow enforcement or trade across priorities; ringfence when correlated shocks threaten contagion.
7. Rational bargaining fails for four structural reasons: **private information**, **shifting-power commitment gaps**, **complementary holdout**, and **sunk-investment hold-up**.

---

## 17. What Report E Gives the Canon

Report E provides the **Architecture of Settlement**: exact formulas for patience and fallback leverage, coalitional blocking discipline (Core, Shapley, Two-Level win-sets), and a diagnostic taxonomy of bargaining failure. [Report F](./f-repeated-interaction-reputation-and-the-shadow-of-the-future.md) now extends interaction across **indefinitely repeated play, monitoring regimes, reputation, and relational contracts**.

---

## Primary Anchor Bibliography

- Nash, J. F. (1950). "The Bargaining Problem." *Econometrica*, 18(2), 155–162.
- Shapley, L. S. (1953). "A Value for *n*-Person Games." In H. W. Kuhn & A. W. Tucker (Eds.), *Contributions to the Theory of Games, Vol. II* (pp. 307–317). Princeton University Press.
- Gillies, D. B. (1959). "Solutions to General Non-Zero-Sum Games." In A. W. Tucker & R. D. Luce (Eds.), *Contributions to the Theory of Games, Vol. IV* (pp. 47–85). Princeton University Press.
- Rubinstein, A. (1982). "Perfect Equilibrium in a Bargaining Model." *Econometrica*, 50(1), 97–109.
- Williamson, O. E. (1985). *The Economic Institutions of Capitalism*. Free Press.
- Binmore, K., Rubinstein, A., & Wolinsky, A. (1986). "The Nash Bargaining Solution in Economic Modelling." *RAND Journal of Economics*, 17(2), 176–188.
- Grossman, S. J., & Hart, O. D. (1986). "The Costs and Benefits of Ownership: A Theory of Vertical and Lateral Integration." *Journal of Political Economy*, 94(4), 691–719.
- Admati, A. R., & Perry, M. (1987). "Strategic Delay in Bargaining." *Review of Economic Studies*, 54(3), 345–364.
- Putnam, R. D. (1988). "Diplomacy and Domestic Politics: The Logic of Two-Level Games." *International Organization*, 42(3), 427–460.
- Binmore, K., Shaked, A., & Sutton, J. (1989). "An Outside Option Experiment." *Quarterly Journal of Economics*, 104(4), 753–770.
- Fershtman, C. (1990). "The Importance of the Agenda in Bargaining." *Games and Economic Behavior*, 2(3), 224–238.
- Fearon, J. D. (1995). "Rationalist Explanations for War." *International Organization*, 49(3), 379–414.
- Camerer, C. F. (2003). *Behavioral Game Theory: Experiments in Strategic Interaction*. Princeton University Press.
- Binmore, K. (2005). *Natural Justice*. Oxford University Press.
- Powell, R. (2006). "War as a Commitment Problem." *International Organization*, 60(1), 169–203.
