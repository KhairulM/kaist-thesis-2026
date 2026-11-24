contract_role: da

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: block
trigger: "A headline claim depends on an interpretation that conflicts with the paper's own definitions or with other results it reports"
block_class: repairable

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

**Strongest counter-argument.** By the thesis's own definition in Section 2.3.2, exploitability is a property of the pursuer: 1 − J against a trained attacker, explicitly not a payoff difference, and any attacker gives a lower bound. The tightest bound available is therefore the maximum over the attackers evaluated, and the thesis evaluates two attackers per pursuer under identical evaluation endings. Taking that maximum from Table 4.6 gives the RLS-trained pursuer 0.929, 0.952 and 0.326 (mean 0.736), AMSPBH 0.631, 0.706 and 0.576 (mean 0.638), and the plain pursuer 0.501, 0.624 and 0.473 (mean 0.533). Under the thesis's own decision rule, RLS-trained minus AMSPBH is +0.298, +0.246 and −0.250. That is inconclusive, and the RLS-trained pursuer is more exploitable on two of three seeds. The headline "harder to exploit" appears only when the attacker is restricted to one trained under the pursuer's own rules, and under those rules luring is worth nothing to the attacker by design (Section 3.1.4). That attacker cannot be rewarded for finding the RLS-trained pursuer's main weakness, yet the metric would count it if found. Section 4.3.1 recasts the comparison as distance from a best response "in its own game". But a best response to the reward of that game is not a best response to the outcome metric being reported, and the thesis rejects payoff-based exploitability elsewhere. The more economical reading of the data: the estimator makes the pursuer more aggressive and easier to lure, and no less exploitable under the strongest attacker found.

**Alternative explanations the thesis does not test.** (1) For RQ1 and RQ3, the useful ingredient may be acceleration information as such, not a learned opponent model. Section 3.2.1 reports that a plain finite difference matched the learned estimate without noise in earlier experiments, but no finite-difference pursuer was trained under the final protocol. (2) For RQ3, the two arms co-evolved different evader populations, so the +0.156 may partly reflect campaign divergence rather than anything about RLS. (3) The RQ1 capture gain and the luring weakness may have one common cause, aggressive closing, which Section 4.5.2 hints at but does not connect to the RQ1 result.

**Missing stakeholder perspectives.** Operators and bystanders in the urban settings that motivate the thesis. A pursuer that is easily driven into the ground matters to them more than any J difference.

**Observations (non-defects).** The thesis reports nearly all of the numbers used in this challenge, which is to its credit. The challenge concerns how they are framed, not whether they are hidden. Minor: the thesis statement highlights that live RLS is "positive on every seed" while its own rule calls the difference inconclusive. That is selective use of sign consistency.

#### CRITICAL

| # | Issue | Dimension | Evidence Anchor | Confidence |
|---|---|---|---|---|
| C1 | The "harder to exploit" claim rests on attackers whose training reward cannot target luring. Taking the maximum over the two evaluated attackers, which the thesis's own lower-bound definition licenses, leaves RQ2 inconclusive, with the RLS-trained pursuer more exploitable than AMSPBH and plain on two of three seeds. Fix: report the maximum-over-attackers bound as the primary exploitability result, keep the own-rules comparison as a secondary one, and restate the thesis statement and contribution 1 accordingly. No new training is needed. | D3 | text: Section 1.3 "It is also harder to exploit for attackers trained under its own rules." | 4 — recomputed from Table 4.6 using the definition in Section 2.3.2 |

#### MAJOR

| # | Issue | Dimension | Evidence Anchor | Confidence |
|---|---|---|---|---|
| M1 | "Practically no loss of generalization" contradicts the thesis's own rule that an inconclusive difference is not evidence of equality. G1 is inconclusive by that rule, and the only common test, the strong set, drops by 0.103 with one seed far below. Restate as "an inconclusive difference, with a loss on the strong held-out set". | D3 | text: Section 4.1.4 "which is not evidence that the two pursuers are equal" | 5 — direct comparison of the statement with the stated rule |
| M2 | The thesis credits the learned estimator, but its own earlier evidence says a finite difference of velocity was as good without noise. Without a finite-difference pursuer under the final protocol, "learned opponent model" is not separated from "acceleration input". Add that arm, or reword the claim to acceleration information. | D3 | text: Section 3.2.1 "Without sensor noise it matched a finite difference of the evader's velocity" | 4 — follows from the design-motivation paragraph |
| M3 | The thesis statement leads with evaders that switch strategy, but the gain is larger without a switch (+0.153 vs +0.118). The evidence shows a stronger pursuer against these two evaders, not one suited to switching. Reframe the statement and RQ1 around capture of learned evaders, with switching as one condition. | D3 | text: Section 1.3 "captures learned evaders that switch strategy mid-episode more often than a pursuer trained with Roncero et al.'s population protocol" | 4 — compares Section 1.3 with the qualification in Section 4.2.1 |
| M4 | Crediting "the estimator with RLS" implies adaptation as the mechanism. Yet freezing RLS at deployment costs 0.009, the RLS arm's estimate is less accurate (0.53 vs 0.38 m/s), and the thesis leaves the mechanism open. Say "training with an RLS-adapted readout" and state that the benefit does not come through estimate accuracy. | D3 | text: Section 5.1 "Most of the benefits come from the estimator with RLS" | 4 — from Tables 4.9 and 4.10 and Section 4.4.3 |
