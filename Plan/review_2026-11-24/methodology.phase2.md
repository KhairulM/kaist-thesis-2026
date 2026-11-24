contract_role: methodology

## Dimension Scores

### D1: methodology_rigor
score: warn
trigger: "The design supports the claims only with qualifications the text does not fully state"

### D2: domain_accuracy
score: not_assessed

### D3: argumentative_coherence
score: warn
trigger: "Conclusions are supported but stated more strongly or more generally in summaries than in the result sections"

### D4: cross_disciplinary_relevance
score: not_assessed

### D5: writing_and_structure
score: not_assessed

### D6: venue_fit_and_contribution
score: not_assessed

## Review Body

Reviewed from the methodology-rigor lens of few-seed deep-RL evaluation. The experimental design is careful in several respects that are uncommon in this literature: comparisons are paired by seed, per-seed values are reported everywhere, an ablation separates the training rules from the estimator, the switch analysis accounts for episodes that end before the switch, and the basis data are checked against the evaluation evaders by file hash. The weaknesses concern how much three seeds and one attacker per pursuer can carry, and a confound in the RQ3 comparison.

### S1: Paired, per-seed reporting with a decision rule fixed in advance
**Evidence Anchor**: text: Section 4.1.4 "Comparisons are paired by seed"
Every comparison is paired and every table gives all three seeds. A reader can apply a different rule to the same numbers.

### S2: An ablation that separates rules from estimator
**Evidence Anchor**: text: Section 4.2.1 "Is the gain due to our rules or to the estimator?"
The plain pursuer, trained under the same rules for the same budget, answers the most obvious objection to a baseline trained under different rules.

### S3: Controls against survivorship and leakage
**Evidence Anchor**: text: Section 3.2.3 "as checked by file hash"
The failure-penalized capture time, the reported fraction of episodes still running at the switch, the hash check between basis data and evaluation evaders, and the horizon choice "by a rule fixed before the comparison" all guard against known biases.

### W1: The false-positive rate of the decision rule is not stated, and many comparisons use it
**Severity**: Major
**Evidence Anchor**: text: Section 4.1.4 "and all three seeds agree in sign"
**Confidence**: 4 — standard sign-test reasoning applied to the rule as written.
With three paired seeds and no true difference, all three differences share a sign with probability 1/4. The 0.05 magnitude requirement lowers this only when the seed-to-seed spread is small, and here it often is not: SDs reach 0.17 for strong-set J and 0.32 for own-rules exploitability. Chapter 4 applies the rule to more than twenty comparisons, so several "notable" verdicts could appear by chance. The rule also cannot separate a consistent small effect from noise, which is how live RLS ends up both "positive on every seed" and "inconclusive". Fix: state the rule's chance rate under a symmetric null, declare the primary comparisons (RQ1 post-switch capture, RQ2 own-rules exploitability, RQ3 post-switch J) separately from the secondary ones, and add seeds for the primary comparisons if compute allows. Episode-level confidence intervals should be reported too, because the claim that episode noise is small is asserted but not shown.

### W2: Own-rules exploitability rests on one attacker run per pursuer, and the text documents that such attackers can fail
**Severity**: Major
**Evidence Anchor**: text: Section 4.5.4 "A near-zero exploitability can also mean that the attacker failed to find a weakness"
**Confidence**: 4 — follows from the attacker protocol in Section 4.1.3 and the seed analysis in Section 4.5.4.
Each pursuer gets one attacker, trained once for 10^8 frames under a reward that differs between pursuer types. The thesis's own example shows the danger: the no-RLS-trained pursuers of seeds 100 and 200 hold their own-rules attackers to 0.002 and 0.004, yet crash in 97% and 86% of episodes against the single-rules attacker. Nothing shows that the RLS-trained pursuer's 0.050 is not the same kind of attacker failure. The single-rules attacker reached 0.929 and 0.952 on two of its seeds. Fix: train at least two attacker seeds per pursuer for the RQ2 comparison, report the maximum over all attackers evaluated as the tightest available lower bound, and consider one attacker trained on an outcome-aligned reward (rewarded for avoiding neutralization) for every pursuer, since that is the quantity exploitability is defined on.

### W3: The RQ3 arms differ in their co-evolved populations as well as in RLS
**Severity**: Major
**Evidence Anchor**: text: Section 4.4.1 "differ only in whether the readout adapted during training"
**Confidence**: 4 — from the self-play procedure in Section 3.3.2, where frozen pursuer opponents run the estimator in the arm's mode.
The procedures differ only in RLS mode, but by stage 25 the arms have trained against different evader populations, because evaders in each arm train against pursuers that behave differently. Section 4.4.3 recognizes this confound for the error comparison but not for the main RQ3 result. The +0.156 gain is therefore an effect of the whole training procedure, through whatever path, and three seeds of a high-variance co-evolution cannot rule out campaign divergence. Fix: say so in Section 4.4.1. Then add a cheap cross-check from existing policies: evaluate each arm's final pursuer against the other arm's evader populations, which the cross-campaign set already partly contains. If compute allows, add a control arm that injects input noise matched to the live-minus-frozen estimate difference, which tests the input-perturbation explanation of Section 4.5.3 directly.

### W4: The 0.05 margin is undefined for metrics measured in seconds
**Severity**: Minor
**Evidence Anchor**: table: Table 4.9 (tab:rq3), Verdict column, rows "Failure-pen. time (s)"
**Confidence**: 5 — the verdict labels in those rows differ from the rule.
The rule is stated for rates. Capture-time rows instead get ad hoc labels ("Lower on two seeds", "Lower on all seeds"). Either define a margin in seconds before looking at the data, or say that time metrics are reported descriptively.

### W5: Compute and availability details are missing
**Severity**: Minor
**Evidence Anchor**: text: Section 4.1.1 "TODO: GPU model and wall-clock time per campaign."
**Confidence**: 5 — direct inspection.
Report the hardware, wall-clock time per campaign and per attacker, and whether code, trained policies and evaluation evaders will be released.

### W6: Overlap between the basis data and the strong held-out set is checked only at checkpoint level
**Severity**: Minor
**Evidence Anchor**: text: Section 3.2.3 "16 learned evaders from two earlier self-play campaigns"
**Confidence**: 3 — inferred from the two descriptions of where the evaders come from.
The hash check rules out shared checkpoints, but the basis may have seen other checkpoints from the same campaigns that supplied strong-set evaders. State the overlap at campaign level. The RLS-trained pursuer does worse on the strong set, so any leakage would cut against the method, but the fact should be on record.

## Arithmetic Receipts

no_recomputable_statistics: The manuscript reports no test statistics, p values, degrees of freedom or bounded-scale means. I checked every table in Chapters 3 and 4 and recomputed the paired differences and means in Tables 4.3, 4.5, 4.6, 4.7 and 4.9 by hand outside the bounded procedures, and found them consistent to rounding.
