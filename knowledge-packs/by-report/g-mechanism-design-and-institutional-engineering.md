---
type: Reference
title: "G. Mechanism Design and Institutional Engineering — Designing Rules So Incentives Produce Desired Outcomes"
description: "Inverts game theory into institutional engineering via the Revelation Principle, Myerson's Lemma, impossibility boundaries, VCG caveats, optimal auctions, stable matching, Wilson robustness, braiding, and Sybil resistance."
tags:
  - game-theory
  - strategic-systems
  - mechanism-design
  - auctions
  - matching-markets
  - institutional-engineering
  - g-mec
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
  - id: zenodo-canon
    resource: "https://doi.org/10.5281/zenodo.21039265"
    title: "Stunspot's Guide to Game Theory (Zenodo archive)"
    author: "human:stunspot"
  - id: primary-anchor-bibliography
    resource: "Curated Primary Anchor Bibliography in Report G (24 canonical works)"
    title: "Primary Anchor Bibliography"
x-cd-canon: "Stunspot's Guide to Game Theory"
x-cd-canon-version: "1.2"
x-cd-report-code: "G"
x-cd-artifact-id: "G-MEC"
x-cd-volume: "Volume 2. D-G — Major Operating Domains"
x-cd-tier: "Tier 2"
---

# G. Mechanism Design and Institutional Engineering — Designing Rules So Incentives Produce Desired Outcomes

## 1. Abstract

Report G closes **Volume II** by inverting game theory from passive analysis into active **institutional engineering** ("reverse game theory"). Instead of taking rules as given and asking what equilibrium emerges, mechanism design starts from a target social choice function and constructs message spaces, allocation rules, transfers, matching protocols, audits, defaults, and braided governance so that self-interested agents with private information produce the target outcome in equilibrium. Covering the Revelation Principle, Myerson's Lemma, DSIC vs. BIC and the Wilson Doctrine, VCG (including its real-world failure modes), Gibbard–Satterthwaite and Myerson–Satterthwaite boundaries, Revenue Equivalence and optimal reserve pricing, Gale–Shapley Deferred Acceptance and Roth's impossibility, adverse selection vs. moral hazard, scaffolding/braiding, Sybil resistance, and administrative burdens, Report G equips models with the `G-MEC` Mechanism Design Specification Sheet.

---

## 2. Inherited Foundations

- **From Reports A & C (`A-ONT`, `C-REP`):** Strategic primitives, Nash traps, and elevating institutions out of payoff constants into explicit rules and players.
- **From [Report B](./b-equilibrium-and-information.md) (`B-EPI`):** Incomplete-information types, Bayesian Nash Equilibrium, single-crossing, signaling, and screening.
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
| Spontaneous Order Without a Central Designer | Top-down engineered contrast | **[Report H](./h-evolutionary-and-population-game-dynamics.md)** (Evolutionary and Population Game Dynamics) |
| Congestion Pricing, Price of Anarchy & Network Externalities | Allocation & matching toolkit | **[Report I](./i-networked-games-externalities-and-systemic-inefficiency.md)** (Networked Games, Externalities, and Systemic Inefficiency) |
| Diagnosing Workflow Mismatch & Metric Corruption | Pre-flight failure audit | **[Report J](./j-strategic-failure-and-diagnostic-analysis.md)** (Strategic Failure and Diagnostic Analysis) |
| Institutional Drift, Layering & Long-Run Ecological Fitness | Static mechanism architecture | **[Report L](./l-institutional-evolution-and-strategic-ecology.md)** (Institutional Evolution and Strategic Ecology) |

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
