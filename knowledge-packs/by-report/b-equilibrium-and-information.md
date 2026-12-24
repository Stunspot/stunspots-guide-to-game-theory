---
type: Reference
title: "B. Equilibrium and Information — Stability, Beliefs, and Strategic Knowledge Systems"
description: "Couples equilibrium and information across belief hierarchies, common knowledge fragility, Aumann's Agreement Theorem, CKR vs. Nash, Bayesian games, signaling, screening, off-path refinements, and Global Games."
tags:
  - game-theory
  - strategic-systems
  - epistemology
  - information-asymmetry
  - signaling
  - bayesian-games
  - b-epi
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
  - id: zenodo-canon
    resource: "https://doi.org/10.5281/zenodo.21039265"
    title: "Stunspot's Guide to Game Theory (Zenodo archive)"
    author: "human:stunspot"
  - id: primary-anchor-bibliography
    resource: "Curated Primary Anchor Bibliography in Report B (18 canonical works)"
    title: "Primary Anchor Bibliography"
x-cd-canon: "Stunspot's Guide to Game Theory"
x-cd-canon-version: "1.2"
x-cd-report-code: "B"
x-cd-artifact-id: "B-EPI"
x-cd-volume: "Volume 1. A-C — Foundations of Strategic Reality"
x-cd-tier: "Tier 1"
---

# B. Equilibrium and Information — Stability, Beliefs, and Strategic Knowledge Systems

## 1. Abstract

Report B deepens the foundational ontology of [Report A](./a-the-geometry-of-strategic-conflict.md) by treating **equilibrium and information as one coupled system**. In transparent, complete-information environments, equilibrium is a clean fixed point; in real strategic life, stability depends on what players observe, what they infer about hidden types, how deeply their belief hierarchies synchronize, and how off-path surprises are interpreted. Covering information partitions, higher-order beliefs, Aumann's Agreement Theorem, the Electronic Mail Game, Harsanyi's Bayesian transformation, Perfect Bayesian and Sequential Equilibria, signaling, screening, the Intuitive Criterion, Global Games, and epistemic foundations, Report B equips models with the `B-EPI` Information & Belief Regime Tag.

---

## 2. Inherited Foundations

From **[Report A](./a-the-geometry-of-strategic-conflict.md) (`A-ONT`)**, this report inherits players, actions vs. complete contingent strategies, cardinal vNM utility, best-response correspondences, and Nash equilibrium as a candidate rest-state of mutual strategic fit.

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
| Drawing Trees, Information Sets & Type Spaces | Conceptual definitions | **[Report C](./c-strategic-representation-and-formalization.md)** (Strategic Representation and Formalization) |
| Subgame Perfection, Credibility & Reputation Loops | Solution-concept hierarchy | **[Report D](./d-sequential-strategy-and-dynamic-commitment.md)** (Sequential Strategy) & **[Report F](./f-repeated-interaction-reputation-and-the-shadow-of-the-future.md)** (Repeated Interaction) |
| Auction Design, Screening Menus & Wilson Doctrine | IPV First-Price & Rothschild–Stiglitz anchors | **[Report G](./g-mechanism-design-and-institutional-engineering.md)** (Mechanism Design and Institutional Engineering) |
| Learning Dynamics Replacing Hyper-Rational Epistemics | Computational complexity critique | **[Report H](./h-evolutionary-and-population-game-dynamics.md)** (Evolutionary and Population Game Dynamics) |
| Contaminated Telemetry & Diagnostic Inversion | Signal noise vs. equilibrium inference | **[Report J](./j-strategic-failure-and-diagnostic-analysis.md)** (Strategic Failure and Diagnostic Analysis) |

---

## 14. Source Conflict Map

- **Equilibrium Refinement Program vs. Empirical Belief Measurement:** Classical theorists refined PBE through Sequential, Intuitive, D1, and Divinity criteria to prune multiplicity; critics note that refinements can yield conflicting predictions across slight game perturbations. **Canon Integration:** Use Sequential Equilibrium and the Intuitive Criterion to kill obviously absurd off-path threats, then resolve remaining multiplicity via empirical belief data, focal points, or institutional rules ([Report K](./k-system-reconstruction-and-applied-strategic-method.md)).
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

Report B builds the **Epistemic Engine** of the canon: distinguishing complete from incomplete information, common knowledge from finite mutual knowledge, signaling from screening, and credible off-path beliefs from arbitrary bluffs. [Report C](./c-strategic-representation-and-formalization.md) now turns these primitives into disciplined formal modeling craft.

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
