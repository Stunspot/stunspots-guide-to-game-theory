---
type: Reference
title: "I. Networked Games, Externalities, and Systemic Inefficiency — Coordination Failure, Congestion, and the Price of Anarchy"
description: "Analyzes strategy across structured graphs via congestion potentials, Pigou and Braess paradoxes, Price of Anarchy vs. Price of Stability, Katz-Bonacich peer games, threshold cascades, and multiplex financial contagion."
tags:
  - game-theory
  - strategic-systems
  - network-games
  - externalities
  - price-of-anarchy
  - contagion
  - i-net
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
  - id: canon-c-rep
    resource: "/c-strategic-representation-and-formalization.md"
    title: "C. Strategic Representation and Formalization — Modeling Strategic Reality with Matrices, Trees, Information Sets, and Type Spaces"
  - id: canon-f-rep
    resource: "/f-repeated-interaction-reputation-and-the-shadow-of-the-future.md"
    title: "F. Repeated Interaction, Reputation, and the Shadow of the Future — Cooperation, Punishment, and Relational Stability"
  - id: canon-g-mec
    resource: "/g-mechanism-design-and-institutional-engineering.md"
    title: "G. Mechanism Design and Institutional Engineering — Designing Rules So Incentives Produce Desired Outcomes"
  - id: canon-h-evo
    resource: "/h-evolutionary-and-population-game-dynamics.md"
    title: "H. Evolutionary and Population Game Dynamics — Strategy Without Deliberation"
  - id: zenodo-canon
    resource: "https://doi.org/10.5281/zenodo.21039265"
    title: "Stunspot's Guide to Game Theory (Zenodo archive)"
    author: "human:stunspot"
  - id: primary-anchor-bibliography
    resource: "Curated Primary Anchor Bibliography in Report I (22 canonical works)"
    title: "Primary Anchor Bibliography"
x-cd-canon: "Stunspot's Guide to Game Theory"
x-cd-canon-version: "1.2"
x-cd-report-code: "I"
x-cd-artifact-id: "I-NET"
x-cd-volume: "Volume 3. H-J — Constraint and Specialization Layers"
x-cd-tier: "Tier 2"
---

# I. Networked Games, Externalities, and Systemic Inefficiency — Coordination Failure, Congestion, and the Price of Anarchy

## 1. Abstract

In real economic, technical, and social systems, agents rarely interact in an anonymous, well-mixed soup; they interact across **structured networks `G = (V, E)`** where externalities flow along concrete edges, hubs amplify contagion, and local best responses degrade global welfare. Report I integrates non-cooperative game theory with spectral graph theory and algorithmic game theory—covering **Rosenthal's potential-game congestion theory**, verified **Pigou (`4/3`)** and **Braess (`1.5 → 2.0`)** proofs, exact **Price of Anarchy (PoA)** and **Price of Stability (PoS)** bounds across non-atomic, unweighted atomic, weighted atomic, and polynomial latency regimes, **Roughgarden's smoothness and topology independence**, **Katz–Bonacich centrality** (with its spectral-radius condition) vs. **strategic-substitute free-riding (`λ_min`)**, **threshold and submodular cascades**, **multilayer financial contagion**, and supply-chain / algorithmic bottlenecks—operationalized in the `I-NET` Network Externality & Cascade Diagnostic.

---

## 2. Inherited Foundations

- **From Reports A & C (`A-ONT`, `C-REP`):** Best responses, Nash traps, and representation choice (why an undirected solvency graph misses directed liquidity runs or overlapping-portfolio fire sales).
- **From Reports F & G (`F-REP`, `G-MEC`):** Repeated relational restraint, matching-market thickness/congestion, and Pigouvian/pricing levers.
- **From [Report H](./h-evolutionary-and-population-game-dynamics.md) (`H-EVO`):** Structured-population assortment (`b / c > k`) and population tipping points.

Report I asks: *How does the topology of interdependence—graph edges, congestion curves, hubs, and multiplex layers—turn locally rational choices into catastrophic systemic inefficiency or explosive cascades?*

---

## 3. Congestion Games, Potential Functions, Pigou, and Braess

When independent agents choose subsets of shared facilities (roads, servers, spectrum channels, queues) whose cost `c_e(n_e)` rises with load `n_e`, they play a **congestion game**.

### Rosenthal's Exact Potential Game (1973)
**Robert Rosenthal (1973)** proved that every unweighted congestion game is an **Exact Potential Game** (**Monderer & Shapley 1996**) admitting the global potential function:

```text
Φ(s) = Σ_{e ∈ E} Σ_{j=1}^{n_e(s)} c_e(j)
```

Whenever any single player switches strategies, the change in that player's private cost equals the exact change in `Φ(s)`. Because `Φ` is finite and bounded below, selfish best-response updates cannot cycle—guaranteeing that **a Pure Nash Equilibrium (PNE) always exists**. Yet local minima of `Φ(s)` differ from minima of total social cost `C(s) = Σ_e n_e(s) · c_e(n_e(s))` because selfish agents ignore the **marginal congestion externality** they impose on other users of edge `e`.

### Verified Benchmark 1: Pigou's Network (`PoA = 4/3`)
One unit of non-atomic traffic travels from `s` to `t` across two parallel links:
- Upper link: constant latency `c_1(x) = 1`.
- Lower link: linear congestion latency `c_2(x) = x`, where `x ∈ [0, 1]` is the traffic share on the lower link.
- **Selfish Equilibrium:** Because `x ≤ 1`, taking the lower link weakly dominates the upper link; all drivers crowd onto the lower link (`x = 1`), yielding latency `1` per driver and **total social cost `1.0`**.
- **Social Optimum:** Minimize `C(x) = (1 - x) · 1 + x · x = 1 - x + x²`. Setting `C'(x) = -1 + 2x = 0` yields `x* = 1/2`, with **optimal social cost `0.5(1) + 0.5(0.5) = 0.75`**.
- **Price of Anarchy:** `1.0 / 0.75 = 4/3 ≈ 1.333`—uncoordinated play imposes a **33.3% increase in total travel cost** (`25%` avoidable waste).

### Verified Benchmark 2: Braess's Paradox (1968) — Adding Capacity Makes Everyone Worse Off
One unit of traffic travels from `s` to `t` through a symmetric diamond network:
- **Top path (`s → u → t`):** `c_{su}(x) = x`, `c_{ut}(x) = 1`.
- **Bottom path (`s → v → t`):** `c_{sv}(x) = 1`, `c_{vt}(x) = x`.
- **Before Shortcut:** Symmetric equilibrium splits `1/2` top and `1/2` bottom; every driver experiences latency **`0.5 + 1 = 1.5`**.
- **Add Zero-Cost Directed Shortcut (`u → v`, `c_{uv} = 0`):** Now consider zig-zag path `s → u → v → t`. For any traffic split where `x_{su} < 1` or `x_{vt} < 1`, taking `s → u → v → t` strictly beats `s → u → t` and `s → v → t`. Consequently **100% of traffic switches to `s → u → v → t`**, driving equilibrium latency to **`1 + 0 + 1 = 2.0`**—every single driver becomes **33.3% slower** after building a free zero-latency highway! Closing the shortcut restores `1.5`.

---

## 4. Price of Anarchy (PoA) and Price of Stability (PoS)

Introduced by **Koutsoupias and Papadimitriou (1999)** and systematized by **Roughgarden and Tardos (2002)** and **Anshelevich et al. (2008)**:
- **Price of Anarchy (PoA):** Ratio of the social cost of the **worst** Nash equilibrium to the social optimum (`Cost(worst NE) / Cost(OPT)`). Measures the worst-case cost of pure decentralization.
- **Price of Stability (PoS):** Ratio of the social cost of the **best** Nash equilibrium to the social optimum (`Cost(best NE) / Cost(OPT)`). Measures the minimum cost of equilibrium when a *weak authority* can suggest or seed a favorable equilibrium.

### Verified Inefficiency Bounds Across Regimes

| Game & Latency Class | Objective | Exact / Asymptotic Bound | Canonical Source |
|---|---|---|---|
| **Non-atomic selfish routing**, affine latencies (`ax + b`) | Total cost (sum) | **PoA = `4/3 ≈ 1.333`** | Roughgarden & Tardos (2002) |
| **Non-atomic selfish routing**, degree-`d` polynomial latencies | Total cost (sum) | **PoA = `Θ(d / ln d)`** | Roughgarden (2003) |
| **Unweighted atomic congestion**, affine latencies (Pure, Mixed, CCE) | Total cost (sum) | **PoA = `5/2 = 2.5`** | Christodoulou & Koutsoupias (2005) |
| **Weighted atomic congestion**, affine latencies | Total cost (sum) | **PoA = `(3 + √5)/2 ≈ 2.618`** | Awerbuch, Azar & Epstein (2005) |
| **Atomic congestion**, degree-`d` polynomial latencies | Total cost (sum) | **PoA = `d^{Θ(d)}`** (`(Θ(d / ln d))^{d+1}`; exact weighted `Φ_d^{d+1}` where `(Φ_d + 1)^d = Φ_d^{d+1}`) | Aland et al. (2011) |
| **Fair cost-sharing network design** (`n` players, equal edge split) | Total cost (sum) | **PoA = `n`**, **PoS = `H_n = Σ_{k=1}^n (1/k) ≈ ln(n) + 0.577`** | Anshelevich et al. (2008) |

### Three Profound Design Insights from Algorithmic Game Theory
1. **Topology Independence (Roughgarden 2003):** For a fixed class of non-atomic latency functions (e.g., affine), worst-case PoA is **independent of network complexity**—realized on Pigou's trivial two-link graph! Fixing routing inefficiency requires altering **cost functions** (e.g., marginal-cost **Pigouvian congestion tolls** `τ_e = x_e · c'_e(x_e)`, which restore `PoA = 1`), not blindly laying more links.
2. **Smoothness Extends PoA to Learning (Roughgarden 2015):** Because affine congestion PoA bounds satisfy Roughgarden's `(λ, μ)`-smoothness condition, the exact same bounds (`4/3`, `5/2`, `2.618`) hold automatically not only for Pure NE, but also for **Mixed NE, Correlated Equilibria, Coarse Correlated Equilibria, and decentralized no-regret learning trajectories**!
3. **Architecture-Responsive Coordination (PoA vs. PoS Gap):** In `100`-player fair cost-sharing network design, worst-case `PoA = 100`, yet `PoS = H_100 ≈ 5.19`. When PoA is huge while PoS is small, a lightweight coordinating signal or initial protocol default captures almost all social welfare without heavy coercion.

---

## 5. Peer Externalities on Networks: Complements vs. Substitutes

Beyond congestion, local peer games on adjacency matrix `G` (`g_{ij} = 1` if `i` and `j` interact) split sharply by whether neighbors' efforts are **strategic complements** or **strategic substitutes** (**Jackson & Zenou 2015**).

### Strategic Complements & Katz–Bonacich Centrality (Ballester, Calvó-Armengol & Zenou 2006)
When neighbors' effort raises your marginal return (technology standards, collaborative R&D, norm conformity, criminal peer groups), linear-quadratic best responses `x_i = α + δ · Σ_j g_{ij} x_j` yield a **unique interior Nash equilibrium** proportional to each node's **Katz–Bonacich centrality**:

```text
x* = α · (I - δ · G)^(-1) · 1       provided  δ · λ_max(G) < 1
```

- **Spectral Radius Gate (`δ · λ_max(G) < 1`):** If peer complementarity exceeds `1 / λ_max(G)` (where `λ_max(G)` is the largest eigenvalue of `G`), positive feedback explodes to boundary constraints or corner equilibria.
- **Key-Player Interdiction:** The optimal node to subsidize (for prosocial adoption) or remove (for criminal/malware disruption) is **not** simply the highest-degree hub—it is the **Ballester–Calvó-Armengol–Zenou Key Player** maximizing the drop in aggregate equilibrium activity (`b_i² / m_{ii}`, factoring in both direct centrality and self-loop feedback paths).

### Strategic Substitutes & Free-Riding Thresholds (Bramoullé & Kranton 2007; Bramoullé, Kranton & D'Amours 2014)
When neighbors' effort lowers your marginal return (local public goods, open-source maintenance, vaccination, intelligence gathering), high connectivity encourages **free-riding**: players with many active neighbors contribute zero while peripheral or isolated nodes carry the load.
- **Lowest Eigenvalue Governance (`λ_min(G)`):** Because `λ_min(G) < 0` measures network bipartiteness / anti-coordination amplification, equilibrium uniqueness holds iff `δ · |λ_min(G)| < 1`. Beyond that threshold, equilibria multiply into fragmented **specialized patterns** (maximal independent sets of active contributors surrounded by free-riding neighborhoods).

| Property | Strategic Complements | Strategic Substitutes |
|---|---|---|
| **Behavioral Logic** | *"I act more when my neighbors act."* | *"I free-ride when my neighbors act."* |
| **Governing Spectral Quantity** | Largest eigenvalue `λ_max(G)` | Most negative eigenvalue `λ_min(G)` |
| **Effect of High Degree** | Drives highest equilibrium effort (hub catalyst) | Drives inaction / free-riding (degree threshold) |
| **Typical System Pathology** | Lock-in to inferior standard or runaway hype cascade | Chronic under-provision of local public goods |

---

## 6. Threshold Cascades, Influence Maximization, and Financial Contagion

### Linear Threshold Model (LTM) and Morris's Contagion Bound
In **Watts (2002)** and **Morris (2000)**, node `i` adopts a new behavior once at least fraction `q` of its neighbors adopt. **Morris (2000)** proved that on any infinite connected graph, the **contagion threshold** (maximum `q` permitting a finite seed set to convert the whole network) is **at most `1/2`**—and frequently lower (`1/4` on a 2D four-neighbor grid) whenever tight local clusters form **cohesive enclaves** (`(1 - q)`-cohesive sets) that shield incumbents from outside pressure.

### Independent Cascade Model (ICM) and Submodular Seeding
In the probabilistic **Independent Cascade Model**, an activated node `u` gets one chance to activate neighbor `v` with probability `p_{uv}`. **Kempe, Kleinberg, and Tardos (2003)** proved that expected cascade size `σ(S)` under both ICM and randomized LTM is **monotone and submodular** (diminishing marginal returns to extra seeds). Consequently, although exact Influence Maximization is **NP-hard**, simple **greedy hill-climbing** is guaranteed to achieve at least **`(1 - 1/e) ≈ 63.2%`** of the global optimum!

### Systemic Risk and Financial Contagion
In interbank and clearing networks (**Eisenberg & Noe 2001**; **Allen & Gale 2000**; **Acemoglu, Ozdaglar & Tahbaz-Salehi 2015**; **Glasserman & Young 2016**), shocks propagate across **three distinct channels** layered inside **multiplex networks**:
1. **Solvency (Counterparty) Contagion:** Travels *borrower → lender* along directed exposure edges when defaults wipe out creditor equity.
2. **Liquidity (Run / Hoarding) Contagion:** Travels *lender → borrower* when distressed creditors pull short-term funding lines, forcing solvent debtors into illiquidity.
3. **Common-Asset Fire Sales:** Travels *without any direct loan edge* through overlapping portfolios—forced liquidation depresses market prices, marking down every co-holder's balance sheet in a recursive death spiral.

**The Robust-Yet-Fragile Phase Transition (Acemoglu, Ozdaglar & Tahbaz-Salehi 2015):** Dense interconnection diversifies and absorbs *small* shocks—yet once shocks exceed a critical size threshold, that exact same dense connectivity acts as an amplification highway that drags the entire network into synchronized collapse.

---

## 7. Supply-Chain Bottlenecks and Algorithmic Network Governance

- **Strategic Bottlenecks in Supply Chains:** Physical supply networks are coupled strategic games, not passive pipes. Upstream suppliers often refuse to expand capacity rapidly during transient demand surges because they anticipate future layoff and idle-capex losses (**shadow of the future** from [Report F](./f-repeated-interaction-reputation-and-the-shadow-of-the-future.md))—imposing a structural ramping speed limit that cash alone cannot dissolve without long-term take-or-pay commitments or shared risk buffers.
- **Hub Amplification & Algorithmic Collectives:** In networked platforms populated by adaptive pricing or recommendation algorithms, central hubs act as synchronization focal points: changes to a single high-centrality agent's policy propagate across the entire graph. Governing multi-agent networks requires **external architectural controls** (audit ledgers, rate limits, congestion pricing, Sybil-resistant identity) rather than hoping local prompts prevent emergent collusion or cascades.

---

## 8. Failure Modes and Repair Table

| Failure Mode | Mechanism | Analytical Distortion | Canon Repair Move |
|---|---|---|---|
| **Braess Infrastructure Fallacy** | Assuming every added link, shortcut, or feature improves system throughput | Spending capital to make equilibrium latency strictly worse | Simulate equilibrium routing shifts before adding links; price marginal externalities (Pigouvian tolls) |
| **Degree-as-Influence Error** | Targeting highest-degree hubs blindly in every network intervention | Ignoring cluster cohesiveness, Katz–Bonacich feedback, or free-riding thresholds | Match target metric to game type (Key Player / submodular greedy for complements; edge bottlenecks for substitutes) |
| **PoA / PoS Conflation** | Treating a bad worst-case PoA as proof decentralization cannot work | Over-centralizing an architecture-responsive system with small PoS (`H_n`) | Compare PoA against PoS; where PoS is tiny, deploy a lightweight coordination seed or default |
| **Single-Layer Financial Blindness** | Modeling interbank risk using only direct loan edges | Missing fire-sale portfolio overlap and liquidity-hoarding runs | Audit all three channels (solvency, liquidity, common assets) as a **multiplex network** |
| **Linear-Latency Complacency** | Assuming `PoA ≤ 4/3` or `2.5` holds near hard capacity walls | Being blindsided when steep polynomial queuing delays blow PoA up (`Θ(d/ln d)` or `d^{Θ(d)}`) | Measure latency convexity near saturation; enforce admission control or congestion pricing before the knee of the curve |
| **Ignoring Spectral Thresholds** | Plugging Katz–Bonacich formulas where `δ · λ_max(G) ≥ 1` | Producing nonsensical negative or divergent equilibrium predictions | Verify `δ · λ_max(G) < 1` (complements) or `δ · abs(λ_min(G)) < 1` (substitutes) before inverting `(I - δG)` |

---

## 9. Operational Doctrine for Strategic Analysis

1. **Map Both Graph Edges and Externality Sign First:** Determine whether edges carry **congestion**, **strategic complements**, **strategic substitutes**, or **directed financial exposures**—never reuse one topological intuition across opposite signs.
2. **Test Every Capacity Addition for Braess Hazard:** Before adding a shortcut, fast lane, or parallel routing option to a decentralized system, verify that selfish diversion will not overload shared downstream bottlenecks.
3. **Use Pigouvian Marginal-Cost Pricing to Collapse PoA:** When congestion externalities drive inefficiency, charging users their marginal externality (`x_e · c'_e(x_e)`) aligns private optimization with the social optimum without dictating individual routes.
4. **Separate Small-Shock Buffering from Large-Shock Contagion:** Remember the **robust-yet-fragile** law—stress-test interconnected networks against *correlated tail shocks* and common-asset fire sales, not only isolated node failures.
5. **Leverage Submodular Seeding and Low-PoS Nudges:** When central command is infeasible, exploit low Price of Stability or greedy `(1 - 1/e)` seed selection to shift decentralized networks onto superior equilibria cheaply.

---

## 10. Assistant Imitation Patterns

### Pattern 1: Catching a Braess Paradox in Platform / Traffic Engineering
- **Naive:** *"Adding a zero-fee express lane connecting our two congested microservice queues will strictly reduce average customer wait time."*
- **Canon-Disciplined:** *"Check for **Braess's Paradox** before deploying that bridge. If requests or upstream routers selfishly pick the lowest-latency path (non-atomic or atomic congestion game), a zero-cost cross-link can pull traffic off fixed-latency fallback segments and double-load the two shared convex-latency bottlenecks—raising equilibrium latency for every request. Model the post-link equilibrium flow first; if congestion rises, deploy **marginal-cost load shedding / congestion pricing** instead of an unpriced shortcut."*

### Pattern 2: Auditing Common-Asset Contagion Beyond Direct Counterparties
- **Naive:** *"None of our portfolio firms borrow directly from the failing regional lender, so our network exposure to its collapse is zero."*
- **Canon-Disciplined:** *"Direct loan edges capture only **solvency contagion**. Audit the other two multiplex channels immediately: (1) **Liquidity contagion**—do any portfolio firms share credit lines or depositors with counterparties pulling liquidity? (2) **Common-asset fire sales**—does the failing lender hold the same illiquid commercial real estate or debt tranches as your firms, whose forced liquidation will mark down collateral values across the market with zero direct bilateral loans?"*

---

## 11. RAG-Ready Artifacts

### Network Externality & Cascade Diagnostic (`I-NET`)

| Field | Allowed Values / Format | Operational Purpose |
|---|---|---|
| `graph_architecture` | `undirected` \| `directed` \| `weighted` \| `multiplex` | Prevents single-layer modeling of multilayer risks |
| `interaction_class` | `congestion_potential` \| `complements` \| `substitutes` \| `cascade_contagion` | Selects exact governing math (`Φ`, `λ_max`, `λ_min`, thresholds) |
| `inefficiency_profile` | Estimated `PoA` vs. `PoS`, latency convexity `d`, Braess risk | Distinguishes pricing problems from coordination-seed problems |
| `spectral_or_threshold_gate` | `δ·λ_max < 1` \| `δ·abs(λ_min) < 1` \| `q vs. cohesive enclaves` | Prevents invalid equilibrium inversion and spots phase transitions |
| `contagion_channels` | `solvency` \| `liquidity` \| `fire_sale` \| `supply_bottleneck` | Ensures non-neighbor and reverse-direction risks are audited |
| `minimal_topological_lever` | `pigouvian_toll` \| `remove_braess_link` \| `seed_key_player` \| `circuit_breaker` | Translates graph diagnostics into targeted structural fixes |

### Network Topology Audit Checklist
1. Is the externality **congestive**, **complementary** (`λ_max`), or **substitutive** (`λ_min`)?
2. Could adding a new link or shortcut trigger **Braess's Paradox** by overloading shared segments?
3. Are latency curves **affine** (`PoA ≤ 4/3` or `2.5`) or **steeply convex** (`d^{Θ(d)}` risk near saturation)?
4. Is there a large **PoA vs. PoS gap** where a lightweight coordination nudge outperforms heavy central control?
5. Could **common-asset fire sales** or **multiplex interlayer links** propagate collapse across nodes with zero direct edges?

---

## 12. Boundary Discipline & Canon Continuity

| Concept | Report I Treatment | Deepened In |
|---|---|---|
| Evolutionary Clustering & Finite Moran Fixation | Cross-reference to `b/c > k` | **[Report H](./h-evolutionary-and-population-game-dynamics.md)** (Evolutionary and Population Game Dynamics) |
| Inverse Inference of Hidden Graphs ("Dark Hubs") & Failure Forensics | Topology-as-amplifier foundation | **[Report J](./j-strategic-failure-and-diagnostic-analysis.md)** (Strategic Failure and Diagnostic Analysis) |
| Digital-Twin Stress-Testing & Model Validation | Supply-chain & network simulation preview | **[Report K](./k-system-reconstruction-and-applied-strategic-method.md)** (System Reconstruction and Applied Strategic Method) |
| Institutional Ecosystems, Platform Lock-In & Succession | Network-effects foundation | **[Report L](./l-institutional-evolution-and-strategic-ecology.md)** (Institutional Evolution and Strategic Ecology) |

---

## 13. Source Conflict Map

- **Worst-Case PoA Bounds vs. Empirical Average Efficiency:** Algorithmic game theory characterizes sharp worst-case PoA bounds (`4/3`, `5/2`, `d^{Θ(d)}`); empirical traffic and internet studies often find real-world selfish routing sits far closer to optimal (`1.05–1.20`) except near saturation knees. **Canon Integration:** Treat PoA as a **stress-regime risk indicator**—benign under slack capacity, explosive near convex capacity walls.
- **Dense Interconnection as Risk-Sharing vs. Contagion Amplifier:** Early portfolio models emphasized diversification benefits of denser networks; post-2008 systemic-risk theory (Acemoglu et al. 2015) proved the **robust-yet-fragile** inversion for large shocks. **Canon Integration:** Never treat connectivity as unconditionally stabilizing; always specify shock-size regimes and install circuit breakers or capital buffers against tail contagion.

---

## 14. Doctrine Capsule

1. Unweighted congestion games are **exact potential games** (Rosenthal)—PNE always exists, yet selfish users ignore marginal congestion externalities.
2. In Pigou's network, decentralized routing raises total travel cost by `33.3%` (`PoA = 4/3`); in **Braess's Paradox**, adding a zero-cost shortcut slows *every* user (`1.5 → 2.0`).
3. Keep PoA bounds sharp: affine non-atomic = `4/3`; affine unweighted atomic = `5/2`; affine weighted atomic = `(3 + √5)/2 ≈ 2.618`; polynomial latencies explode (`Θ(d/ln d)` non-atomic, `d^{Θ(d)}` atomic).
4. **Roughgarden's Smoothness** proves key PoA bounds survive Mixed NE, Correlated Equilibrium, and decentralized no-regret learning—and **topology independence** shows pricing fixes congestion better than blind capacity additions.
5. In linear network complements, equilibrium effort follows **Katz–Bonacich centrality** (`δ · λ_max(G) < 1`); in substitutes, high-degree nodes free-ride and `λ_min(G)` governs fragmentation.
6. Local cohesive enclaves cap threshold contagion at `q ≤ 1/2` (Morris), while submodular **greedy seeding** guarantees `(1 - 1/e) ≈ 63.2%` of optimal cascade reach (Kempe–Kleinberg–Tardos).
7. Financial networks are **robust-yet-fragile** across three multiplex channels: **solvency**, **liquidity runs**, and **common-asset fire sales**.
8. Whenever **PoA is large while PoS is small** (`n` vs. `H_n ≈ ln n`), a weak coordinating seed achieves near-optimal efficiency cheaply.

---

## 15. What Report I Gives the Canon

Report I provides the **Topological & Externality Engine**: quantifying exactly how graph structure, congestion convexity, peer spillovers, and multiplex contagion degrade or stabilize decentralized systems. [Report J](./j-strategic-failure-and-diagnostic-analysis.md) closes Volume III by turning the entire canon backward into **forensic failure diagnosis**.

---

## Primary Anchor Bibliography

- Braess, D. (1968). "Über ein Paradoxon aus der Verkehrsplanung." *Unternehmensforschung*, 12, 258–268.
- Rosenthal, R. W. (1973). "A Class of Games Possessing Pure-Strategy Nash Equilibria." *International Journal of Game Theory*, 2(1), 65–67.
- Monderer, D., & Shapley, L. S. (1996). "Potential Games." *Games and Economic Behavior*, 14(1), 124–143.
- Koutsoupias, E., & Papadimitriou, C. (1999). "Worst-Case Equilibria." *Proceedings of STACS 1999*, LNCS 1563, 404–413.
- Morris, S. (2000). "Contagion." *Review of Economic Studies*, 67(1), 57–78.
- Allen, F., & Gale, D. (2000). "Financial Contagion." *Journal of Political Economy*, 108(1), 1–33.
- Eisenberg, L., & Noe, T. H. (2001). "Systemic Risk in Financial Systems." *Management Science*, 47(2), 236–249.
- Roughgarden, T., & Tardos, É. (2002). "How Bad Is Selfish Routing?" *Journal of the ACM*, 49(2), 236–259.
- Roughgarden, T. (2003). "The Price of Anarchy Is Independent of the Network Topology." *Journal of Computer and System Sciences*, 67(2), 341–364.
- Roughgarden, T. (2015). "Intrinsic Robustness of the Price of Anarchy." *Journal of the ACM*, 62(5), 1–42.
- Watts, D. J. (2002). "A Simple Model of Global Cascades on Random Networks." *PNAS*, 99(9), 5766–5771.
- Kempe, D., Kleinberg, J., & Tardos, É. (2003). "Maximizing the Spread of Influence through a Social Network." *Proceedings of KDD 2003*, 137–146.
- Christodoulou, G., & Koutsoupias, E. (2005). "The Price of Anarchy of Finite Congestion Games." *Proceedings of STOC 2005*, 67–73.
- Awerbuch, B., Azar, Y., & Epstein, A. (2005). "The Price of Routing Unsplittable Flow." *Proceedings of STOC 2005*, 57–66.
- Ballester, C., Calvó-Armengol, A., & Zenou, Y. (2006). "Who's Who in Networks. Wanted: The Key Player." *Econometrica*, 74(5), 1403–1417.
- Nisan, N., Roughgarden, T., Tardos, É., & Vazirani, V. V. (Eds.). (2007). *Algorithmic Game Theory*. Cambridge University Press.
- Anshelevich, E., Dasgupta, A., Kleinberg, J., Tardos, É., Wexler, T., & Roughgarden, T. (2008). "The Price of Stability for Network Design with Fair Cost Allocation." *SIAM Journal on Computing*, 38(4), 1602–1623.
- Jackson, M. O. (2008). *Social and Economic Networks*. Princeton University Press.
- Aland, S., Dumrauf, D., Gairing, M., Monien, B., & Schoppmann, F. (2011). "Exact Price of Anarchy for Polynomial Congestion Games." *SIAM Journal on Computing*, 40(5), 1211–1233.
- Bramoullé, Y., Kranton, R., & D'Amours, M. (2014). "Strategic Interaction and Networks." *American Economic Review*, 104(3), 898–930.
- Acemoglu, D., Ozdaglar, A., & Tahbaz-Salehi, A. (2015). "Systemic Risk and Stability in Financial Networks." *American Economic Review*, 105(2), 564–608.
- Glasserman, P., & Young, H. P. (2016). "Contagion in Financial Networks." *Journal of Economic Literature*, 54(3), 779–831.
