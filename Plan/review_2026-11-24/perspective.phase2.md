contract_role: perspective

## Dimension Scores

### D1: methodology_rigor
score: not_assessed

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: not_assessed

### D4: cross_disciplinary_relevance
score: warn
trigger: "Borrowed concepts are used correctly but their standard conditions or failure modes are not discussed"

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

Reviewed from the perspective of an adaptive-control and system-identification engineer working on counter-UAS interceptors. The adaptive-control background is framed correctly (MRAC versus STR, RLS as the identifier), and the link to Neural-Fly's split between a shared basis and an adapted readout is apt. The RLS equations, the delayed target and the trace cap are right. What a control reader will miss is any discussion of the conditions under which RLS actually adapts, and the operational meaning of the main metric.

### S1: Correct adaptive-control framing
**Evidence Anchor**: text: Section 2.1.3 "Recursive least squares is a standard way to update a linear model or readout efficiently as new data arrive"
The derivation from the weighted normal equations, the shared gain and covariance across the three output rows, and the delayed update using stored features are all correct and clearly explained.

### S2: Honest scope on hardware and noise
**Evidence Anchor**: text: Section 2.2.3 "no hardware-transfer claim is made here"
The thesis declines to claim noise robustness from earlier experiments and records a defect in its own earlier evaluation code. A practitioner can trust what is and is not claimed.

### W1: The RLS configuration makes adaptation nearly inactive, and the conditions for adaptation are not discussed
**Severity**: Major
**Evidence Anchor**: text: Section 3.2.4 "Together they make the adaptation conservative"
**Confidence**: 4 — standard RLS analysis with features bounded by tanh.
With P0 = δI and δ = 0.01, RLS with forgetting is equivalent to ridge regression pulled toward the initial readout with weight 1/δ = 100. The trace cap also stops the covariance from ever exceeding its starting size. A feature direction therefore needs on the order of a hundred well-excited samples before the readout moves halfway toward the data. Within a 2-second window that is 100 control steps, with strongly correlated windows, so the reported 7% drift is what the configuration implies. A control engineer would ask three things. What is the effective gain or time constant? Is the evader's motion persistently exciting within an episode? Was the tuning, done offline against a different pursuer, the right one for a pursuer that must react within about 2 seconds of a switch? As written, "online adaptation" sounds like tracking, while the configuration is close to a fixed readout with a small correction. Fix: report the effective time constant and excitation, and run an evaluation-only sweep of λ (for example 0.98, 0.995) and δ (0.1, 1) on the existing RLS-trained pursuers. That costs no training and directly tests whether faster adaptation helps or destabilizes the policy input.

### W2: The prediction error grows during self-play, and the thesis does not frame this as a known adaptive-estimation failure
**Severity**: Minor
**Evidence Anchor**: figure: Figure 4.5 (fig:pred-error), running prediction error per pursuer stage
**Confidence**: 3 — interpretation from estimation practice.
A fixed basis with a slowly adapted readout facing a drifting, adversarial data distribution is a classic case of model mismatch, which a readout cannot correct. The thesis explains this informally, but naming it as model mismatch, and keeping its effect on input quality separate from its effect on the policy, would help readers from estimation and control. The finding that the arm with the worse estimate performs better is the most interesting result for that audience and deserves a sentence on what it implies: the policy is not using the estimate the way a model-based controller would.

### W3: The meaning of neutralization for a counter-UAS operator is not stated
**Severity**: Minor
**Evidence Anchor**: text: Section 2.3.2 "the \emph{neutralization rate} $J$ is the fraction that end"
**Confidence**: 3 — operational reading of the metric.
J counts an evader that leaves the arena as neutralized. For an interceptor defending a site, a target leaving the protected volume may be success (area denial) or failure (it reached its objective), depending on the mission. Readers from the application side need one sentence saying which reading the arena represents. Capture rate, which the thesis reports alongside J, is the unambiguous one for them.

### W4: Luring into the floor is a safety issue for the motivating application
**Severity**: Minor
**Evidence Anchor**: text: Section 4.5.2 "A pursuer that commits harder to its predicted intercept may be easier to draw into the floor."
**Confidence**: 3 — application judgement.
The introduction motivates interceptors for urban areas, where collateral damage rules out destructive countermeasures. A pursuer that a learned attacker can drive into the ground in 67% of episodes is a hazard in exactly that setting. Chapter 5 lists the weakness among things to test, but the practical implication, plus an obvious mitigation (a floor-aware constraint or safety filter on the CTBR command), should be stated.

### Suggested references

~~~yaml suggested-references
[]
~~~
