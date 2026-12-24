# Volume 2. D-G — Major Operating Domains

- [D. Sequential Strategy and Dynamic Commitment — Timing, Credibility, and Subgame Structure](#d-sequential-strategy-and-dynamic-commitment--timing-credibility-and-subgame-structure)
- [E. Bargaining, Coalition Pressure, and Surplus Division — Strategic Settlement Under Conflict and Mutual Dependence](#e-bargaining-coalition-pressure-and-surplus-division--strategic-settlement-under-conflict-and-mutual-dependence)
- [F. Repeated Interaction, Reputation, and the Shadow of the Future — Cooperation, Punishment, and Relational Stability](#f-repeated-interaction-reputation-and-the-shadow-of-the-future--cooperation-punishment-and-relational-stability)
- [G. Mechanism Design and Institutional Engineering — Designing Rules So Incentives Produce Desired Outcomes](#g-mechanism-design-and-institutional-engineering--designing-rules-so-incentives-produce-desired-outcomes)

---

# D. Sequential Strategy and Dynamic Commitment — Timing, Credibility, and Subgame Structure

## 1. Abstract

Report D opens **Volume II (Major Operating Domains)** by introducing **time** as a load-bearing strategic resource. Once players move sequentially and observe prior actions, strategic power shifts from static payoff alignment to the **topology of the timeline**. Covering backward induction, Reinhard Selten's Subgame Perfect Equilibrium (SPE), Thomas Schelling's paradox of self-binding commitment, threats vs. promises vs. warnings, first- vs. second-mover advantages (Stackelberg, Bertrand, and Gal-Or's theorems), intertemporal dynamic inconsistency (`β–δ` hyperbolic discounting), brinkmanship, institutional commitment (audience costs and contract-enforcement institutions), and bounded sequential cognition (Centipede, Limited Backward Induction, and Level-k depth), Report D equips assistants with the `D-SEQ` Credibility & Commitment Audit.

---

## 2. Inherited Foundations

- **From [Report A](../by-report/a-the-geometry-of-strategic-conflict.md) (`A-ONT`):** Players, complete contingent strategies, cardinal utility, best responses, and static Nash equilibrium.
- **From [Report B](../by-report/b-equilibrium-and-information.md) (`B-EPI`):** Information sets, incomplete information, Perfect Bayesian Equilibrium (PBE), and Sequential Equilibrium.
- **From [Report C](../by-report/c-strategic-representation-and-formalization.md) (`C-REP`):** Extensive-form game trees, perfect recall, and the Second Rendering Rule (why collapsing a tree into a matrix hides credibility).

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

Returning to [Report A](../by-report/a-the-geometry-of-strategic-conflict.md)'s Entry Deterrence payoffs (`Stay Out = (0, 5)`, `(Enter, Accommodate) = (2, 2)`, `(Enter, Fight) = (-1, -1)`):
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
- **Reputation as Dynamic Commitment:** In finite multi-stage games such as Selten's **Chain Store Paradox**, even a tiny probability `ε` that an incumbent is a committed tough type makes fighting early entrants sequentially rational to build posterior reputation `μ` (**Kreps & Wilson 1982**; **Milgrom & Roberts 1982**—parallel to **Kreps, Milgrom, Roberts & Wilson 1982** on finitely repeated Prisoner's Dilemma, deepened in [Report F](#f-repeated-interaction-reputation-and-the-shadow-of-the-future--cooperation-punishment-and-relational-stability)).

---

## 8. Behavioral & Computational Limits of Sequential Reasoning

Backward induction is a sharp benchmark, not a universal law of human psychology:
- **The Centipede Game & Limited Backward Induction:** Two players alternate choosing *Continue* (growing a pot) or *Take* (claiming the larger share and ending play). Pure backward induction predicts *Take* on move 1; in laboratories, human subjects continue for several rounds (**McKelvey & Palfrey 1992**). Even tiny uncertainty about whether an opponent has altruistic preferences or shallow lookahead makes continuing rational.
- **Level-k and Cognitive Hierarchy Theory (Nagel 1995; Camerer, Ho & Chong 2004):** Real players vary in reasoning depth (`Level-0` instinctive/salient anchor; `Level-1` best-responds to `Level-0`; `Level-2` best-responds to a mixture of `L0` and `L1`). Empirical estimates across beauty-contest and strategic games typically center around mean depth `τ ≈ 1.5–2.5`, far below infinite induction.
- **Computational Complexity Bounds:** Backward induction on an *explicitly enumerated* finite perfect-information tree runs in **linear time** in the size of the tree. Computational intractability arises when trees are **succinctly / implicitly defined** with exponential depth (generalized sequential board games are **PSPACE-hard/complete**) or involve imperfect information and chance, forcing real agents and algorithms to rely on heuristics, pruning, and learning dynamics ([Report H](../by-report/h-evolutionary-and-population-game-dynamics.md)).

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
| Alternating-Offer Bargaining, Patience & Outside Options | Sequential timing foundation | **[Report E](#e-bargaining-coalition-pressure-and-surplus-division--strategic-settlement-under-conflict-and-mutual-dependence)** (Bargaining, Coalition Pressure, and Surplus Division) |
| Indefinitely Repeated Games, Reputation Renewal & Penal Codes | Chain-store preview | **[Report F](#f-repeated-interaction-reputation-and-the-shadow-of-the-future--cooperation-punishment-and-relational-stability)** (Repeated Interaction, Reputation, and the Shadow of the Future) |
| Designing Contractual Rules, Escrows & Screening Menus | CEI commitment foundation | **[Report G](#g-mechanism-design-and-institutional-engineering--designing-rules-so-incentives-produce-desired-outcomes)** (Mechanism Design and Institutional Engineering) |
| Evolutionary Sunk-Cost Persistence & Heuristic Learning | Behavioral boundary | **[Report H](../by-report/h-evolutionary-and-population-game-dynamics.md)** (Evolutionary and Population Game Dynamics) |
| Diagnosing Commitment Traps & Endgame Collapse | Credibility diagnostics | **[Report J](../by-report/j-strategic-failure-and-diagnostic-analysis.md)** (Strategic Failure and Diagnostic Analysis) |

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

Report D gives the canon **temporal sharpness**: the discipline to distinguish bluffs from commitments, first-mover leverage from second-mover reactivity, and willpower from externalized rules. [Report E](#e-bargaining-coalition-pressure-and-surplus-division--strategic-settlement-under-conflict-and-mutual-dependence) now applies this sequential machinery directly to **bargaining, coalitions, and surplus division**.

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

---

# E. Bargaining, Coalition Pressure, and Surplus Division — Strategic Settlement Under Conflict and Mutual Dependence

## 1. Abstract

Bargaining occupies the exact intersection of cooperation and conflict: parties depend on one another to create a joint surplus, yet collide over how to divide it. Report E bridges axiomatic benchmarks (**Nash Bargaining Solution**, **Core**, **Shapley Value**) with non-cooperative sequential protocols (**Rubinstein Alternating Offers**, **Outside Option Principle**), **Putnam's Two-Level Games**, multidimensional **issue linkage vs. ringfencing**, and structural bargaining failures (**asymmetric information, shifting-power commitment problems, holdout, and hold-up**). Equipped with verified equilibrium algebra and the `E-BRG` Bargaining Surplus & Leverage Profile, models can diagnose why settlements converge, skew, stall, or collapse.

---

## 2. Inherited Foundations

- **From [Report A](../by-report/a-the-geometry-of-strategic-conflict.md) (`A-ONT`):** Cardinal vNM utility (positive affine invariance), Pareto frontier vs. Nash equilibrium, and strategic interdependence.
- **From [Report B](../by-report/b-equilibrium-and-information.md) (`B-EPI`):** Incomplete information about reservation values, signaling, and screening under asymmetric types.
- **From [Report C](../by-report/c-strategic-representation-and-formalization.md) (`C-REP`):** Fractured coalitions vs. unitary actors and representation of institutional ratification rules.
- **From [Report D](#d-sequential-strategy-and-dynamic-commitment--timing-credibility-and-subgame-structure) (`D-SEQ`):** Subgame Perfect Equilibrium (SPE), backward induction, first-mover commitment, and credible vs. non-credible threats.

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
| Indefinite Relational Contracts & Reputational Enforcement | Bargaining agreement stability preview | **[Report F](#f-repeated-interaction-reputation-and-the-shadow-of-the-future--cooperation-punishment-and-relational-stability)** (Repeated Interaction, Reputation, and the Shadow of the Future) |
| Bilateral Trade Impossibility (Myerson–Satterthwaite) & Auctions | Incomplete-info bargaining boundary | **[Report G](#g-mechanism-design-and-institutional-engineering--designing-rules-so-incentives-produce-desired-outcomes)** (Mechanism Design and Institutional Engineering) |
| Evolutionary Emergence of `50/50` Fairness Focal Points | Behavioral bargaining note | **[Report H](../by-report/h-evolutionary-and-population-game-dynamics.md)** (Evolutionary and Population Game Dynamics) |
| Diagnosing Hidden Veto Players & Ratification Traps | Two-Level Game foundation | **[Report J](../by-report/j-strategic-failure-and-diagnostic-analysis.md)** (Strategic Failure and Diagnostic Analysis) |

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

Report E provides the **Architecture of Settlement**: exact formulas for patience and fallback leverage, coalitional blocking discipline (Core, Shapley, Two-Level win-sets), and a diagnostic taxonomy of bargaining failure. [Report F](#f-repeated-interaction-reputation-and-the-shadow-of-the-future--cooperation-punishment-and-relational-stability) now extends interaction across **indefinitely repeated play, monitoring regimes, reputation, and relational contracts**.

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

---

# F. Repeated Interaction, Reputation, and the Shadow of the Future — Cooperation, Punishment, and Relational Stability

## 1. Abstract

One-shot strategic conflicts trap rational players in mutual defection; repeated interaction transforms the stage game by turning **future continuation value** into present-day enforcement. Report F establishes the complete grammar of ongoing strategic relationships: discount factors and exact cooperation thresholds, finite-horizon unraveling and the Benoit–Krishna escape, **Friedman Nash Reversion vs. the Fudenberg–Maskin Minmax Folk Theorem**, **Abreu's Optimal Penal Codes**, **Farrell–Maskin Renegotiation-Proofness**, perfect vs. imperfect public (**APS Factorization**) vs. private monitoring regimes, **KMRW reputation building**, **Baker–Gibbons–Murphy relational contracts**, and large-group / algorithmic collusion limits—packaged operationally in the `F-REP` Relational Stability Card.

---

## 2. Inherited Foundations

- **From [Report A](../by-report/a-the-geometry-of-strategic-conflict.md) (`A-ONT`):** One-shot Prisoner's Dilemma (`T > R > P > S`), dominant-strategy Nash traps, and cardinal utility.
- **From [Report B](../by-report/b-equilibrium-and-information.md) (`B-EPI`):** Public vs. private signals, incomplete-information types, and Bayesian belief updating.
- **From [Report D](#d-sequential-strategy-and-dynamic-commitment--timing-credibility-and-subgame-structure) (`D-SEQ`):** Subgame Perfect Equilibrium (SPE), backward induction, and credible vs. non-credible punishment.
- **From [Report E](#e-bargaining-coalition-pressure-and-surplus-division--strategic-settlement-under-conflict-and-mutual-dependence) (`E-BRG`):** Inside vs. outside options and surplus-sharing stability.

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
Using [Report A](../by-report/a-the-geometry-of-strategic-conflict.md)'s canonical PD payoffs (`T = 5` Temptation, `R = 3` Reward, `P = 1` Punishment, `S = 0` Sucker) under **Grim Trigger** (cooperate until any defection occurs, then play `D` forever):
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
| Formal Mechanisms, Escrows & Braided Contracts | Relational vs. formal boundary | **[Report G](#g-mechanism-design-and-institutional-engineering--designing-rules-so-incentives-produce-desired-outcomes)** (Mechanism Design and Institutional Engineering) |
| Population-Level TFT/WSLS Evolution & Network Reciprocity | Bilateral repeated-strategy anchor | **[Report H](../by-report/h-evolutionary-and-population-game-dynamics.md)** (Evolutionary and Population Game Dynamics) |
| Networked Algorithmic Collusion & Supply-Chain Shadows | Bilateral & oligopoly monitoring | **[Report I](../by-report/i-networked-games-externalities-and-systemic-inefficiency.md)** (Networked Games, Externalities, and Systemic Inefficiency) |
| Diagnosing Endgame Collapse & Post-Award Leakage | Pathologies of repeated play | **[Report J](../by-report/j-strategic-failure-and-diagnostic-analysis.md)** (Strategic Failure and Diagnostic Analysis) |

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

Report F supplies the **Temporal Enforcement Engine**: exact patience thresholds, monitoring-regime architecture, reputation dynamics, and relational contract discipline. [Report G](#g-mechanism-design-and-institutional-engineering--designing-rules-so-incentives-produce-desired-outcomes) now pivots from analyzing given repeated rules to **actively engineering institutions via Mechanism Design**.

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

---

# G. Mechanism Design and Institutional Engineering — Designing Rules So Incentives Produce Desired Outcomes

## 1. Abstract

Report G closes **Volume II** by inverting game theory from passive analysis into active **institutional engineering** ("reverse game theory"). Instead of taking rules as given and asking what equilibrium emerges, mechanism design starts from a target social choice function and constructs message spaces, allocation rules, transfers, matching protocols, audits, defaults, and braided governance so that self-interested agents with private information produce the target outcome in equilibrium. Covering the Revelation Principle, Myerson's Lemma, DSIC vs. BIC and the Wilson Doctrine, VCG (including its real-world failure modes), Gibbard–Satterthwaite and Myerson–Satterthwaite boundaries, Revenue Equivalence and optimal reserve pricing, Gale–Shapley Deferred Acceptance and Roth's impossibility, adverse selection vs. moral hazard, scaffolding/braiding, Sybil resistance, and administrative burdens, Report G equips models with the `G-MEC` Mechanism Design Specification Sheet.

---

## 2. Inherited Foundations

- **From Reports A & C (`A-ONT`, `C-REP`):** Strategic primitives, Nash traps, and elevating institutions out of payoff constants into explicit rules and players.
- **From [Report B](../by-report/b-equilibrium-and-information.md) (`B-EPI`):** Incomplete-information types, Bayesian Nash Equilibrium, single-crossing, signaling, and screening.
- **From Reports D–F (`D-SEQ`, `E-BRG`, `F-REP`):** Credible commitment, outside options (Individual Rationality), and repeated relational enforcement.

Report G formalizes the canon's core engineering premise: **persistent institutional dysfunction is usually a mechanism-design bug, not a character defect**—stop exhorting agents to act against their best responses and redesign the rule-set instead.

---

## 3. Reverse Game Theory: Formal Architecture of Mechanism Design

A mechanism `Γ = (M, g)` consists of:
- **Message Space (`M = ×_i M_i`):** The legal bids, reports, menus, or actions participants may submit.
- **Outcome Function (`g: M → X`):** The deterministic or randomized mapping from message profiles to allocations, matches, policies, or monetary transfers.

The designer wants to implement a **Social Choice Function `f(θ)`** that depends on agents' privately known types `θ = (θ_1, …, θ_n)` without knowing `θ` in advance.

### The Revelation Principle (Gibbard 1973; Dasgupta, Hammond & Maskin 1979; Myerson 1979)
**Theorem:** Any outcome implementable in dominant strategies or Bayesian Nash equilibrium by *any* arbitrarily complex indirect mechanism can also be implemented by a **direct revelation mechanism** (`M_i = Θ_i`, `g = f`) in which every agent finds it optimal to **report their true type `θ_i` truthfully**.

- **Why It Matters:** Without loss of generality, the engineer can characterize the entire **implementability frontier** using direct incentive-compatibility inequalities—and prove impossibility results across *all* conceivable rule systems at once.
- **Practical Caveat:** The Revelation Principle is an *analytical shortcut*, not a command to deploy raw direct questionnaires in the field. Indirect mechanisms (ascending English auctions, simple contract menus, posted prices) often save communication bandwidth, protect privacy, and ease cognitive load while achieving the same equilibrium allocation.

### Incentive Compatibility (IC) and Individual Rationality (IR)

```text
DSIC (Dominant-Strategy IC):
  u_i(g(θ_i, θ_-i), θ_i) ≥ u_i(g(θ'_i, θ_-i), θ_i)      for all θ_i, θ'_i, θ_-i

BIC (Bayesian Nash IC):
  E_{θ_-i}[u_i(g(θ_i, θ_-i), θ_i) | θ_i] ≥ E_{θ_-i}[u_i(g(θ'_i, θ_-i), θ_i) | θ_i]

IR (Participation Constraint):
  u_i(g(θ_i, θ_-i), θ_i) ≥ u_i^0(θ_i)                    (ex-post or interim)
```

### Myerson's Lemma (1981): The Exact Single-Parameter Boundary
In single-parameter quasilinear settings (`u_i = θ_i · x_i - p_i`, where `x_i ∈ [0, 1]` is allocation probability and `p_i` is payment):
1. An allocation rule `x_i(θ_i, θ_-i)` is **DSIC-implementable** (by *some* payment rule) **if and only if** `x_i` is **monotone non-decreasing** in `θ_i`.
2. Given `p_i(0, θ_-i) = 0`, the truth-inducing payment rule is **uniquely pinned down** by the envelope formula:
   ```text
   p_i(θ_i, θ_-i) = θ_i · x_i(θ_i, θ_-i) - ∫_0^{θ_i} x_i(z, θ_-i) dz
   ```

---

## 4. DSIC vs. BIC, Impossibility Boundaries, and the Wilson Doctrine

| Dimension | Dominant-Strategy (DSIC) | Bayesian Nash (BIC) |
|---|---|---|
| **Epistemic Requirement** | Zero beliefs about opponents needed (belief-free) | Requires consistent beliefs & Common Prior |
| **Robustness** | High; immune to strategic belief errors | Fragile ("knife-edge") if designer misestimates priors |
| **Implementable Set** | Narrower; constrained by monotonicity / VCG | Broader; allows higher expected extraction when types correlate (Crémer–McLean) |
| **Cognitive Load** | Minimal for participants ("just bid true value") | High (requires optimal bid shading against type distributions) |

### Three Load-Bearing Impossibility Theorems Every Engineer Must Respect
1. **Gibbard–Satterthwaite Theorem (1973, 1975):** For deterministic **ordinal voting / social choice without monetary transfers** over **`≥ 3` outcomes** with unrestricted preferences, the *only* onto, strategy-proof (DSIC) rule is a **dictatorship**. *(Escape routes: restrict preferences to single-peaked domains → median voter; introduce quasilinear monetary transfers → VCG; or relax to randomization/BIC.)*
2. **Myerson–Satterthwaite Theorem (1983):** In bilateral trade with private, independently distributed buyer valuation and seller cost whose ranges overlap, **no mechanism** can simultaneously achieve **ex-post allocative efficiency, BIC, interim IR, and budget balance (no external subsidy)**. Some profitable trades *must* fail to happen under private information unless subsidized.
3. **Roth's Matching Impossibility (1982):** In two-sided matching markets, **no stable matching mechanism** can be dominant-strategy incentive compatible for **both sides simultaneously**.

### The Wilson Doctrine and Detail-Free Design (Wilson 1987; Bergemann & Morris 2005)
**Robert Wilson** urged institutional engineers to avoid brittle mechanisms tuned to exact common-knowledge priors the designer does not actually possess. **Bergemann and Morris (2005)** proved that requiring Bayesian implementation robustly across *all* possible higher-order belief hierarchies is equivalent (in separable environments) to **ex-post IC**—providing formal grounding for simple, portable, **detail-free** designs (posted prices, ascending auctions, simple reserve thresholds).

---

## 5. Adverse Selection vs. Moral Hazard: The Two Engineering Templates

| Asymmetry Class | Timing | Hidden Object | Core Engineering Lever | Fundamental Trade-Off |
|---|---|---|---|---|
| **Adverse Selection** | Pre-contractual | Hidden **type** (risk, cost, quality) | **Screening menus** calibrated via Single-Crossing | **Efficiency vs. Information Rent:** distort low-type allocation downward to stop high types from mimicking and capturing excessive rent |
| **Moral Hazard** | Post-contractual | Hidden **action** (effort, prudence, risk-taking) | **Outcome-contingent transfers, audits, escrows, vesting** | **Incentives vs. Risk-Sharing:** stronger outcome pay motivates effort but loads uncontrollable noise onto risk-averse agents (constrained further by **limited liability**) |

When adverse selection and moral hazard interact simultaneously, overly elaborate contract menus invite cross-gaming; surprisingly simple menus (or even a single robust contract with clear audit thresholds) frequently outperform fragile theoretically optimal menus (**Gottlieb & Moreira 2022**).

---

## 6. Anchor Case 1: Auctions, VCG, Revenue Equivalence, and Optimal Reserves

### The Vickrey–Clarke–Groves (VCG) Mechanism
For general quasilinear social-welfare maximization (`x* = argmax_x Σ_i v_i(x)`), VCG makes truth-telling a **dominant strategy** by charging each agent `i` the **Clarke pivot externality**—the welfare loss `i`'s presence imposes on all other participants:

```text
p_i(v) = max_{x} Σ_{j ≠ i} v_j(x)  -  Σ_{j ≠ i} v_j(x*)
```

For a single indivisible object, VCG reduces directly to the **Vickrey second-price sealed-bid auction**: the highest bidder wins and pays the second-highest bid.

**Critical VCG Real-World Caveats (Ausubel & Milgrom 2006, *"The Lovely but Lonely Vickrey Auction"*):** Do not prescribe VCG blindly! Outside single-item settings, combinatorial VCG suffers from:
- **Zero/Low & Non-Monotonic Revenue:** Adding a competing bidder can actually *reduce* VCG revenue when items are complements.
- **Collusion & Shill / False-Name Bidding:** Bidders can submit fake loser identities or coordinate bids to crush pivot payments to zero.
- **Budget-Balance Failure:** VCG transfers generally do not sum to zero in bilateral or public-good settings (Green–Laffont / Myerson–Satterthwaite).
- **Privacy & Elicitation Burden:** Asking firms to disclose exact private valuations over exponential bundles is computationally and commercially hazardous.

### Revenue Equivalence and Myerson's Optimal Reserve Price
**Revenue Equivalence Theorem (Vickrey 1961; Myerson 1981; Riley & Samuelson 1981):** With **risk-neutral, symmetric** bidders holding **independent private values** drawn from a common continuous distribution, *any* two auction formats with the same allocation rule and the same zero-type expected payoff (including First-Price, Second-Price, English, and Dutch auctions) yield **identical expected seller revenue**.

**How to Raise Revenue — Myerson's Optimal Reserve (Verified Math):** Revenue Equivalence shows that switching between First-Price and Second-Price auctions does *not* raise expected revenue under IPV symmetry; the seller must alter allocation via a **reserve price `r*`** excluding negative **virtual valuations** `ψ(v) = v - (1 - F(v)) / f(v) < 0`.
- For `n = 2` bidders with `v_i ~ Uniform[0, 1]`, `ψ(v) = v - (1 - v)/1 = 2v - 1 ≥ 0 ⇒ r* = 1/2`.
- **Without reserve (`r = 0`):** Expected second-price revenue is `E[min(v_1, v_2)] = 1/3 ≈ 0.333`.
- **With optimal reserve (`r* = 1/2`):**
  - Both bids `< 1/2` (`prob = 1/4`): item unsold, revenue `0`.
  - Exactly one bid `≥ 1/2` (`prob = 1/2`): winner pays reserve `1/2` → expected contribution `(1/2)(1/2) = 1/4`.
  - Both bids `≥ 1/2` (`prob = 1/4`): winner pays `min(v_1, v_2)` over `[1/2, 1]`, whose conditional mean is `1/2 + (1/3)(1/2) = 2/3` → expected contribution `(1/4)(2/3) = 1/6`.
  - **Total Expected Revenue:** `1/4 + 1/6 = 5/12 ≈ 0.417` (**+25% revenue gain** over `1/3`, at the cost of inefficiently withholding the item `25%` of the time when both bidders fall below `1/2`).

In practice, auction design details matter enormously: in the 2000–2001 European 3G spectrum auctions, simultaneous ascending designs with strong entry competition (e.g., the UK) raised vastly higher per-capita revenues than vulnerable designs plagued by bidder consolidation and low reserves (e.g., Switzerland) (**Klemperer 2002**).

---

## 7. Anchor Case 2: Matching Markets Without Prices (Gale–Shapley & Kidney Exchange)

Where monetary prices are repugnant or illegal (medical residencies, public school seats, transplant organs), **market design** (**Roth 2002, 2015**) builds **thick, uncongested, safe (strategy-proof), and stable** allocation mechanisms.

- **Gale–Shapley Deferred Acceptance (1962):** Proposers apply sequentially down their preference lists; receivers tentatively hold their best applicants up to capacity and reject excess applicants until no rejections remain.
  - **Guarantees:** Always produces a **stable matching** (no *blocking pair* who both prefer each other over assigned matches, preventing unraveling and side deals) and is **dominant-strategy truthful for the proposing side** (while receivers may still gain by strategic truncation—Roth 1982).
  - **Contrast with Immediate Acceptance ("Boston Mechanism"):** Permanently locking first-round seats punishes truthful ranking and rewards gaming; Boston Public Schools switched to Deferred Acceptance in 2005 based on **Abdulkadiroğlu & Sönmez (2003)**.
- **Kidney Exchange (Roth, Sönmez & Ünver 2004, 2005):** Uses **Top Trading Cycles (TTC)** and non-simultaneous altruistic donor chains to match incompatible patient–donor pairs without prices, relying on clearinghouse thickness and logistical synchronization.

---

## 8. Practical Institutional Levers, Braiding, and Real-World Friction

Formal mechanisms live inside legal, administrative, and social reality. Five practical engineering levers bridge theorem to deployment:
1. **Eligibility & Sybil Resistance (Douceur 2002):** Any mechanism indexing votes, reputations, or subsidies per identity breaks if creating fake identities is cheap (**Sybil attack**). Defend via identity verification, cryptographic stake/cost barriers, or social-graph attestation.
2. **Defaults & Choice Architecture:** Under bounded rationality, the default outcome when no action is taken exerts massive gravitational pull—align the path of least resistance with the desired equilibrium.
3. **Audits & Random Inspection:** Deter moral hazard when continuous monitoring is unaffordable by tuning `(audit_probability × verified_penalty) > shirking_gain`, respecting limited-liability caps.
4. **Scaffolding & Braiding (Gilson, Sabel & Scott 2010; Hadfield & Bozovic 2016):** Formal contracts often do not replace informal relational trust—they **scaffold** it (defining clear shared categories of breach) and **braid** it (using low-powered formal information-sharing obligations to make each party's capabilities and conduct observable so informal reciprocity can take over).
5. **Administrative Burdens & Workflow Attachment (Herd & Moynihan 2018):** Learning, compliance, and psychological costs act as hidden taxes that screen out legitimate participants (often unequally) or render an otherwise incentive-compatible rule inert when required data is missing or misaligned with operators' actual workflows.

---

## 9. Failure Modes and Repair Table

| Failure Mode | Mechanism | Analytical Distortion | Canon Repair Move |
|---|---|---|---|
| **Blind VCG Prescription** | Treating VCG as universally optimal in multi-item or bilateral settings | Budget deficits, collusion collapse, shill-bid exploits, zero revenue | Audit VCG caveats (Ausubel–Milgrom); consider ascending/combinatorial clock or posted-price hybrids |
| **Knife-Edge BIC Fragility** | Tuning a mechanism to exact assumed prior distributions | Rules collapse catastrophically when true type distributions shift | Apply the **Wilson Doctrine**: prefer detail-free, prior-independent, or ex-post IC designs |
| **Two-Sided Strategy-Proof Myth** | Assuming Deferred Acceptance makes *both* sides truthful | Missing strategic list truncation by the receiving side (Roth 1982) | Make the more vulnerable/less sophisticated side (e.g., students/patients) the **proposing side** |
| **Missing Revenue Equivalence Conditions** | Claiming First- and Second-Price auctions always yield equal revenue | Ignoring risk aversion, bidder asymmetry, or affiliated/common values | Verify symmetry, risk neutrality, and IPV; under common values, English ascending auctions mitigate Winner's Curse (Milgrom–Weber 1982) |
| **Sybil & Identity Blindness** | Treating digital accounts as one-to-one human agents | Quadratic voting, reputation systems, or airdrops drained by sockpuppets | Enforce economic cost, identity attestation, or stake-weighted/Sybil-resistant bounds |
| **Workflow & Data Disconnection** | Deploying incentive rules whose triggers lack reliable live data | Mechanism sits inert or creates perverse manual workarounds | Audit data preconditions, administrative burden, and operator workflow attachment before launch |

---

## 10. Operational Doctrine for Strategic Analysis

1. **Name the Target Social Choice Function First:** Clarify whether the institution maximizes allocative efficiency, seller revenue, fairness/stability, or speed—you cannot optimize all simultaneously (Myerson–Satterthwaite, optimal reserve trade-off).
2. **Audit Impossibility Boundaries Early:** Check Gibbard–Satterthwaite (ordinal voting without money), Myerson–Satterthwaite (efficient budget-balanced bilateral trade), and Roth (two-sided strategy-proofness) before promising a unicorn mechanism.
3. **Verify Both IC and IR:** A brilliant incentive-compatible rule that violates Individual Rationality (worse than outside options) simply drives participants into black markets or non-participation.
4. **Apply the Wilson Test:** Ask how badly the mechanism breaks if your guess about participants' beliefs or distributions is off by 30%. Prefer simpler, detail-free rules over fragile theoretical optima.
5. **Red-Team the Exploit Surface:** Test every proposed mechanism for collusion, shill/Sybil identities, blocking pairs/side-deals, administrative exclusion, and workflow bypass before shipping.

---

## 11. Assistant Imitation Patterns

### Pattern 1: Exposing a Fragile Allocation Mechanism
- **Naive:** *"To assign popular internal project rotations fairly, let's have engineers rank their top 3 choices and fill slots immediately in round 1 for whoever ranked each project #1."*
- **Canon-Disciplined:** *"That is the **Boston (Immediate Acceptance) mechanism**, which is **not strategy-proof**: engineers who truthfully rank an oversubscribed #1 project risk losing out on their #2 choice once #2 fills with people who ranked it #1, triggering gaming and resentment. Switch to **Engineer-Proposing Gale–Shapley Deferred Acceptance** (tentatively holding slots across rounds until final convergence), which guarantees a **stable matching** with zero blocking pairs and makes truthful ranking a dominant strategy for every engineer."*

### Pattern 2: Checking VCG Caveats & Reserve Pricing
- **Naive:** *"Let's switch our enterprise ad-slot marketplace from First-Price to VCG so revenue rises and bidders can't game the auction."*
- **Canon-Disciplined:** *"Two cautions before switching: (1) Under symmetric IPV conditions, **Revenue Equivalence** guarantees that simply switching from First-Price to Second-Price/VCG leaves expected revenue unchanged—if revenue is the goal, introduce an optimized **reserve price** (Myerson 1981) or broaden bidder thickness; (2) In multi-slot combinatorial settings, VCG is vulnerable to **bidder collusion, shill bidding, and low/non-monotonic revenue** (Ausubel & Milgrom 2006). Evaluate whether a Generalized Second-Price (GSP) or reserve-backed ascending auction better fits your exploit surface."*

---

## 12. RAG-Ready Artifacts

### Mechanism Design Specification Sheet (`G-MEC`)

| Field | Allowed Values / Format | Operational Purpose |
|---|---|---|
| `social_choice_target` | `efficiency` \| `revenue` \| `stable_matching` \| `compliance` \| `equity` | Exposes objective trade-offs upfront |
| `asymmetry_class` | `adverse_selection` \| `moral_hazard` \| `combined` | Selects screening menu vs. outcome-transfer/audit design |
| `ic_and_ir_regime` | `DSIC` \| `ex_post_IC` \| `BIC` + verified `IR` participation floor | Ensures truth-telling and voluntary participation both hold |
| `impossibility_check` | `Gibbard_Satterthwaite` \| `Myerson_Satterthwaite` \| `Roth_2sided` \| `clear` | Blocks mathematically impossible design promises |
| `wilson_robustness` | `detail_free` \| `prior_sensitive` | Flags knife-edge assumptions about common priors |
| `engineering_levers` | `reserve_price` \| `DA_matching` \| `screening_menu` \| `transfers` \| `defaults` \| `audits` \| `braiding` | Maps abstract design to executable institutional rules |
| `exploit_and_friction_audit` | Collusion, Sybil/shill, blocking pairs, administrative burden, workflow fit | Catches real-world operational failure before launch |

### Mechanism Design Pre-Flight Checklist
1. Does the allocation rule satisfy **monotonicity** (Myerson's Lemma) and voluntary **participation (IR)**?
2. Which **impossibility theorem** constrains our combination of efficiency, truthfulness, and budget balance?
3. If participants misestimate priors or hold weird beliefs, does the mechanism survive the **Wilson Doctrine**?
4. How does the mechanism behave against **coalitional collusion, Sybil accounts, and side-market blocking pairs**?
5. Do the **data preconditions** and **administrative burdens** match how operators actually work on the ground?

---

## 13. Boundary Discipline & Canon Continuity

| Concept | Report G Treatment | Deepened In |
|---|---|---|
| Spontaneous Order Without a Central Designer | Top-down engineered contrast | **[Report H](../by-report/h-evolutionary-and-population-game-dynamics.md)** (Evolutionary and Population Game Dynamics) |
| Congestion Pricing, Price of Anarchy & Network Externalities | Allocation & matching toolkit | **[Report I](../by-report/i-networked-games-externalities-and-systemic-inefficiency.md)** (Networked Games, Externalities, and Systemic Inefficiency) |
| Diagnosing Workflow Mismatch & Metric Corruption | Pre-flight failure audit | **[Report J](../by-report/j-strategic-failure-and-diagnostic-analysis.md)** (Strategic Failure and Diagnostic Analysis) |
| Institutional Drift, Layering & Long-Run Ecological Fitness | Static mechanism architecture | **[Report L](../by-report/l-institutional-evolution-and-strategic-ecology.md)** (Institutional Evolution and Strategic Ecology) |

---

## 14. Source Conflict Map

- **Optimal Prior-Dependent Mechanisms vs. Simple Robust Mechanisms:** Bayesian mechanism design (Myerson 1981; Crémer & McLean 1988) achieves sharp theoretical maxima by exploiting exact prior distributions; robust mechanism design (Wilson 1987; Bergemann & Morris 2005; Carroll 2015) shows that simple linear contracts, posted prices, and prior-independent reserves dominate under model misspecification. **Canon Integration:** Compute the Myerson optimum to understand the theoretical upper bound, then deploy the simplest Wilson-robust rule that captures most of the gain without brittle prior sensitivity.
- **Formal Mechanism Precision vs. Braided Relational Governance:** Pure mechanism design treats rules as self-contained incentive machines; institutional scholars (Hadfield & Bozovic 2016; Ostrom 1990) show that complex innovative settings require braiding formal disclosure rules with informal relational adaptation. **Canon Integration:** Engineer hard DSIC/escrow mechanisms for crisp verifiable exchanges (auctions, matching, clearing), and braid formal scaffolding with relational enforcement where contingencies are unspecifiable.

---

## 15. Doctrine Capsule

1. Mechanism design is **reverse game theory**: fix the desired outcome first, then engineer rules that make it an equilibrium.
2. The **Revelation Principle** bounds what is achievable via direct truthful mechanisms, even when indirect mechanisms are cleaner to deploy.
3. In single-parameter quasilinear settings, an allocation is DSIC-implementable **iff it is monotone** (Myerson's Lemma).
4. Respect the three walls: **Gibbard–Satterthwaite** (voting without money), **Myerson–Satterthwaite** (efficient budget-balanced bilateral trade), and **Roth** (two-sided strategy-proof matching).
5. **VCG** is strategy-proof and efficient—yet vulnerable to collusion, shill bidding, budget deficits, and revenue collapse outside single-item auctions.
6. **Revenue Equivalence** requires symmetric, risk-neutral IPV bidders; raising revenue requires changing allocation rules (e.g., Myerson's optimal reserve price).
7. Follow the **Wilson Doctrine**: prefer simple, detail-free designs over knife-edge Bayesian contraptions.
8. Every mechanism dies on contact with reality if it ignores **Sybil identities, administrative burdens, or operator workflow attachment**.

---

## 16. What Report G Gives the Canon

Report G closes **Volume II (Major Operating Domains)** by completing the engineering register: turning incentives, timing, bargaining, and repetition into executable institutional blueprints. **Volume III (Reports H–J)** now relaxes hyper-rationality and central design—moving into evolutionary populations, network topologies, and forensic failure diagnosis.

---

## Primary Anchor Bibliography

- Vickrey, W. (1961). "Counterspeculation, Auctions, and Competitive Sealed Tenders." *Journal of Finance*, 16(1), 8–37.
- Gale, D., & Shapley, L. S. (1962). "College Admissions and the Stability of Marriage." *American Mathematical Monthly*, 69(1), 9–15.
- Clarke, E. H. (1971). "Multipart Pricing of Public Goods." *Public Choice*, 11, 17–33; and Groves, T. (1973). "Incentives in Teams." *Econometrica*, 41(4), 617–631.
- Gibbard, A. (1973). "Manipulation of Voting Schemes: A General Result." *Econometrica*, 41(4), 587–601.
- Satterthwaite, M. A. (1975). "Strategy-Proofness and Arrow's Conditions." *Journal of Economic Theory*, 10(2), 187–217.
- Dasgupta, P., Hammond, P., & Maskin, E. (1979). "The Implementation of Social Choice Rules: Some General Results on Incentive Compatibility." *Review of Economic Studies*, 46(2), 185–216.
- Myerson, R. B. (1981). "Optimal Auction Design." *Mathematics of Operations Research*, 6(1), 58–73.
- Riley, J. G., & Samuelson, W. F. (1981). "Optimal Auctions." *American Economic Review*, 71(3), 381–392.
- Roth, A. E. (1982). "The Economics of Matching: Stability and Incentives." *Mathematics of Operations Research*, 7(4), 617–628.
- Milgrom, P. R., & Weber, R. J. (1982). "A Theory of Auctions and Competitive Bidding." *Econometrica*, 50(5), 1089–1122.
- Myerson, R. B., & Satterthwaite, M. A. (1983). "Efficient Mechanisms for Bilateral Trading." *Journal of Economic Theory*, 29(2), 265–281.
- Wilson, R. (1987). "Game-Theoretic Analyses of Trading Processes." In T. Bewley (Ed.), *Advances in Economic Theory* (pp. 33–70). Cambridge University Press.
- Crémer, J., & McLean, R. P. (1988). "Full Extraction of the Surplus in Bayesian and Dominant Strategy Auctions." *Econometrica*, 56(6), 1247–1257.
- Douceur, J. R. (2002). "The Sybil Attack." *IPTPS 2002*, LNCS 2429, 251–260.
- Klemperer, P. (2002). "What Really Matters in Auction Design." *Journal of Economic Perspectives*, 16(1), 169–189.
- Abdulkadiroğlu, A., & Sönmez, T. (2003). "School Choice: A Mechanism Design Approach." *American Economic Review*, 93(3), 729–747.
- Roth, A. E., Sönmez, T., & Ünver, M. U. (2004). "Kidney Exchange." *Quarterly Journal of Economics*, 119(2), 457–488.
- Bergemann, D., & Morris, S. (2005). "Robust Mechanism Design." *Econometrica*, 73(6), 1771–1813.
- Ausubel, L. M., & Milgrom, P. (2006). "The Lovely but Lonely Vickrey Auction." In P. Cramton, Y. Shoham, & R. Steinberg (Eds.), *Combinatorial Auctions* (pp. 17–40). MIT Press.
- Gilson, R. J., Sabel, C. F., & Scott, R. E. (2010). "Braiding: The Interaction of Formal and Informal Contracting in Theory, Practice, and Doctrine." *Columbia Law Review*, 110(6), 1377–1447.
- Carroll, G. (2015). "Robustness and Linear Contracts." *American Economic Review*, 105(2), 536–563.
- Hadfield, G. K., & Bozovic, I. (2016). "Scaffolding: Using Formal Contracts to Support Informal Relations in Support of Innovation." *Wisconsin Law Review*, 2016(5), 980–1032.
- Herd, P., & Moynihan, D. P. (2018). *Administrative Burden: Policymaking by Other Means*. Russell Sage Foundation.
- Gottlieb, D., & Moreira, H. (2022). "Simple Contracts with Adverse Selection and Moral Hazard." *Theoretical Economics*, 17(3), 1357–1401.
