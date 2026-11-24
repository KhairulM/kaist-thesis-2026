# Editorial Decision Package

## Calibration Resolution

`calibration_status: NOT_CALIBRATED`

## Sprint-Contract Audit

Contract `reviewer/reviewer_full/v2`, panel_size 5, five usable cards (all passed check_phase_conformance). All five cards disclose `criteria_binding_unavailable`, and no venue-alignment claim is made.

Step 1, role-scoped matrix (worst assessed eligible score): D1 = warn (methodology). D2 = warn (domain). D3 = block, from methodology warn and da block (repairable). D4 = warn (perspective). D5 = block (eic). D6 = warn (eic).

Step 2, conditions:
- F1 is false (no fatal block).
- F2 is true (D3 has a block from the da seat).
- F3 is true: D1, D2 and D6 have their single owner at warn, and in D3 both assessed seats are at warn or worse.
- F4 is false (D4 is warn).
- F5 is true.
- F0 is false.

Step 3: the highest-severity fired condition is F2 (severity 90), so the action is major revision.

dimension_verdicts: [D1=warn, D2=warn, D3=block, D4=warn, D5=block, D6=warn]
fired_conditions: [F2, F3, F5]
da_critical_adjudications: [C1=VALIDATED]
editorial_decision=major_revision

## Part 1: Editorial Decision Letter

Dear Author,

Thank you for submitting the draft thesis "Beyond Hard Opponents: Adaptable Learned Opponent Models and Population-Based Training for Agile Quadrotor Pursuit-Evasion". Five role-separated seats reviewed it: Journal-Fit (committee examiner), Methodology, Domain, Perspective and Devil's Advocate. A supplementary sixth seat, modeled on Prof. Dong-Hwan Lee's research background, reported separately and does not count toward this decision. Provenance is reported below and is not reduced to a claim of independence.

### Decision: Major Revision

### Consensus Analysis

#### Points of Agreement (Consensus)
- **[CONSENSUS-3] The exploitability result is framed more strongly than the attacker evidence supports.** Raised by DA C1, R1 W2 and EIC W3. Each seat raises it from a different angle: the thesis's own lower-bound definition, the reliability of a single attacker run, and how Chapter 1 presents the claim. The supplementary seat makes the same point formally (L1).
- **[CONSENSUS-3] The title, thesis statement and contribution 1 credit online adaptation more than Chapter 4 does.** Raised by EIC W2, DA M4 and R3 W1. The deployment effect is 0.009, the estimate degrades during self-play, and the benefit is tied to training with RLS through a mechanism the thesis leaves open.
- **Corroborated (two seats): the 3-seed decision rule is applied more confidently in the summaries than its chance behaviour warrants.** Raised by R1 W1 and DA M1, the latter on "practically no loss of generalization".
- **Corroborated (two seats): the RQ3 arms differ in their co-evolved populations as well as in RLS mode.** Raised by R1 W3 and the DA's second alternative explanation.
- **Single seat: the document is unfinished.** Raised by EIC W1: template abstracts, a working title, eleven placeholder figures and two TODOs.
- **Single seat: the general literature behind both gap claims is missing.** Raised by R2 W1 and W2: adversarial policies and approximate best responses, opponent modeling and online adaptation in RL, and an Opponent Modeling subsection with no citations.

#### Points of Disagreement
- **How severe is the exploitability problem?** R1 rates it Major and asks for more attacker seeds. The DA rates it Critical, because the reported framing conflicts with the thesis's own definition.
  - **Editor's Resolution:** C1 is VALIDATED. The recomputation from Table 4.6 is correct, and the Section 2.3.2 definition does license taking the maximum over attackers. The flaw is repairable without new training, by reporting that bound and restating the claim. R1's extra attacker seeds become a suggested revision that strengthens the result.
- **What does it mean that the RLS arm has the worse estimate but performs better?** R3 (W2) reads it as an interesting finding about how the policy uses its input. The DA (M4) reads it as evidence against crediting adaptation.
  - **Editor's Resolution:** both readings stand and point to the same revision: describe the benefit as an effect of training with an RLS-adapted readout, and state that it does not come through estimate accuracy.

### Decision Rationale
The panel agrees that the thesis contains substantial, carefully reported experimental work. It has paired per-seed comparisons, an ablation that separates the training rules from the estimator, a measurement of exploitability that the closest prior work lacks, and an unusual willingness to report evidence against its own claims. None of the seats found a fatal flaw, and the data in Chapter 4 support a defensible thesis.

The decision follows mechanically from the contract. The Devil's Advocate's block on argumentative coherence (D3) fires F2, and four mandatory dimensions at warn or worse also fire F3. The substance behind the block is that two of the thesis statement's three claims are stated more strongly than the thesis's own definitions and decision rule allow. "Harder to exploit" holds only for the weaker of the two attackers each pursuer faced. "Practically no loss of generalization" is a difference the rule itself calls inconclusive. The third claim, the capture gain, holds, but it is framed around switching although it is not switch-specific. Separately, the document cannot be examined as submitted: the abstracts, the title and the method figures are missing.

Most of the required work is rewriting with data the thesis already has. The evaluation-only RLS sweep and the extra attacker seeds would strengthen the thesis but are not required for it to stand.

### Blocking Issues (0–3, immutable source order)

| Transport ref | Blocking issue | Source reviewer(s) | Evidence anchor | Resolving roadmap item |
|---|---|---|---|---|
| R1 | Unfinished document: template abstracts, working title, eleven placeholder figures, TODOs | EIC | text: Section 3.2 "Figure 3.2 placeholder: pursuer architecture" | REV-3 |
| R2 | Title and contribution 1 overstate online adaptation | EIC, DA, R3 | text: Section 1.4 "can improve a pursuer's performance against opponents that change strategy" | REV-2 |
| R3 | The RQ2 "harder to exploit" claim conflicts with the thesis's own lower-bound definition | DA, R1, EIC | text: Section 1.3 "It is also harder to exploit for attackers trained under its own rules." | REV-1 |

---

## Part 2: Revision Roadmap

### Required Revisions (Must Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Report the maximum over attackers as the primary exploitability bound, keep the own-rules comparison as secondary, and restate RQ2, the thesis statement and contribution 1 | — | critical | text: Section 1.3 "It is also harder to exploit for attackers trained under its own rules." | 4 — recomputed from Table 4.6 | DA, R1, EIC | must_fix | Sections 1.3, 1.4, 2.3.2, 4.3.1, 5.1, 5.2 | claim_rescope: RQ2 |
| R2 | Reframe the title, thesis statement and contribution 1 around training with an RLS-adapted readout. Restate "practically no loss" as inconclusive with a strong-set loss, and frame RQ1 around capture of learned evaders | — | major | text: Section 1.4 "can improve a pursuer's performance against opponents that change strategy" | 4 — claims compared with Section 4.2.1, Table 4.9 and Section 4.4.3 | EIC, DA, R3 | must_fix | Title, Sections 1.3, 1.4, 5.1, 5.2 | claim_rescope: thesis statement |
| R3 | Finish the document: both abstracts, the final title, the eleven figures (method figures first) and the TODOs | — | major | text: Section 3.2 "Figure 3.2 placeholder: pursuer architecture" | 5 — direct inspection | EIC | must_fix | main.tex front matter, Chapters 2–3 figures | completeness: examinable document |
| R4 | State the decision rule's chance rate, separate primary from secondary comparisons, add episode-level intervals, and define a rule for time metrics | — | major | text: Section 4.1.4 "and all three seeds agree in sign" | 4 — sign-test reasoning | R1 | must_fix | Section 4.1.4, Tables 4.3–4.9 | reporting: statistics |
| R5 | Cite the literature on adversarial policies and approximate exploitability, cite the Opponent Modeling subsection, and add online adaptation in RL (including RMA) | — | major | absence: Section 2.3.4 Opponent Modeling — expected citations for the opponent-modeling concepts it defines; checked every sentence of the subsection for a cite command and found none | 5 — direct inspection | R2 | must_fix | Sections 2.3.2, 2.3.4, 2.5.5 | literature: gap claims |
| R6 | State that the RQ3 arms differ in their co-evolved populations, and explain the RLS configuration as a strongly regularized update with its effective time constant | — | major | text: Section 4.4.1 "differ only in whether the readout adapted during training" | 4 — from Section 3.3.2 and the RLS analysis | R1, R3 | must_fix | Sections 3.2.4, 4.4.1, 4.5.3 | interpretation: RQ3 |

### Suggested Revisions (Should Fix)

| Transport ref | Revision Item | Sub-Claim(s) | Severity | Evidence Anchor | Confidence | Source | Obligation class | Cost scope | Bounded consequence |
|---|---|---|---|---|---|---|---|---|---|
| S1 | Run an evaluation-only sweep of RLS λ and δ on the existing RLS-trained pursuers | — | major | text: Section 3.2.4 "Together they make the adaptation conservative" | 4 — RLS analysis | R3 | should_fix | evaluation runs only | evidence: RQ3 deployment |
| S2 | Train at least two attacker seeds per pursuer, and optionally an attacker on an outcome-based reward | — | major | text: Section 4.5.4 "A near-zero exploitability can also mean that the attacker failed to find a weakness" | 4 — attacker protocol | R1 | should_fix | attacker training | evidence: RQ2 |
| S3 | Add a finite-difference acceleration pursuer arm, or reword the claim to "acceleration information" | — | major | text: Section 3.2.1 "Without sensor noise it matched a finite difference of the evader's velocity" | 4 — design-motivation paragraph | DA | consider | one training arm, or wording | claim_rescope: learned estimator |
| S4 | Evaluate each RQ3 arm's pursuer against the other arm's evader populations | — | minor | text: Section 4.4.3 "The RLS-trained campaigns' error is higher on average, though not on every seed." | 3 — existing policies | R1 | should_fix | evaluation runs only | evidence: RQ3 confound |
| S5 | State that the baseline follows Roncero et al. arXiv v3 and what v4 changes | — | minor | text: Section 4.1.2 "with their reward and episode endings, their sampler and their training budget" | 5 — version comparison | R2 | should_fix | Section 4.1.2 | disclosure |
| S6 | Smaller fixes: CTBR transfer wording, a flatness citation, the operational meaning of neutralization, the safety implication of luring, framing the estimator error as model mismatch, compute details, campaign-level basis overlap, and trimming Chapter 2 | — | minor | text: Section 3.1.2 "CTBR is the interface that gives learned quadrotor policies both agility and reliable transfer to hardware" | 3–5 — per finding | R2, R3, R1, EIC | consider | local wording | clarity |

### Source-Traceability Checklist
- [ ] R1 — obligation `must_fix`: maximum-over-attackers bound and RQ2 restatement (DA C1, R1 W2, EIC W3)
- [ ] R2 — obligation `must_fix`: reframe the title, statement and contribution 1 (EIC W2, DA M1, M3, M4)
- [ ] R3 — obligation `must_fix`: finish the abstracts, title, figures and TODOs (EIC W1)
- [ ] R4 — obligation `must_fix`: decision-rule reporting (R1 W1, W4)
- [ ] R5 — obligation `must_fix`: literature for both gap claims (R2 W1, W2)
- [ ] R6 — obligation `must_fix`: RQ3 confound and RLS configuration (R1 W3, R3 W1)
- [ ] S1 — obligation `should_fix`: evaluation-only RLS sweep (R3 W1)
- [ ] S2 — obligation `should_fix`: attacker seeds (R1 W2)
- [ ] S3 — obligation `consider`: finite-difference arm or rewording (DA M2)
- [ ] S4 — obligation `should_fix`: cross-population evaluation (R1 W3)
- [ ] S5 — obligation `should_fix`: Roncero v3 disclosure (R2 W3)
- [ ] S6 — obligation `consider`: smaller fixes (R2 W4–W5, R3 W2–W4, R1 W5–W6, EIC W4)

### Response Letter Template
Respond to every item with the R→A→C format in `templates/revision_response_template.md`.

---

## Part 3: Reviewer Report Summary (Appendix)

### Journal-Fit Review Report Summary
- D5 block, D6 warn | Confidence 3–5
- Key point: the thesis is substantial and coherent but unfinished, and its title and contribution 1 overstate online adaptation.

### Reviewer 1 (Methodology) Summary
- D1 warn, D3 warn | Confidence 3–5
- Key point: the design is careful, but the 3-seed rule's chance rate, the single attacker per pursuer and the RQ3 population confound limit the claims.

### Reviewer 2 (Domain) Summary
- D2 warn | Confidence 3–5
- Key point: the drone literature is represented accurately, but the general literature on attacking frozen policies and on opponent adaptation is missing.

### Reviewer 3 (Perspective) Summary
- D4 warn | Confidence 3–4
- Key point: the RLS settings make adaptation nearly inactive, and the conditions for adaptation and the operational meaning of the metrics need stating.

### Devil's Advocate Summary
- Recommendation: N/A — findings only
- Key challenge: taking the maximum over the attackers the thesis already evaluated, the RLS-trained pursuer is not less exploitable than AMSPBH (C1, validated).

### Supplementary Seat (outside the contract, based on Prof. Dong-Hwan Lee's background)
- Not counted in the decision.
- Key points: define the outcome game and its tightest bound (L1), state the RLS-as-ridge equivalence (L2), note that treating the pursuer's own crash as a truncation changes its objective (L3), say the critic does not see the RLS state (L4), soften the Hedge retention claim (L5), and fix overloaded notation (L6).

## Review Panel Provenance

`review-panel-provenance/1.0` (replay-validated). Roles were separated, but contexts were not fresh: all seats ran inline in one session. Seats were not blind to peer outputs, and all used one model family (claude-opus, anthropic), with no human reviewer. Correlated-error disclosure: all model-executed review seats used one model family, and role separation does not remove correlated-error risk. Phase 1 commitments were not written blind to the manuscript, because the session had already read it. The reviewing model also helped draft these chapters earlier in the session, which further limits independence.

## Attachment: Suggested-Reference Check (advisory, #1001)

Suggested-reference check (script output, not a reviewer finding; #1001)
Seats read: R2, R3 (complete).

| Seat | # | Reference | Result |
|---|---|---|---|
| R2 | 1 | Gleave, A. et al. (2020) "Adversarial Policies: Attacking Deep Reinforcement Learning" arXiv:1905.10615 | Found in an index |
| R2 | 2 | Wang, T. T. et al. (2023) "Adversarial Policies Beat Superhuman Go AIs" | Found in an index |
| R2 | 3 | Timbers, F. et al. (2022) "Approximate Exploitability: Learning a Best Response" | Found in an index |
| R2 | 4 | He, H. et al. (2016) "Opponent Modeling in Deep Reinforcement Learning" | Found in an index |
| R2 | 5 | Albrecht, S. V. et al. (2018) "Autonomous agents modelling other agents: A comprehensive survey and open problems" doi:10.1016/j.artint.2018.01.002 | Found in an index |
| R2 | 6 | Foerster, J. et al. (2018) "Learning with Opponent-Learning Awareness" arXiv:1709.04326 | Found in an index |
| R2 | 7 | Kumar, A. et al. (2021) "RMA: Rapid Motor Adaptation for Legged Robots" arXiv:2107.04034 | Found in an index |

"Found" means an index holds a record with this DOI or arXiv ID and title, or with this title. It does not show that the work supports the recommendation, or that the authors and year are right.

## Attachment: Reviewer Claim Check (advisory, #1002)

## Attachment: Reviewer Claim Check (advisory, #1002)

The judge answered 24 of 24 findings from 5 reviewers: it marked 1 as contradicted, and 6 cannot be checked from the manuscript alone.

The judge marked these findings as contradicted by the manuscript. The script checked only the words of each quote: that they occur in the manuscript, or, for words the finding quotes, that they do not. The judge gave the locations, and the script did not check them. Read each quote to decide:
- Reviewer 2 · W2: The Opponent Modeling subsection cites nothing, and online adaptation in RL is not reviewed
  > “while AGen and Cheng et al.\\ show learned-basis prediction with online linear adaptation for non-adversarial agents. Neural-Fly and ESN-OA establish related feature-plus-adaptation patterns for physical dynamics.” (Section 2.5.5 Comparison and Research Gap, second-gap paragraph)

The author decides what to do with each row. This check does not change the decision, the consensus counts, or the Revision Roadmap. The judge is the session model; as this judge, the #1002 contrast test passed Claude Opus 5.5 and Claude Fable 5.1 (gpt-6-astra and Gemini 4 Argon passed it in part one, through other transports); other models are untested.

## Attachment: Acronym Check (advisory, #849)

### Acronym check (advisory; no reply needed)
Coverage: body (partial)
Not in this input: English abstract, Chinese abstract.
Not checked:
- Body, line 83: CTBR (the initials before its parentheses do not spell it)
- Body, line 83: RL (the initials before its parentheses do not spell it)
- Body, line 127: PID (the initials before its parentheses do not spell it)
- Body, line 149: MRAC (the initials before its parentheses do not spell it)
- Body, line 149: STR (the initials before its parentheses do not spell it)
- Body, line 360: PSRO (the initials before its parentheses do not spell it)
- Body, line 364: PFSP (the initials before its parentheses do not spell it)
- Body, line 618: HIL (the initials before its parentheses do not spell it)
- Body, line 1043: RQ1 (the initials before its parentheses do not spell it)
- Body, line 1043: RQ2 (the initials before its parentheses do not spell it)
- Body, line 1043: RQ3 (the initials before its parentheses do not spell it)

| Scope | Line | Rule | Acronym | Uses |
|---|---|---|---|---|
| Body | 16 | Not defined | GPU | 2 |
| Body | 24 | Not defined | AMSPBH | 119 |
| Body | 28 | Not defined | OPEN | 5 |
| Body | 34 | Defined after first use | PPO | 12 |
| Body | 38 | Defined again | RLS | 202 |
| Body | 83 | Defined again | RLS | 202 |
| Body | 135 | Not defined | PX4 | 1 |
| Body | 240 | Not defined | CLIP | 1 |
| Body | 314 | Not defined | BR | 1 |
| Body | 477 | Not defined | LiDAR | 1 |
| Body | 477 | Not defined | MBZIRC | 1 |
| Body | 494 | Not defined | RGB | 1 |
| Body | 495 | Not defined | TD3 | 1 |
| Body | 546 | Not defined | MAPPO | 1 |
| Body | 559 | Not defined | LSTM | 2 |
| Body | 569 | Not defined | PSTO | 3 |
| Body | 577 | Not defined | AGen | 4 |
| Body | 580 | Not defined | PAA | 1 |
| Body | 604 | Not defined | ESN | 2 |
| Body | 604 | Not defined | OA | 2 |
| Body | 702 | Not defined | NVIDIA | 1 |
| Body | 803 | Defined again | RLS | 202 |
| Body | 836 | Not defined | ELU | 2 |
| Body | 967 | Defined again | GAE | 5 |
| Body | 967 | Defined again | PPO | 12 |
| Body | 1053 | Not defined | TODO | 2 |
| Body | 1536 | Not defined | CVPR | 1 |
| Body | 1536 | Not defined | GPS | 1 |
| Body | 1536 | Not defined | IMU | 1 |
| Body | 1536 | Not defined | YOLO | 2 |
