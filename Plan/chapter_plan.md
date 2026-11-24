# MS Thesis — Chapter Plan and INSIGHT Collection

KAIST EE MS thesis (advisor: Dong Eui Chang). Produced in ARS plan mode, 2026-11-16 to 2026-11-17.
Results come from F14 and F15 in `RLInterceptorDrone/experiments/thesis` (`docs/research_plan.md`, `RESULTS.md`).
The current LaTeX chapter text predates this plan; rewrite it from this plan.

**Scope:** simulation only for now. The scope may change after real-flight results.

---

## Thesis statement (final)

> In one-versus-one quadrotor pursuit–evasion, a pursuer that is given a learned estimate of the evader's
> acceleration, adapted online by recursive least squares (RLS) both during training and at deployment, captures
> learned evaders that switch strategy mid-episode more often than a pursuer trained with Roncero et al.'s population
> protocol, with practically no loss of generalization relative to that baseline. It is also harder to exploit for
> attackers trained under its own rules. Most of the benefits come from the learned estimator and RLS; live RLS
> updates at deployment add a gain that is positive on every seed but below the 0.05 margin we treat as practically
> notable.

Constraints the wording relies on:
- "Trained under its own rules" must stay. Without it, the common thesis-rule attacker results contradict the clause.
- Right after the generalization claim, the Introduction gives the per-seed G1 values.

### Research questions
Ordered to follow the thesis statement (author's decision, 2026-11-17):
- **RQ1:** Does the pursuer improve capture against evaders that switch strategy mid-episode, without losing
  generalization?
- **RQ2:** Does it lower exploitability by attackers trained under its own rules?
- **RQ3:** Does RLS help through training, or at deployment?

---

## Evidence conventions (apply in every chapter)

- **Statistics:** mean ± SD over 3 training seeds (0 / 100 / 200), plus per-seed values for every claim that says
  "all seeds". Results are descriptive; there are no significance tests.
- **Per-seed comparisons with F8 are paired (same seed).** `stageE_summary.md` reports gaps against F8's 3-seed mean
  instead. Recompute them paired before writing.
- **Decision rule** (the programme's convention, used prospectively in F15):
  - A difference is *practically notable* when its mean is at least 0.05 and all three seeds share its sign.
  - Anything else is *inconclusive*, which is not evidence of equivalence.
- **Primary capture radius:** 0.10 m. The 0.15 m re-score is secondary.
- **Evaluation-evader provenance:** every held-out and switch evader was trained earlier, under other rules and
  rewards. State this wherever those evaders appear.
- **Excluded:**
  - all diversity work (QD-DPP, sampler comparisons, F6/F6b, Vendi);
  - F16;
  - F17 (excluded by the author for suspected implementation bugs).
- **v2d** is presented as the base rule set, "inspired by other papers". How it was found is not narrated.
- **Naming (author, 2026-11-18):** in the thesis text, v2d is called "our rules" ("Ours" in tables). "v2d" appears only in these planning notes.

### Key numbers (0.10 m)

| Quantity | Seed 0 | Seed 100 | Seed 200 | Mean | Verdict |
|---|---:|---:|---:|---:|---|
| Own-rules exploitability, F8 (26 stages) | 0.338 | 0.706 | 0.075 | 0.373 | Exploitable on every seed |
| Own-rules exploitability, RLS (26 stages) | 0.034 | 0.100 | 0.016 | 0.050 | |
| Paired reduction, F8 − RLS | +0.304 | +0.606 | +0.059 | +0.323 | Notable |
| Own exploitability, 13 stages: plain v2d / RLS / no-RLS | 0.275 / 0.002 / 0.726 | 0.016 / 0.002 / 0.001 | 0.082 / 0.023 / 0.667 | 0.124 / 0.009 / 0.465 | Plain → RLS notable |
| G1, F8 / RLS (26 stages) | 0.870 / 0.823 | 0.906 / 0.787 | 0.871 / 0.934 | 0.882 / 0.848 | |
| Paired G1 gap, RLS − F8 | −0.047 | −0.119 | +0.063 | −0.035 | Inconclusive |
| Strong-set J, RLS − F8 | −0.179 | −0.277 | +0.146 | −0.103 | Inconclusive |
| G1, 13 stages: plain v2d / RLS | 0.916 / 0.803 | 0.795 / 0.786 | 0.929 / 0.909 | 0.880 / 0.833 | Plain higher on every seed, by 0.047 (inconclusive) |
| G1, RLS-trained − no-RLS-trained (26 stages) | +0.167 | +0.154 | +0.098 | +0.140 | Notable |
| Post-switch capture, RLS − F8 | +0.087 | +0.035 | +0.231 | +0.118 | Notable |
| Failure-penalized capture time after switch, RLS / F8 (s) | 9.8 / 14.5 | 10.5 / 13.7 | 9.8 / 15.7 | 10.0 / 14.6 | Faster on every seed |
| Post-switch J, RLS − F8 | +0.001 | −0.067 | +0.220 | +0.052 | Inconclusive; F15 criterion failed |
| Fixed-evader capture, RLS − F8 | +0.161 | +0.062 | +0.236 | +0.153 | Gain is not specific to switches |
| Post-switch J, RLS-trained − no-RLS-trained | +0.164 | +0.174 | +0.131 | +0.156 | Notable |
| Post-switch J, live − frozen RLS | +0.010 | +0.005 | +0.012 | +0.009 | Inconclusive (positive on every seed) |
| Common thesis-rule attacker J, F8 / RLS-26 | 0.369 / 0.071 | 0.487 / 0.048 | 0.424 / 0.674 | 0.427 / 0.264 | Inconclusive (mixed signs) |
| Pursuer crash vs common attacker, RLS-26 | 0.943 | 0.965 | 0.094 | | |

F15 means by arm:

| Arm | Post-switch capture | Failure-penalized time | Post-switch J |
|---|---:|---:|---:|
| F8 | 0.592 | 14.6 s | 0.822 |
| RLS | 0.710 | 10.0 s | 0.874 |
| RLS frozen at evaluation | 0.700 | 10.3 s | 0.864 |
| No-RLS-trained | 0.569 | 13.5 s | 0.717 |

---

## Sub-argument stress test (Step 3)

| # | Claim | Rating | Handling |
|---|---|---|---|
| SA1 | Captures switching evaders more often than F8 | **Strong (75)** | Include. Always report fixed-evader controls next to it. Never write "adapts to the switch". |
| SA2 | Harder to exploit for attackers trained under its own rules | **Adequate (60)** | Careful phrasing: keep the qualifier, report the common attacker and its crash rates, and give the v2d share of the gain. |
| SA3 | Practically no loss of generalization | **Weak (45). Kept at the author's direction** | Mandatory disclosures in Ch4: paired per-seed G1 (seed 100 −0.119); strong-set −0.103; the cross-campaign half is not bank-matched (each pursuer faces evaders from its own other campaigns); the registered F14 prediction "G1 > F8" did not hold. |
| SA4 | Most of the benefits come from the learned estimator and RLS | **Strong (75), re-rated after F19 (plain pursuer at 26 stages, 2026-11-18): at matched budget, plain is no less exploitable than F8 (+0.002) and no better on switching (0.546 vs F8 0.592); RLS-26 beats plain-26 on both on every seed. Earlier: Adequate (55).** | Supported: (a) for exploitability, the step that holds on every seed is the estimator + RLS step (plain v2d → RLS, +0.272 / +0.014 / +0.059, notable). The v2d-game step (F8 → plain v2d, +0.064 / +0.690 / −0.007) is larger on average but inconsistent; (b) training with RLS beats training without it, on switching and G1, on every seed. Mandatory disclosures in Ch4: (i) on average the v2d step is the larger share (0.373 → 0.124 vs 0.124 → 0.009); (ii) G1 — plain v2d is higher than RLS on every seed at 13 stages (+0.047, inconclusive), and the strong set notably so (+0.110); (iii) switching — plain v2d was never evaluated against switching evaders, so that gain cannot be split; (iv) the estimator without RLS during training is notably below F8 on G1 (−0.174). |
| SA5 | Live RLS adds a small gain, positive on every seed | **Adequate (60)** | Phrase it as below the 0.05 margin. It is the cleanest comparison (same checkpoint, same RNG). |

**Contribution W1 (author's words, kept)**, as evidence stands:

| Part of W1 | RLS during training | RLS at deployment |
|---|---|---|
| Changing opponents | Strong (+0.156) | Adequate (+0.009) |
| Exploitability | Partial: lower at 13 stages (two large wins, one tie), reversed on 2 seeds at 26 stages | **Untested:** no frozen-RLS evaluation against the own-rules attacker |

---

## Chapter 1: Introduction

- **Core Argument:**
  - Drone interception against adaptive, learned evaders is urgent.
  - Current population self-play pursuers have two gaps: their exploitability is not measured, and their opponent
    models are memoryless or not adapted online.
  - This thesis addresses both.
- **Supporting Evidence:**
  1. Urgency: Chauhan et al. (2025) on drone threats in conflict, plus civilian-incident sources (still to find and
     verify).
  2. Gap 1: Roncero et al. (2026), Gavin et al. (2025/26) and Tang et al. (AgilePE, 2026) make convergence or
     robustness claims without measuring exploitability (L0 full-text checks).
  3. Gap 2:
     - Roncero and Gavin use memoryless position and velocity inputs.
     - OPEN (Chen et al., 2025) predicts the evader, but against a fixed heuristic evader and without online
       adaptation.
     - Roncero lists online adaptation as future work.
  4. Preview: F8 is exploitable on every seed (0.338 / 0.706 / 0.075). Capture against switching evaders is higher
     than F8 on every seed (0.710 vs 0.592), and failure-penalized capture time is 10.0 vs 14.6 s.
- **Counter-arguments:**
  - "No paper measures exploitability" is a claim of absence.
  - F8 is a reimplementation, so its exploitability may not reflect Roncero's original pursuer.
- **Response to Counter-arguments:**
  - State the L0 search scope.
  - State the differences from Roncero's setup: drone, arena, and no domain randomization.
- **Argument Strength:** Strong (the gap claims rest on full-text checks).
- **Layout:**
  - 1.1 Drones as tool and threat
  - 1.2 Self-play pursuers and their two gaps
  - 1.3 This thesis (RQs, approach, preview)
  - 1.4 Contributions, from W1–W3 in the author's words
  - 1.5 Organization
- **Estimated Word Count:** 1,500–2,000 words (3–4 pages).
- **Excluded from the Introduction:** the common-attacker result. It goes in Results and Limitations.

## Chapter 2: Foundations and Related Work

- **Core Argument:**
  - Interception research moved from classical guidance, to RL against scripted targets, to population self-play
    against learned opponents.
  - These self-play pursuers are not checked for exploitability. Here exploitability is defined by outcome, because
    the games are general-sum.
  - Their opponent models are absent, raw history windows, or trained offline against fixed evaders.
- **Supporting Evidence:**
  1. L0 full-text checks of Roncero, AgilePE, Gavin ×2 and OPEN: opponent inputs, episode endings, no exploitability
     reported.
  2. The L0 novelty check against OPEN, PSTO, AGen, Cheng and Neural-Fly.
  3. Adaptive-control lineage: the self-tuning regulator (STR) is built on RLS, which grounds the estimator choice in
     Ch3.
- **Counter-arguments:**
  - OPEN and PSTO already feed a learned evader prediction to an RL pursuer.
  - Neural-Fly and ESN-OA already combine a learned basis with online adaptation.
- **Response to Counter-arguments:** The novelty is the combination:
  - the predicted evader *acceleration*, not a trajectory;
  - from a learned basis with an online RLS layer;
  - used as an input to an RL pursuit policy;
  - against learned quadcopter evaders.
  Comparison table T2.1 makes this visible.
- **Argument Strength:** Strong.
- **Outline (deepened, not widened):**
  - **2.1 Quadrotor control (lighter):**
    - Newton–Euler dynamics.
    - PID and cascade control; geometric control. Rewritten to lead to CTBR.
    - Adaptive control: MRAC, and STR → RLS, derived from the least-squares normal equations (recursive form,
      forgetting factor, covariance), citing Haykin 2014.
  - **2.2 RL:**
    - MDP, policy gradient, actor-critic.
    - The PPO clipped objective; GAE, including truncation vs termination.
    - The sim-to-real gap (kept for the planned flights).
  - **2.3 MARL:**
    - Formal general-sum Markov game, best response, Nash equilibrium.
    - Exploitability defined by outcome: 1 − J against a trained attacker, an empirical lower bound.
    - Population self-play (FSP, PFSP, Hedge, citing Roncero Eq. 12).
    - Opponent modeling.
  - **2.4 RL quadrotor control:** CTBR interfaces; racing and acrobatics, shortened.
  - **2.5 Autonomous drone interception:**
    - Classical: Vrba, Pliska, APN.
    - RL against scripted targets: Darwish, Hu.
    - Learned opponents: Game of Drones, Roncero, AgilePE, Gavin ×2.
    - Learning-based works, one paragraph each: OPEN, PSTO, AGen, Cheng, Neural-Fly.
    - Comparison table, then the gap synthesis, including the disagreement with Nash-convergence claims (quote
      Gavin, Lacroix & Bronz exactly).
- **Figures:**
  - 2.1 Frames and forces.
  - 2.2 Cascade loop, marking where CTBR enters.
  - 2.3 MRAC vs STR, with the RLS block highlighted.
  - 2.4 RL loop: the RL half of `pipeline.drawio`.
  - 2.5 Population self-play with Hedge.
  - 2.6 Measuring exploitability (labelled as a lower bound).
  - T2.1 Comparison table: opponent type, opponent model, online adaptation, exploitability measured, hardware.
- **Estimated Word Count:** about 3,500–5,000 words (10–15 pages).

## Chapter 3: Method

- **Core Argument:**
  - The pursuer receives a predicted mean evader acceleration over the next 0.2 s.
  - It comes from a learned basis with an RLS-updated last layer.
  - RLS is chosen because it re-fits the linear layer in closed form, as in self-tuning regulators and Neural-Fly.
  - Training with the estimate live or frozen isolates the role of RLS during training.
- **Supporting Evidence:**
  1. Offline validation error: RLS 0.110, frozen 0.120, finite-difference persistence 0.143 m/s.
  2. The A1b / A2b design-choice results justify the acceleration target. Noisy-input results (A3c, F4, F5) appear
     as background only, with bug #3 disclosed.
  3. The reasons for RLS, from ESN-OA (Yoshimura & Tanaka 2026):
     - second-order convergence within a few steps (Haykin 2014);
     - no backpropagation at deployment;
     - a linear readout avoids forgetting.
- **Counter-arguments:**
  - How were the estimator's training trajectories collected? (The author expects this to be the first criticism.)
  - Why an MLP and RLS, and not a recurrent model or another online learner?
- **Response to Counter-arguments:**
  - State the data-collection setup exactly: the earlier plain pursuer, scripted heuristics, the v9 and v11
    lineages, F4 evaders, and the older rules. Do not describe it as "diverse rules".
  - The estimator shares no checkpoint with any evaluation evader (checked by file hash).
  - MLP: follows Neural-Fly.
  - RLS: the reasons above, and δ and λ were tuned once on validation data.
  - Recurrent policy or estimator, and other online learners: future work, stated as a limitation.
- **Argument Strength:** Adequate (60). The justification is mostly by citation, plus one offline error comparison.
- **Outline:**
  - **3.1 Problem formulation:**
    - General-sum, partially observable Markov game.
    - Crazyflie, 4 × 4 × 2.9 m arena, CTBR at 50 Hz, 30 s episodes (1,500 steps), 0.10 m capture radius.
    - v2d rules: capture ends the episode; pursuer crash, evader crash and evader leaving the arena are truncations;
      the pursuer may leave the arena; the pursuer gets −100 at timeout; no evader timeout bonus.
    - Rewards: plain-difference shaping (approach 7, precision 10), smoothness 0.5, command rate 0.2.
  - **3.2 Learned acceleration estimator:**
    - Target over H = 10 steps.
    - Input window, basis φ (d = 32), per-evader heads, initialized at the mean head θ̄.
    - RLS equations: δ = 0.01, λ = 0.999, P₀ = δI, covariance trace cap, reset each episode.
    - The data-collection setup.
    - Design choices.
  - **3.3 Self-play training:**
    - Hedge on both roles, γ 0.7, η 2.
    - 26 stages × 50M frames, warm start, GAE truncation fix.
    - Arms: RLS live vs frozen during training.
    - Frozen pursuer opponents run the estimator during evader stages.
- **Figures:**
  - 3.1 Arena and game.
  - 3.2 Pursuer architecture (the key figure).
  - 3.3 Offline estimator training.
  - 3.4 RLS timing, with the delayed target.
  - 3.5 The two training arms.
  - 3.6 Optional prediction trace: needs a new recorded rollout.
  - T3.1–T3.3: endings and rewards; observation vector; hyperparameters.
- **Estimated Word Count:** about 3,500–4,500 words (10–14 pages).

## Chapter 4: Experiments, Results, and Discussion

- **Core Argument:**
  - Against learned evaders that switch strategy, the RLS pursuer captures more often and faster than F8 on every
    seed.
  - It is less exploitable by its own-rules attacker on every seed.
  - G1 is on average 0.035 below F8 (author's framing: practically no loss).
  - Training with RLS beats training without it on every seed; live updates add little.
- **Supporting Evidence:**
  1. F15 switching: capture and failure-penalized capture time (see Key numbers).
  2. F14 exploitability: paired F8 − RLS, and the split across plain v2d → RLS at 13 stages.
  3. F14/F15 RQ3 arms: RLS-trained vs no-RLS-trained, and live vs frozen.
- **Counter-arguments:**
  - The gains also hold against fixed evaders, so they are not switch-specific.
  - The common attacker is inconclusive, with RLS crash rates of 0.94–0.97 on two seeds.
  - Strong-set losses, and the seed-100 G1 gap.
  - On average, about two-thirds of the exploitability gain comes from the v2d game (although that step is not
    consistent across seeds).
  - Seed variation is large.
- **Response to Counter-arguments:** Counter-evidence goes inside each RQ section, followed by the Discussion
  framings below. The thesis claims system-level comparisons, not causal switch-specific adaptation.
- **Argument Strength:** Adequate overall. SA1 and SA4-as-training are Strong; SA3 and SA4 as worded are Weak and
  kept at the author's direction.
- **Outline:**
  - **4.1 Setup:**
    - 4.1.1 Simulation and training (Table 4.1: PPO hyperparameters).
    - 4.1.2 F8: the reimplementation of Roncero's rules and general-sum rewards. It was needed because Roncero does
      not report exploitability.
    - 4.1.3 Arms (Table 4.2): F8, RLS, RLS frozen at evaluation, no-RLS-trained, plain v2d (13 stages).
    - 4.1.4 Evaluation opponents with provenance (Table 4.3):
      - strong set (16 evaders) and cross-campaign evaders;
      - own-rules attacker (100M frames) and common thesis-rule attacker;
      - switch harness: F8 ↔ F10 evaders, switching at 0.5 / 1.0 / 1.5 s.
    - 4.1.5 Metrics and statistics:
      - capture, failure-penalized capture time, J, G1, G2, exploitability (a lower bound);
      - post-switch metrics count only episodes still running at the switch;
      - the 0.05 decision rule.
  - **4.2 RQ1, switching evaders and generalization:**
    - Key table (Table 4.4): capture, then failure-penalized capture time, then J. Mean ± SD and per seed.
    - Fixed-evader controls alongside.
    - Optional Figure 4.1: capture vs switch time, if F15 stores results per time (check first).
    - G1, strong set and plain v2d (Figure 4.2), with the SA3 disclosures.
  - **4.3 RQ2, exploitability:**
    - Paired own-rules exploitability (Table 4.5, both attackers).
    - The split, F8 0.373 → plain v2d 0.124 → RLS 0.009 (Table 4.6). The v2d share covers rules, rewards and
      episode setup together. Note that F8 has 26 stages and the others 13. Make this prominent: the thesis
      statement puts "Most of the benefits come from the learned estimator and RLS" right after the
      exploitability sentence.
    - The common attacker and its crash rates.
  - **4.4 RQ3, training vs deployment (Table 4.7):**
    - RLS-trained vs no-RLS-trained: post-switch J, G1, and exploitability at 13 and 26 stages.
    - Live vs frozen.
    - The instability of no-RLS at 26 stages.
    - The SA4 disclosures.
  - **4.5 Discussion:**
    - 4.5.1 Sources of the exploitability gain: on average the v2d game is about two-thirds and the estimator + RLS
      about one-third. Per seed, only the estimator + RLS step is consistent (plain → RLS lower on every seed); the
      v2d step is driven by seed 100 (+0.064 / +0.690 / −0.007). Plain v2d has 13 stages and F8 has 26.
    - 4.5.2 The trade-off between exploitability and generalization:
      - the pattern: as good or better against opponents trained under v2d rules, worse against opponents trained
        under other rules;
      - **H4b:** specialization to the training population (Lanctot et al. 2017);
      - **H4c:** a more aggressive pursuer is easier to lure (crash rates);
      - both stated as untested.
    - 4.5.3 Why live RLS adds little:
      - small updates (P₀ = 0.01·I, λ = 0.999 or about 20 s of memory, reset each episode);
      - short windows after the switch.
      - The cause of the gain from training with RLS is stated as open.
    - 4.5.4 Seed sensitivity: self-play path dependence (H1d). F8 exploitability spans 0.075–0.706 and F10 spans
      0.172–0.808.
    - 4.5.5 Limitations:
      - simulation only; 3 descriptive seeds;
      - exploitability is a lower bound;
      - the evaluation evaders were trained under other rules;
      - plain v2d had half the training budget;
      - F8 is a reimplementation;
      - the cross-campaign half of G1 is not bank-matched;
      - bug #3 (frozen RL opponents received sensor noise in the noisy evaluations; affects only the background noise
        results);
      - no frozen-RLS evaluation against the own-rules attacker.
- **Estimated Word Count:** about 5,000–6,000 words (17–20 pages).

## Chapter 5: Conclusion

- **Core Argument:** Summarize the findings per RQ using the 0.05-rule verdicts. State the contributions in the
  author's words. Point to real flights and perception-driven pursuit.
- **Supporting Evidence:** Chapter 4 verdicts. Contributions W1–W3.
- **Counter-arguments:** The conclusion must not upgrade claims beyond their Chapter 4 verdicts.
- **Response to Counter-arguments:** Each conclusion sentence cites the Chapter 4 table it rests on.
- **Argument Strength:** Follows from Chapter 4.
- **Outline:**
  - 5.1 Summary of findings.
  - 5.2 Contributions.
  - 5.3 Future work:
    1. real-flight experiments (sim-to-real);
    2. a vision-only interception policy, driving the pursuer and estimator from onboard perception (thermal camera,
       YOLO, ByteTrack, GPS/IMU; Fig. 5.1 can reuse the perception half of `pipeline.drawio`);
    3. a recurrent policy or estimator;
    4. online learners other than RLS;
    5. more training seeds.
    6. training the estimator inside the self-play campaign, alongside the policies, because its error grows severalfold as the evaders evolve (author's interpretation: the evaders learn to be less predictable to the estimator).
- **Estimated Word Count:** about 1,000–1,500 words (3–5 pages).

---

## INSIGHT Collection

| # | Type | Content | Source |
|---|---|---|---|
| 1 | thesis_statement | Final statement above. Arrived at through draft 1 (estimator reduces exploitability while maintaining generalization; RLS helps on switches), the locked version, the option 2 G1 clause, and the author's SA4 wording. | Author, with Claude drafting at the author's request |
| 2 | scope | Diversity work, F16 and F17 omitted. v2d is the base. Evaluation-evader provenance disclosed. Simulation only for now. | Author |
| 3 | mechanism_hypothesis | "RLS in training teaches the policy to cope with an updating readout, so the input distribution at test time matches training." Untested; the Discussion states the mechanism as open, with input perturbation as the alternative. | Author |
| 4 | exploitability | "I don't think the estimator helps on the common attacker exploitability." | Author |
| 5 | introduction_summary | A two-part gap claim against named 2025–26 papers. Previews F8's exploitability and the capture gain against switching evaders. | Converged dialogue |
| 6 | positioning | "Predicting evader acceleration using a learned basis with an online adaptation using RLS for learning-based quadcopter evaders"; plus "the estimate is an input to an RL pursuit policy". | Author |
| 7 | commitment_method | The first criticism will be how the estimator's trajectories were collected. Answer with an exact description of the setup. | Author |
| 8 | rls_justification | Cite ESN-OA's reasons 1–3. RLS is not cheaper per step (O(d²)); its advantage is convergence. δ and λ were tuned once. | Author, with Claude's corrections |
| 9 | statistics | Mean ± SD plus paired per-seed values; the 0.05 decision rule replaces the post-hoc 7% margin. | Author |
| 10 | discussion_framings | Trade-off: H4b + H4c. Live vs frozen: small updates and short episodes, mechanism open. No-RLS instability: path dependence (H1d). | Author's choice among Claude's hypotheses |
| 11 | g2_split (SUPERSEDED by F19: at 26 stages the whole reduction comes from estimator + RLS; the 13-stage plain advantage did not persist) | Exploitability gain: on average about two-thirds from the v2d game (rules, rewards and episode setup changed together), one-third from estimator + RLS. Per seed, only the estimator + RLS step is consistent (paired recomputation, `verified_numbers.md`). | Accepted by author; per-seed note added 2026-11-17 |
| 12 | contribution W1 | "online adaptation on a learned estimator for adversarial opponents can improve performance on exploitability and changing opponents." "Online adaptation" means both training and deployment. | Author |
| 13 | contribution W2 | "a learned estimator with an online adaptation layer for drone interception." Predicting acceleration rather than trajectories, against learned quadcopter evaders, is part of W2. | Author |
| 14 | contribution W3 | "those that are building autonomous drone interceptors." | Author |
| 15 | author_directed | SA3 (generalization) is rated Weak and kept at the author's direction. SA4 (benefits from estimator and RLS) was re-rated Adequate after the paired recomputation. Both carry the mandatory Chapter 4 disclosures listed above. | Step 3 |

---

## Open items before or while drafting

- [x] Recompute every per-seed F8 comparison as paired (same seed): done, see `verified_numbers.md`.
- [ ] Bibliography:
  - [ ] Replace `Latex/Thesis/references.bib` with a symlink to `References/KAIST Thesis.bib`, after a diff (waiting
    for the author's OK).
  - [ ] Add AGen and Haykin (2014) to Zotero.
  - [ ] Resolve the Gavin 1v1 year (2025 or 2026).
  - [ ] Find and verify civilian drone-incident sources for 1.1.
- [ ] Check whether F15 stores results per switch time (optional Figure 4.2).
- [ ] Figure 3.6 needs a new recorded rollout (optional).
- [ ] Insert `\begin{figure}` placeholders when `method.tex` and the other chapters are redrafted.
- [ ] Revisit the title. "Beyond Hard Opponents" came from the diversity framing.
- [ ] Front matter: the Korean and English abstracts, CV and dates are still template placeholders.
- [x] Verify PPO, estimator and RLS hyperparameters from the configs for T3.3 and T4.1 (done in method.tex, Table 3.3).
- [ ] Chapter 2 (2.3, label sec:bg_marl): define neutralization (evader removed from the game: captured, or its own crash or departure from the arena), the neutralization rate J, and the capture rate; then exploitability = 1 − J against a trained attacker. Section 3.1.4 now only makes J concrete for this game and points back to 2.3.
