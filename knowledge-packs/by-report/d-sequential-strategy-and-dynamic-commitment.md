---
type: Reference
title: "D. Sequential Strategy and Dynamic Commitment — Timing, Credibility, and Subgame Structure"
description: "Introduces time as a strategic resource via backward induction, subgame perfection, credible threats and promises, self-binding, strategic substitutes vs. complements timing, brinkmanship, and dynamic inconsistency."
tags:
  - game-theory
  - strategic-systems
  - sequential-games
  - commitment
  - subgame-perfection
  - credibility
  - d-seq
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
  - id: zenodo-canon
    resource: "https://doi.org/10.5281/zenodo.21039265"
    title: "Stunspot's Guide to Game Theory (Zenodo archive)"
    author: "human:stunspot"
  - id: primary-anchor-bibliography
    resource: "Curated Primary Anchor Bibliography in Report D (15 canonical works)"
    title: "Primary Anchor Bibliography"
x-cd-canon: "Stunspot's Guide to Game Theory"
x-cd-canon-version: "1.2"
x-cd-report-code: "D"
x-cd-artifact-id: "D-SEQ"
x-cd-volume: "Volume 2. D-G — Major Operating Domains"
x-cd-tier: "Tier 2"
---

# D. Sequential Strategy and Dynamic Commitment — Timing, Credibility, and Subgame Structure

## 1. Abstract

Report D opens **Volume II (Major Operating Domains)** by introducing **time** as a load-bearing strategic resource. Once players move sequentially and observe prior actions, strategic power shifts from static payoff alignment to the **topology of the timeline**. Covering backward induction, Reinhard Selten's Subgame Perfect Equilibrium (SPE), Thomas Schelling's paradox of self-binding commitment, threats vs. promises vs. warnings, first- vs. second-mover advantages (Stackelberg, Bertrand, and Gal-Or's theorems), intertemporal dynamic inconsistency (`β–δ` hyperbolic discounting), brinkmanship, institutional commitment (audience costs and contract-enforcement institutions), and bounded sequential cognition (Centipede, Limited Backward Induction, and Level-k depth), Report D equips assistants with the `D-SEQ` Credibility & Commitment Audit.

---

## 2. Inherited Foundations

- **From [Report A](./a-the-geometry-of-strategic-conflict.md) (`A-ONT`):** Players, complete contingent strategies, cardinal utility, best responses, and static Nash equilibrium.
- **From [Report B](./b-equilibrium-and-information.md) (`B-EPI`):** Information sets, incomplete information, Perfect Bayesian Equilibrium (PBE), and Sequential Equilibrium.
- **From [Report C](./c-strategic-representation-and-formalization.md) (`C-REP`):** Extensive-form game trees, perfect recall, and the Second Rendering Rule (why collapsing a tree into a matrix hides credibility).

Report D asks the central dynamic question: *How does moving along a timeline create power, expose bluffs, and allow players to bind future selves and rivals before future subgames arrive?*

---

## 3. Subgame Perfection and Backward Induction

In a sequential game, ordinary Nash equilibrium is too permissive: it admits equilibria sustained by **incredible threats**—contingent pledges a rational player would refuse to execute if the off-path decision node were ever actually reached.

**Reinhard Selten (1965)** eliminated incredible threats with **Subgame Perfect Equilibrium (SPE)**: a strategy profile `σ*` is subgame perfect if it induces a Nash equilibrium in **every proper subgame** of the extensive-form tree (every self-contained subtree rooted at a singleton information set that does not split any information set).

### Backward Induction and Verified Entry Deterrence
In finite games of perfect information, SPE is found by **backward induction**—solving terminal subgames first and rolling their continuation payoffs upward:

```text
a*_i(h) ∈ argmax_{a ∈ A_i(h)} u_i(a, σ*_-i | h)
```

Returning to [Report A](./a-the-geometry-of-strategic-conflict.md)'s Entry Deterrence payoffs (`Stay Out = (0, 5)`, `(Enter, Accommodate) = (2, 2)`, `(Enter, Fight) = (-1, -1)`):
- In the **post-entry subgame**, the Incumbent chooses between `Accommodate (2)` and `Fight (-1)`. Sequential rationality forces `Accommodate`.
- Rolling `Accommodate → (2, 2)` back to the root, the Entrant compares `Enter (2)` vs. `Stay Out (0)` and chooses `Enter`.
- **Unique SPE:** `(Enter, Accommodate)`. The static Nash equilibrium `(Stay Out, Fight)` collapses because `Fight` is non-credible once entry occurs.

| Solution Concept | Requirement | Fate of `(Stay Out, Fight)` |
|---|---|---|
| **Static Nash Equilibrium** | Best response along the equilibrium path | **Survives** (Incumbent never reaches the fight node, so `5 ≥ 5`) |
| **Subgame Perfect Equilibrium (SPE)** | Best response inside *every* proper subgame | **Eliminated** (`Fight` loses `-1 < 2` in the post-entry subgame) |

---

## 4. The Paradox of Commitment and Schelling's Strategic Moves

**Thomas Schelling (1960)** exposed one of the sharpest inversions in all of strategy: **in sequential conflict, having fewer choices can make you stronger**. Flexibility invites pressure; visibly and irreversibly removing your own retreat option forces a rational rival to bear the full burden of avoiding mutual ruin.

### Conditions for Effective Self-Binding
A **commitment device** changes the payoffs or removes branches in a future subgame so that an otherwise non-credible action becomes sequentially rational. To alter rival play, a commitment must be:
1. **Irreversible (or prohibitively costly to undo):** If you can quietly cancel the commitment after the rival calls your bluff, backward induction sees right through it.
2. **Observable prior to the rival's move:** A secret commitment alters your own future hands without altering your rival's incentives (unless later revealed).
3. **Commonly understood:** The rival must recognize that the escape hatch is genuinely welded shut.

In Entry Deterrence, if the Incumbent builds sunk excess capacity or signs a binding Most-Favored-Customer price-matching clause *before* the Entrant moves, fighting post-entry becomes cheaper than accommodating—converting `(Stay Out, Fight)` into the unique SPE.

### Taxonomy of Strategic Moves: Threats, Promises, Warnings, Commitments

| Strategic Move | Canonical Form | When It Costs the Speaker | Primary Objective |
|---|---|---|---|
| **Threat** | *"If you do `X`, I will impose cost `Y`."* | **Costly if it fails** (you must execute a painful punishment) | **Deterrence** (preventing `X`) or **Compellence** (forcing reversal) |
| **Promise** | *"If you do `X`, I will deliver reward `Z`."* | **Costly if it succeeds** (once the other side complies, you have an incentive to renege) | Inducing cooperation where the first mover fears post-performance betrayal |
| **Warning** | *"If you do `X`, Nature or a third party will cause `Y`."* | **Cost-neutral** to speaker (requires no speaker self-binding, only credible information) | Persuading via factual or external-consequence revelation |
| **Commitment** | *"I have structurally removed my ability to avoid `Y`."* | **Upfront / structural** (paid before rival chooses) | Converting an incredible threat or promise into a subgame-perfect best response |

### Brinkmanship: The Threat That Leaves Something to Chance
When executing a deterministic threat is catastrophically suicidal (e.g., all-out nuclear exchange), rational adversaries know you will never deterministically push the button. Schelling showed that players bypass this credibility wall through **brinkmanship**—*the threat that leaves something to chance*. By escalating onto a slippery slope where stochastic escalation risk rises with every step, neither player controls the exact moment of disaster; the contest becomes a war of nerves over whose risk tolerance breaks first.

---

## 5. Timing as a Structural Resource: First-Mover vs. Second-Mover Advantage

Whether moving first or second confers an advantage is not folklore—it depends strictly on **strategic substitutes vs. strategic complements** and **information asymmetry** (**Gal-Or 1985, 1987**).

### Verified Benchmark: Stackelberg Quantity Competition (Strategic Substitutes → First-Mover Advantage)
Two firms face inverse market demand `P(Q) = 12 - (q_1 + q_2)` with zero marginal cost (`c = 0`).
- **Simultaneous Cournot Baseline:** Each firm maximizes `(12 - q_i - q_j) · q_i`, giving downward-sloping best responses `q_i*(q_j) = (12 - q_j) / 2` (**strategic substitutes**: when rival expands output, your best response contracts). Solving simultaneously yields `q_1 = q_2 = 4`, `P = 4`, and profits `(16, 16)`.
- **Sequential Stackelberg (Firm 1 visibly commits `q_1` first):** Firm 2 best-responds `q_2*(q_1) = (12 - q_1) / 2`. Anticipating this, Firm 1 maximizes:
  ```text
  π_1(q_1) = (12 - q_1 - (12 - q_1)/2) · q_1 = (6 - q_1/2) · q_1
  dπ_1/dq_1 = 6 - q_1 = 0  ==>  q_1* = 6,  q_2* = 3,  P = 3
  ```
- **Outcome:** Leader profit rises to `π_1 = 3 × 6 = 18` (`> 16`), while Follower profit falls to `π_2 = 3 × 3 = 9` (`< 16`). Observable irreversible commitment forces the rival to yield capacity.

### Strategic Complements & Informational Uncertainty (Second-Mover Advantage)
- **Differentiated Bertrand Pricing (Strategic Complements):** When reaction curves slope *upward* (your higher price induces a rival to raise price, though slightly below yours), committing to a price first makes you a sitting target. Both firms beat simultaneous Bertrand, and the **second mover earns strictly higher profit** by best-responding to the leader's posted price (**Gal-Or 1985**).
- **Incomplete Information (Bayesian Stackelberg):** When market demand or cost conditions are uncertain and the leader's move leaks private information, waiting lets the second mover observe the signal before committing—creating a **second-mover informational advantage** even under strategic substitutes (**Gal-Or 1987**).

| Competitive Geometry | Reaction Slope | Advantaged Position | Underlying Mechanism |
|---|---|---|---|
| **Stackelberg Quantity (Complete Info)** | Downward (Substitutes) | **First Mover** | Irreversible output commitment forces rival contraction |
| **Sequential Differentiated Pricing** | Upward (Complements) | **Second Mover** | Reactivity lets follower undercut or match profitably |
| **Uncertain Demand / Private Signals** | Either | **Second Mover** (often) | Waiting extracts informational value from leader's move |

---

## 6. Dynamic Inconsistency: The Divided Self as a Sequential Game

Sequential game theory also governs intrapersonal self-control. **Dynamic (time) inconsistency** occurs when a plan that is optimal for an agent at `t = 0` becomes suboptimal when `t = 1` arrives (**Strotz 1956**; **Kydland & Prescott 1977** for macroeconomic policy; **Laibson 1997** for `β–δ` quasi-hyperbolic discounting):

```text
U_t = u_t + β · (δ·u_{t+1} + δ²·u_{t+2} + ...)    with 0 < β < 1 (present bias)
```

Because `β < 1` discounts *all* future periods relative to right now while leaving trade-offs between `t+1` and `t+2` governed purely by `δ`, the agent prefers healthy restraint tomorrow yet indulges today.
- **Naive Agents** ignore future preference reversals, repeatedly forming ambitious plans and revising them on arrival.
- **Sophisticated Agents** model their future selves as separate strategic players and play an **intrapersonal SPE**, adopting commitment devices (illiquid savings, automated deadlines, public pledges, escrow rules).
- **Commitment vs. Flexibility Trade-off (Amador, Werning & Angeletos 2006):** Total rigidity fails when genuine unforeseen shocks arrive (*taste or emergency shocks*). Optimal self-binding typically takes the form of a **minimum-floor / bounded-discretion rule** (e.g., mandatory minimum savings or caps on discretionary spending) that blocks temptation while preserving emergency adaptability.

---

## 7. Institutionalizing Resolve: External Commitment Architectures

Private willpower and cheap promises rarely survive severe temptation. Durable commitments externalize enforcement into institutions or third-party constraints:
- **Domestic Audience Costs (Fearon 1994):** Making a public ultimatum exposes a political leader to electoral or coalition punishment if they back down—raising the cost of retreat and making deterrence more credible than private backchannel warnings (subject to genuine debate over whether domestic audiences punish inconsistency or policy failure; see Section 13).
- **Contract-Enforcement Institutions (CEIs):** Sequential exchange (deliver today, pay tomorrow) is a one-sided trust game where the second mover is tempted to renege. Courts, escrow agents, and collateral rewrite post-delivery payoffs so performance becomes the **unique subgame-perfect equilibrium**—converting a fragile trust dilemma into reliable market exchange (note: this creates a unique-SPE cooperation game, not a multi-equilibrium coordination game).
- **Delegated Technocratic Rules:** Independent central banks, constitutional supermajorities, and automatic fiscal/escrow triggers tie the hands of future policymakers against short-term political time inconsistency (**Kydland & Prescott 1977**).
- **Reputation as Dynamic Commitment:** In finite multi-stage games such as Selten's **Chain Store Paradox**, even a tiny probability `ε` that an incumbent is a committed tough type makes fighting early entrants sequentially rational to build posterior reputation `μ` (**Kreps & Wilson 1982**; **Milgrom & Roberts 1982**—parallel to **Kreps, Milgrom, Roberts & Wilson 1982** on finitely repeated Prisoner's Dilemma, deepened in [Report F](./f-repeated-interaction-reputation-and-the-shadow-of-the-future.md)).

---

## 8. Behavioral & Computational Limits of Sequential Reasoning

Backward induction is a sharp benchmark, not a universal law of human psychology:
- **The Centipede Game & Limited Backward Induction:** Two players alternate choosing *Continue* (growing a pot) or *Take* (claiming the larger share and ending play). Pure backward induction predicts *Take* on move 1; in laboratories, human subjects continue for several rounds (**McKelvey & Palfrey 1992**). Even tiny uncertainty about whether an opponent has altruistic preferences or shallow lookahead makes continuing rational.
- **Level-k and Cognitive Hierarchy Theory (Nagel 1995; Camerer, Ho & Chong 2004):** Real players vary in reasoning depth (`Level-0` instinctive/salient anchor; `Level-1` best-responds to `Level-0`; `Level-2` best-responds to a mixture of `L0` and `L1`). Empirical estimates across beauty-contest and strategic games typically center around mean depth `τ ≈ 1.5–2.5`, far below infinite induction.
- **Computational Complexity Bounds:** Backward induction on an *explicitly enumerated* finite perfect-information tree runs in **linear time** in the size of the tree. Computational intractability arises when trees are **succinctly / implicitly defined** with exponential depth (generalized sequential board games are **PSPACE-hard/complete**) or involve imperfect information and chance, forcing real agents and algorithms to rely on heuristics, pruning, and learning dynamics ([Report H](./h-evolutionary-and-population-game-dynamics.md)).

---

## 9. Failure Modes and Repair Table

| Failure Mode | Mechanism | Analytical Distortion | Canon Repair Move |
|---|---|---|---|
| **Bluff-as-Commitment Confusion** | Treating verbal threats as credible without changing subgame payoffs | Over-predicting deterrence when executing the threat hurts the threatener | Verify sequential rationality at the post-defiance node; require structural self-binding |
| **Blanket First-Mover Myth** | Assuming moving first is always advantageous | Rushing to commit under strategic complements or high demand uncertainty | Check reaction slope (substitutes vs. complements) and informational leakage (Gal-Or) |
| **Over-Binding Rigidity** | Designing irreversible commitments with zero shock valves | System shatters under legitimate emergencies or regime shifts | Calibrate commitment vs. flexibility (bounded rules, escrows, explicit force-majeure triggers) |
| **Infinite-Induction Assumption** | Predicting immediate move-1 unraveling in real human negotiations | Misreading multi-round cooperation in Centipede-like or finite business deals | Bound behavioral depth via Cognitive Hierarchy (`τ ≈ 1.5–2.5`) and tiny-type uncertainty |
| **Secret Commitment Error** | Locking your own hands without making the lock observable | Losing flexibility while gaining zero deterrent leverage | Ensure observability and verification *before* the opponent chooses |
| **Naive Self-Planning** | Assuming future selves share today's long-run discount rate | Chronic missed deadlines, budget overrun, and policy slippage | Model present bias (`β < 1`) and embed external commitment devices |

---

## 10. Operational Doctrine for Strategic Analysis

1. **Solve Backward Before Recommending Forward:** Always inspect the terminal subgames of any sequential proposal before evaluating opening moves.
2. **Audit Every Threat and Promise for Post-Trigger Rationality:** Ask *what the speaker actually wants to do once compliance or defiance has already occurred*. If carrying it out hurts the speaker, it is cheap talk unless structurally bound.
3. **Check Substitutes vs. Complements Before Rushing First:** Move first when irreversible capacity or standard lock-in forces rivals to contract (substitutes); wait when observation lets you undercut or learn hidden demand (complements / incomplete info).
4. **Separate Warning from Threat:** Do not spend commitment capital making a threat when a credible factual warning about external consequences already shifts the rival's best response.
5. **Design for Sophisticated Present-Biased Actors:** Whenever compliance requires painful future execution (savings, audits, security freezes, SLA penalties), replace willpower pledges with automated, observable commitment rules that include bounded escape valves for verified emergencies.

---

## 11. Assistant Imitation Patterns

### Pattern 1: Testing Threat Credibility via Subgame Perfection
- **Naive:** *"If we publicly threaten to terminate our enterprise contract whenever a vendor misses a minor milestone, the vendor will always deliver on time."*
- **Canon-Disciplined:** *"Run backward induction on the post-miss subgame: migrating off that core vendor takes 9 months and costs far more than tolerating a minor delay. Because the vendor knows executing termination hurts you more than accommodating, the blanket threat is **not subgame perfect**—it is an incredible bluff. Replace it with a smaller, genuinely sequentially rational mechanism: automated invoice fee-credits or pre-qualified dual-sourcing that makes shifting marginal volume profitable immediately."*

### Pattern 2: Choosing Timing via Strategic Substitutes vs. Complements
- **Naive:** *"We should always be first to announce our next-generation pricing so we capture first-mover advantage."*
- **Canon-Disciplined:** *"Pricing in differentiated markets is typically a **strategic complement** (upward-sloping reaction functions), where Gal-Or's result predicts a **second-mover advantage**: announcing first lets your rival observe your price and undercut selectively. Reserve first-mover commitment for **strategic substitutes** (irreversible distribution capacity, exclusive supplier lock-in, or platform ecosystem capacity) where moving first forces rivals to scale back."*

---

## 12. RAG-Ready Artifacts

### Sequential Credibility & Commitment Audit (`D-SEQ`)

| Field | Allowed Values / Format | Operational Purpose |
|---|---|---|
| `move_order_structure` | `substitutes_1st_mover` \| `complements_2nd_mover` \| `info_leakage_2nd_mover` | Prevents generic "first-mover" dogma |
| `subgame_credibility` | `SPE_verified` \| `incredible_threat` \| `renegeable_promise` | Flags bluffs and unenforceable pledges immediately |
| `strategic_move_class` | `threat` \| `promise` \| `warning` \| `structural_commitment` \| `brinkmanship` | Matches cost structure to strategic goal |
| `commitment_mechanism` | `irreversible_sunk_capex` \| `escrow_CEI` \| `audience_cost` \| `reputation_loop` \| `none` | Verifies whether hands are actually tied and observable |
| `flexibility_valve` | Explicit shock condition / bounded-discretion rule | Guards against brittle over-binding |
| `cognitive_depth_assumption` | `SPE_full_induction` \| `Level_k_bounded` \| `present_biased_beta_delta` | Prevents behavioral miscalibration |

### Sequential Credibility Checklist
1. If the threatened or promised contingency actually occurs, does executing it remain a **best response**?
2. Is the commitment **observable** and **irreversible** *before* the adversary commits?
3. Are actions **strategic substitutes** (favoring first-mover commitment) or **strategic complements** (favoring second-mover reactivity)?
4. Does the design balance self-binding against legitimate unforeseen shocks without collapsing into brittle rigidity?
5. Are the real participants capable of full backward induction, or will `Level-1`/`Level-2` foresight or present bias govern play?

---

## 13. Boundary Discipline & Canon Continuity

| Concept | Report D Treatment | Deepened In |
|---|---|---|
| Alternating-Offer Bargaining, Patience & Outside Options | Sequential timing foundation | **[Report E](./e-bargaining-coalition-pressure-and-surplus-division.md)** (Bargaining, Coalition Pressure, and Surplus Division) |
| Indefinitely Repeated Games, Reputation Renewal & Penal Codes | Chain-store preview | **[Report F](./f-repeated-interaction-reputation-and-the-shadow-of-the-future.md)** (Repeated Interaction, Reputation, and the Shadow of the Future) |
| Designing Contractual Rules, Escrows & Screening Menus | CEI commitment foundation | **[Report G](./g-mechanism-design-and-institutional-engineering.md)** (Mechanism Design and Institutional Engineering) |
| Evolutionary Sunk-Cost Persistence & Heuristic Learning | Behavioral boundary | **[Report H](./h-evolutionary-and-population-game-dynamics.md)** (Evolutionary and Population Game Dynamics) |
| Diagnosing Commitment Traps & Endgame Collapse | Credibility diagnostics | **[Report J](./j-strategic-failure-and-diagnostic-analysis.md)** (Strategic Failure and Diagnostic Analysis) |

---

## 14. Source Conflict Map

- **Audience Costs as Credible Commitment vs. Empirical Skepticism:** Fearon (1994) showed how public threats raise domestic retreat costs and enhance crisis deterrence; empirical political scientists (Snyder & Borghard 2011; Trachtenberg 2012) argue leaders rarely make crisp public red lines precisely to preserve flexibility, and voters often punish *bad outcomes* rather than *inconsistency*. **Canon Integration:** Treat audience costs as one conditional commitment channel whose strength depends on institutional accountability and public observability—never assume every public speech automatically ties a leader's hands.
- **Full Backward Induction vs. Cognitive Hierarchy (`Level-k`):** Classical SPE assumes common knowledge of unlimited lookahead; experimental economics (McKelvey & Palfrey 1992; Camerer, Ho & Chong 2004) shows human lookahead averages `1.5–2.5` steps. **Canon Integration:** Use SPE to expose hidden credibility flaws in *advisory/design* work, and combine SPE with Level-k depth bounds when *predicting* live human responses.

---

## 15. Doctrine Capsule

1. Time transforms payoffs: a threat is credible only if executing it remains optimal inside the subgame where defiance occurs (Selten's SPE).
2. Power in sequential conflict often comes from **visible, irreversible self-binding**, not maximal flexibility (Schelling).
3. Threats are costly when they **fail**; promises are costly when they **succeed**; warnings reveal external consequences.
4. Move first under **strategic substitutes** (Stackelberg capacity); wait under **strategic complements** or demand uncertainty (Gal-Or).
5. Dynamic inconsistency (`β < 1`) turns the individual into a sequential game between present and future selves—solve with bounded commitment devices, not willpower.
6. When deterministic threats are suicidal, **brinkmanship** bargains by escalating shared stochastic risk.
7. Contract-enforcement institutions convert fragile sequential trust games into unique-SPE cooperation regimes.
8. Explicit finite perfect-information trees solve in linear time, but real human foresight averages `Level 1.5–2.5`—never assume infinite backward induction in behavioral forecasts.

---

## 16. What Report D Gives the Canon

Report D gives the canon **temporal sharpness**: the discipline to distinguish bluffs from commitments, first-mover leverage from second-mover reactivity, and willpower from externalized rules. [Report E](./e-bargaining-coalition-pressure-and-surplus-division.md) now applies this sequential machinery directly to **bargaining, coalitions, and surplus division**.

---

## Primary Anchor Bibliography

- Strotz, R. H. (1956). "Myopia and Inconsistency in Dynamic Utility Maximization." *Review of Economic Studies*, 23(3), 165–180.
- Schelling, T. C. (1960). *The Strategy of Conflict*. Harvard University Press.
- Selten, R. (1965). "Spieltheoretische Behandlung eines Oligopolmodells mit Nachfrageträgheit." *Zeitschrift für die gesamte Staatswissenschaft*, 121, 301–324; and (1975). "Reexamination of the Perfectness Concept for Equilibrium Points in Extensive Games." *International Journal of Game Theory*, 4(1), 25–55.
- Kydland, F. E., & Prescott, E. C. (1977). "Rules Rather Than Discretion: The Inconsistency of Optimal Plans." *Journal of Political Economy*, 85(3), 473–491.
- Kreps, D. M., Milgrom, P., Roberts, J., & Wilson, R. (1982). "Rational Cooperation in the Finitely Repeated Prisoners' Dilemma." *Journal of Economic Theory*, 27(2), 245–252.
- Kreps, D. M., & Wilson, R. (1982). "Reputation and Imperfect Information." *Journal of Economic Theory*, 27(2), 253–279.
- Milgrom, P., & Roberts, J. (1982). "Predation, Reputation, and Entry Deterrence." *Journal of Economic Theory*, 27(2), 280–312.
- Gal-Or, E. (1985). "First Mover and Second Mover Advantages." *International Economic Review*, 26(3), 649–653; and (1987). "First Mover Disadvantages with Private Information." *Review of Economic Studies*, 54(2), 279–292.
- McKelvey, R. D., & Palfrey, T. R. (1992). "An Experimental Study of the Centipede Game." *Econometrica*, 60(4), 803–836.
- Fearon, J. D. (1994). "Domestic Political Audiences and the Escalation of International Disputes." *American Political Science Review*, 88(3), 577–592.
- Nagel, R. (1995). "Unraveling in Guessing Games: An Experimental Study." *American Economic Review*, 85(5), 1313–1326.
- Laibson, D. (1997). "Golden Eggs and Hyperbolic Discounting." *Quarterly Journal of Economics*, 112(2), 443–477.
- Camerer, C. F., Ho, T.-H., & Chong, J.-K. (2004). "A Cognitive Hierarchy Model of Games." *Quarterly Journal of Economics*, 119(3), 861–898.
- Amador, M., Werning, I., & Angeletos, G.-M. (2006). "Commitment vs. Flexibility." *Econometrica*, 74(2), 365–396.
- Snyder, J., & Borghard, E. D. (2011). "The Cost of Empty Threats: A Penny, Not a Pound." *American Political Science Review*, 105(3), 437–456.
