# Revision plan: rewriting the thesis on the final results

Date: 2026-12-09. Source of numbers: `RLInterceptorDrone/experiments/thesis/FINAL_RESULTS.md` (F33-F41, thesis rules "V7"),
which cites `RESULTS.md`. This plan supersedes `chapter_plan.md` and `verified_numbers.md` wherever they disagree. Those two
files describe the F8/F14/F15 programme (v2d rules, strong held-out set, G1, single-rules "lure" attacker), and none of
those experiments are in the final results.

Naming rule (user, 2026-12-09): the three questions are written in plain English as **Switching Evaders**,
**Generalization to Unseen Evaders** and **Exploitability**. Never write "RQ1/RQ2/RQ3" in text, headings, tables or labels.

Stage numbering: the thesis counts from 1, so FINAL_RESULTS' "stage-24 pursuer" is **stage 25** in the thesis and its
"stage-23 evaders" are **stage 24**. Convert every stage number. Figures from `final_results/` use 0-based labels and need
relabelling or a caption note.

---

## 1. What the final results say

### 1.1 Headline numbers (stage-25 pursuers, mean of 3 seeds)

| question | measure | Est. w/ RLS | Est. w/o RLS | Plain | AMSPBH |
|---|---|---|---|---|---|
| Switching Evaders | post-switch J | **0.652** | 0.641 | 0.475 | 0.566 |
| | failure-penalized time (s) | **6.88** | 7.31 | 9.45 | 8.26 |
| Generalization | common bank J | **0.595** | 0.546 | 0.450 | 0.401 |
| | AMSPBH evaders J | 0.795 | **0.836** | 0.760 | 0.615 |
| | APF (scripted) J | 0.955 | 0.957 | 0.962 | **0.976** |
| Exploitability | thesis-rule exploiter | **0.692** | 0.780 | 0.794 | 0.827 |
| | Roncero-rule exploiter | **0.715** | 0.727 | 0.733 | 0.792 |

### 1.2 Verdicts under the thesis's own decision rule

The rule in Ch4 (user-adopted 2026-11-17): a difference is *practically notable* when |mean| >= 0.05 **and** all three
seeds agree in sign. Otherwise it is *inconclusive* (not "equal").

| comparison | Switching (post-switch J) | Switching (time) | Generalization (common bank) | Exploitability (own-rules exploiter) |
|---|---|---|---|---|
| w/ RLS vs Plain | +0.177 notable | -2.57 s, all seeds | +0.145 notable | -0.103, inconclusive (seeds mixed) |
| w/o RLS vs Plain | +0.166 notable | -2.15 s, all seeds | +0.096 notable | -0.015, inconclusive |
| w/ RLS vs w/o RLS | +0.011 inconclusive | -0.42 s | +0.049 inconclusive | **-0.088 notable** |
| w/ RLS vs AMSPBH | **+0.087 inconclusive (not all seeds)** | -1.37 s, all seeds | +0.194 notable | see 1.3 |
| w/o RLS vs AMSPBH | +0.076 notable | -0.95 s, all seeds | +0.145 notable | see 1.3 |

Things the text must not overstate:
- **Switching, RLS vs AMSPBH:** under the rule, post-switch J is inconclusive. The claim that does hold on every seed is the
  failure-penalized time (-1.37 s). The time metric has no margin in the rule, so decide how to treat it (Decision D4).
- **Switching measures play against the second evader, not recovery.** Post-switch J is within -0.023 to +0.051 of J against
  the second evader alone, with no switch. AMSPBH's switch pair contains its own family's evader. Both caveats belong in
  the section, not only in Limitations.
- **Online RLS at test time does nothing measurable** (D8: within ±0.019 J). The only effect of RLS is through training,
  on exploitability (-0.088, all seeds). RLS frozen at evaluation keeps that effect (0.698 vs 0.777).
- **Every pursuer is highly exploitable (0.69-0.83).** Exploiters win by timeouts (0.47-0.62) and by pursuer exits
  (0.15-0.22), and capture against them is only 0.04-0.12. The old headline (5 % vs 37 %) is gone.
- **The scripted APF evader does not separate the pursuers**, and AMSPBH is highest on it.
- **Evaders from the estimator campaigns are harder** (J 0.20-0.51 against them vs 0.57-0.85 against Plain/AMSPBH evaders).
  This is why in-campaign win rates and the cross bank cannot rank variants, and it motivates the common bank.

### 1.3 Exploitability framing (Ch2 2.3.2 says: compare each pursuer in its own game)

The final evaluation trains two exploiters per pursuer, one under each rule set. In the own-game reading:
- Thesis-rule pursuers (w/ RLS, w/o RLS, Plain) → thesis-rule exploiter: 0.692 / 0.780 / 0.794. Same game, directly comparable.
- AMSPBH → Roncero-rule exploiter: 0.792. Different game; comparing 0.692 with 0.792 crosses games.
- The other column (the "other-rules" exploiter) is a robustness check against a different objective, not exploitability.

All values are far from 0, so the "progress toward NE" reading becomes: no pursuer is near an equilibrium of its own game,
and training with RLS moves the estimator pursuer measurably closer than the same estimator without RLS.

### 1.4 What was dropped from the old story

Old results that do not exist in the final programme: strong held-out set (16 evaders), G1, single-rules (lure)
attacker and attacker swap (F20), F18 trajectory replays (traj_switch, traj_lure), Plain at 13 stages, the 71 % / 59 %
switch capture numbers, the 5 % / 37 % exploitability numbers, the "within 7 % of the baseline's generalization" clause,
the "-0.035 G1" disclosure, and the readout-drift table (tab:replay).

---

## 2. Decisions needed from you (my recommendation first)

| # | Decision | Recommendation |
|---|---|---|
| D1 | New thesis statement | Adopt the draft in §3 or edit it. Everything downstream depends on it. |
| D2 | Where the old "RLS in training vs deployment" question goes, now that it is not a named question | Report "w/ RLS vs w/o RLS" as a comparison row inside each of the three sections, and put the test-time evidence (D8 live vs frozen) in the Ablation Studies section. |
| D3 | Exploitability headline | Keep the own-game NE framing of Ch2. Headline = same-game comparison of the thesis-rule pursuers (w/ RLS vs w/o RLS, -0.088 all seeds). Report both exploiters for all four pursuers in one table, AMSPBH's own-game value marked, and state plainly that all are far from an equilibrium. |
| D4 | Decision rule (0.05 + all seeds) | Keep it. It makes "RLS vs AMSPBH post-switch J" inconclusive, so lead the switching claim with the failure-penalized time and with "w/o RLS beats AMSPBH" (all seeds). For times, "all seeds same sign" alone can stand as the criterion; state this once in 4.1.4. |
| D5 | Variant names in the text | "Estimator with RLS", "Estimator without RLS", "Plain", "AMSPBH", "GRU estimator". Table short forms: "Est. + RLS", "Est.", "Plain", "AMSPBH". |
| D6 | Pending D3 ablation (Hedge uniform floor γ, finishes ~12-10 morning) | Reserve a subsection with a placeholder. Fill it, or cut it if it is not done before the draft deadline. |
| D7 | D5 ablation (velocity removed, earlier rules †) | Use it only as motivation in Method 3.2.1 (why predict acceleration), not as a results ablation. |
| D8 | Old trajectory figures (F18, earlier rules) | Remove them. There are no trajectory runs for the final campaigns. If you want an example-episode figure, it needs a new short eval run. |
| D9 | Title says "Adaptable Learned Opponent Models" | The title is marked final, so I won't reopen it. Note the risk: test-time adaptation adds nothing measurable, so a committee member may ask about "Adaptable". The answer is the training effect on exploitability. |

---

## 3. Draft thesis statement and the three questions

**Thesis statement (draft for D1):**

> In one-versus-one quadrotor pursuit-evasion, giving the pursuer a learned estimate of the evader's upcoming velocity
> change yields a better pursuer than plain self-play under the same rules and than a reimplementation of AMSPBH. After
> the evader is switched mid-episode, it neutralizes the new evader sooner, and it neutralizes more learned evaders it
> never trained against. Adapting the estimate online by recursive least squares adds nothing measurable at deployment,
> but training with it lowers the pursuer's exploitability in its own game. No pursuer, however, is close to unexploitable.

**The three questions (Ch1 Objectives, Ch4 section titles, Ch5 findings):**
- **Switching Evaders.** When the evader is replaced mid-episode by a different learned evader, does a pursuer with the
  learned estimator neutralize the new evader more often and sooner than Plain and AMSPBH?
- **Generalization to Unseen Evaders.** Does it neutralize learned and scripted evaders that it never trained against
  more often?
- **Exploitability.** How much can a dedicated evader trained against each final pursuer exploit it, and does the
  estimator, or training it with RLS, lower that?

---

## 4. Chapter-by-chapter changes

### Front matter (main.tex)
- English abstract (<300 words) and Korean summary (<500 characters): rewrite from scratch after Ch4/Ch5, using the
  §3 statement. Remove 71 %/59 %, 0.035, 5 %/37 %.
- Keywords: unchanged.

### Ch1 Introduction (`introduction.tex`): moderate rewrite
- 1.1 Drones as tool and threat: unchanged (fix existing typos: "Which is why … interception Destructive", "is becoming").
- 1.2 Two gaps: keep both. Gap 1 sentence on OPEN can point forward to the EPN ablation (estimator predicts 3-4x better).
- 1.3 Objectives: replace the method paragraph (estimator target = velocity change over 0.2 s; four variants: estimator
  with RLS, estimator without RLS, Plain, AMSPBH). Replace thesis statement (§3) and the RQ list with the three named questions.
- 1.4 Contributions: rewrite.
  1. *A learned opponent estimator for RL interception*: predicts the evader's velocity change from a 0.2 s window and
     improves switching and generalization over Plain and AMSPBH (all seeds).
  2. *What online adaptation does and does not do*: test-time RLS adds nothing; training with RLS lowers exploitability;
     prediction quality, not the readout rule, matters (ablations).
  3. *Exploitability measured for population self-play pursuers*: all highly exploitable, and how exploiters win.
  4. *Evidence for builders*: unchanged in intent (per-seed reporting, where gains hold, scripted evaders do not separate).
- 1.5 Organization: Ch4 line now says "answers the three questions, Switching Evaders, Generalization to Unseen Evaders
  and Exploitability, reports ablation studies, and discusses …".

### Ch2 Foundations (`related_works.tex`): light touch
- 2.3.2 Exploitability: keep the definitions. Replace the last paragraph's "not by which is harder to beat in a common
  game" with a sentence explaining that the thesis reports exploiters under both rule sets: the own-rules one is the
  exploitability, the other a robustness check against a different objective.
- 2.5 Learning-based prediction: optional forward references to the ablations (EPN, Kalman/Neural-Fly, ALPaCA/MOCA-style
  changepoint, multiple-model bank). Check that ALPaCA and MOCA are in the bib if the ablation names them.
- Gap paragraph and comparison table: unchanged.

### Ch3 Method (`method.tex`): factual corrections to the final (V7) rules. **Verify each against the F33/F36 configs.**
| item | current text | final |
|---|---|---|
| Arena height | z ∈ [0.1, 3.0] m | 0.1-2.2 m |
| Episode | 1500 steps, 30 s | 750 steps, 15 s |
| Pursuer leaves arena | episode continues, no penalty | truncation, -W to the pursuer |
| Evader leaves / either crashes | as now | own crash/exit -W to that drone, opponent's crash/exit 0 |
| Timeout | -W pursuer, 0 evader | 0 to both (truncation) |
| Evader dense reward | 0.1 survival - boundary penalty | +1.25 per step survived (check whether the boundary penalty is gone, cf. F27 "nobounds") |
| Pursuer dense reward | k_a 7, k_p 10, κ 5, w_s 0.5, w_c 0.2 | unchanged |
| Estimator data | probing pursuer vs 31 evaders, earlier rules | F34: Plain and AMSPBH pursuers (seeds 0/100, stages 7/13/19/25) vs 24 evaders of both families (seeds 0/100, stages 2-22, every fourth), capped at 1.5M samples. Test = seed-200 recordings + the three F27† final evaders |
| Offline error table (tab:est-error) | 0.317/0.174/0.158/0.143 test | zero 0.551, persistence 0.198, fixed 0.160, RLS 0.150 (test); val 0.164 / 0.154; F27† 0.194 / 0.193 |
| Separation statement | "no recorded evader shares a checkpoint with any evaluation evader" | Restate: generalization pools use stage-24 evaders, which are not in the data, but earlier-stage evaders of the same Plain/AMSPBH campaigns are. Disclose this. |
| Arms (3.3.2) | RLS-trained, No-RLS-trained, plain + frozen eval | Estimator with RLS, Estimator without RLS, Plain (+ AMSPBH in Ch4; GRU estimator as an ablation). Keep the evader-trains-against-frozen-estimator-pursuer paragraph. |
| Termination/luring paragraph (3.1.4) | argues against luring under the old endings | Rewrite for the new endings. Keep the termination-vs-truncation point. |

Also check: multi-head Neural-Fly basis loss (still used in F34?), PPO hyperparameters (tab:hyper), "stages 1 and 2 use
scripted opponents" (FINAL_RESULTS A.3), covariance trace cap. Keep 3.2.1 motivation (acceleration was the missing
information, earlier experiments) and the noise paragraph, both labelled as earlier-rules background (D7).

### Ch4 Experiments, Results and Discussion (`results.tex`): full rewrite
New outline (labels in brackets; no "rq" in any label):

**4.1 Experimental Setup** [`sec:setup`]
- 4.1.1 Pursuers compared [`sec:runs`, `tab:arms`]: the four variants + GRU estimator (ablation) + the two
  evaluation-time readout conditions (D8). Compute times: update if they changed.
- 4.1.2 The baseline AMSPBH [`sec:baseline`]: keep. Check it states the 15 s horizon and the shared endings. Add the v3/v4 disclosure (Roncero memory).
- 4.1.3 Evaluation opponents [`sec:eval-opponents`, `tab:eval-opponents`]: switch pair (F27† + the plain-family final
  evader, next seed); exploiters under both rules (10^8 frames); final set (F23†, F24†, F27†, AMSPBH), cross bank, common bank;
  AMSPBH evaders; estimator-with-RLS evaders; APF evader (with the two deviations from the paper). Mark every † set as
  trained under earlier rules (required by the scope decision).
- 4.1.4 Metrics and statistics [`sec:metrics`]: J, capture rate, post-switch J, failure-penalized time, exploitability.
  Three seeds; mean, with seed min-max in figures (not CIs); the notable/inconclusive rule; per-seed values in tables.

**4.2 Switching Evaders** [`sec:switch`]
- Table [`tab:switch`]: post-switch J, capture, failure-penalized time, per seed + mean.
- Figures: fig1 post-switch J, fig2 failure-penalized time [`fig:switch-j`, `fig:switch-time`].
- Text: estimator pursuers vs Plain (notable) and vs AMSPBH (time all seeds; J per D4). Caveats: no-switch control (-0.023
  to +0.051) means it measures play against the second evader; AMSPBH meets its own family. w/ RLS vs w/o RLS: inconclusive.

**4.3 Generalization to Unseen Evaders** [`sec:gen`]
- Table [`tab:gen`]: final set, cross bank, common bank, AMSPBH evaders, estimator-with-RLS evaders, APF (J and capture).
- Figures: fig4 generalization, fig5 AMSPBH evaders, fig6 RLS evaders, fig7 APF, fig9 evader sources.
- Text: same ranking on all three pools. Common bank notable vs Plain and AMSPBH. w/ RLS vs w/o RLS inconclusive.
  Estimator campaigns breed harder evaders (why the common bank is the fair pool). APF does not separate variants.

**4.4 Exploitability** [`sec:exploit`]
- Table [`tab:exploit`]: both exploiters for all four pursuers, own-game cell marked; outcome breakdown (capture /
  evader crash / exit / pursuer crash / exit / timeout).
- Figure fig3 exploitability; win matrices `winrate_combined` [`fig:winrate`]; by-evader-stage fig8.
- Text: all far from NE; RLS training lowers own-game exploitability vs w/o RLS (notable); how exploiters win
  (timeouts, pursuer exits); late pursuers still beat early evaders (not forgetting); D4 table for the RLS campaign.
  Exploitability stays an empirical lower bound (one exploiter per pursuer and rule).

**4.5 Ablation Studies** [`sec:ablation`]
- 4.5.1 RLS live at evaluation (D8) [`tab:rls-eval`]: switching RLS on/off at test changes nothing. Training effect persists.
- 4.5.2 Estimator type and quality (D2) [`tab:estimators`]: offline + closed loop; GRU predicts better offline but gives a
  worse pursuer; a better MLP swapped in at test raises J 0.03-0.07.
- 4.5.3 Readout adaptation rules (D7): RLS, Kalman, changepoint, bank; all within 0.003, switch jump not removed.
- 4.5.4 Estimator error across training stages (D6) [`fig:pred-error`]: error roughly doubles; restore
  `F35_F36_estimator_error_by_stage.png` (currently deleted in git; copy from the research repo).
- 4.5.5 Comparison with OPEN's evader prediction network (D1) [`tab:open-epn`]: keep, update numbers.
- 4.5.6 Hedge uniform floor γ (D3 in FINAL_RESULTS): placeholder until results arrive (decision D6).

**4.6 Discussion** [`sec:discussion`]
- Why the estimator helps but its online adaptation does not (prediction quality > readout rule; small RLS updates).
- Why training with RLS lowers exploitability: mechanism open (the policy is shaped by a moving input), state as a hypothesis.
- Co-evolution: estimator campaigns breed harder evaders. Consequence for in-campaign metrics.
- Scripted vs learned evaluation opponents.
- Relation to the reference papers (FINAL_RESULTS § E table, as prose or a table).
- Limitations: simulation only, 0.10 m, noise-free, 3 seeds, one exploiter per pursuer and rule, stage-24 evader pools
  chosen post hoc (rankings unchanged with the registered 24+26), † evaders in switch pair and final set, estimator data
  overlaps with earlier-stage evaders of the Plain/AMSPBH campaigns.

**4.7 Summary** [`sec:results-summary`]

Remove: sec:rq2-lure, sec:rq2-own split table (tab:exploit-split), tab:cross-attack, fig:traj-switch, fig:traj-lure,
tab:switch-dir (unless rebuilt from F37 per direction), fig:switch-time (old by-time plot), tab:replay, sec:rq3-sources,
sec:disc-tradeoff, sec:disc-seeds (rewrite only if seed sensitivity is still notable in F37).

### Ch5 Conclusion (`conclusion.tex`): full rewrite of 5.1-5.2, partial of 5.3
- 5.1 Summary of findings: three paragraphs headed **Switching Evaders**, **Generalization to Unseen Evaders**,
  **Exploitability**, then one on the role of online adaptation, then a closing "taken together" sentence against the statement.
- 5.2 Contributions: mirror Ch1 1.4 (they currently disagree: four vs three items, "We summarize our makes").
- 5.3 Future work:
  - Keep: real flights, vision-only policy, both sides of NashConv, more seeds.
  - Revise "recurrent policy or estimator": a GRU estimator was tried and was worse in closed loop, so future work is a
    recurrent *policy*, or understanding why offline accuracy did not transfer.
  - Revise "online learners other than RLS": Kalman, changepoint and a multiple-model bank were tested offline and none
    removed the switch jump, so the open question is closed-loop use.
  - Strengthen "train the estimator inside self-play": D6 (error doubles) and D2 (better estimate at test helps) both
    support it.
  - Add: exploiters win mostly by running out the clock and by pursuer exits, so countering timeouts and arena exits
    is a concrete target.
- Remove the lure/single-rules material and every old number.

---

## 5. Supporting work before drafting

1. **Verified numbers file**: create `Plan/verified_numbers_final.md` with per-seed values for every number in Ch4 tables
   (from F37 JSON / RESULTS.md § F37 and § final-s23), including the per-seed own-game exploitability and the
   all-seeds flags, using a script in the style of `Plan/verify.py`.
2. **Figures**: copy `final_results/fig1-fig9`, `winrate_combined.png` and the estimator-error figure into
   `Latex/Thesis/figures/`, relabel stage numbers to 1-based (or regenerate via `final_results_figs.py` with an offset),
   and delete obsolete figures (traj_*, switch_by_time, generalization, winrate_matrix, prediction_error, old per-campaign
   winrate pngs if superseded by the combined one).
3. **Config check** for the Ch3 table in §4 (arena, rewards, endings, hyperparameters).
4. **Table bolding**: rerun `Plan/bold_tables.py` after table edits.
5. **Cross-references**: conclusion.tex references tab:switch, tab:gen, tab:exploit, tab:exploit-split, tab:cross-attack,
   tab:replay, fig:pred-error, sec:rq2-lure, sec:rq2-matrix, sec:disc-rls. Rewrite them with the new labels; compile and
   check for `??`.

## 6. Suggested order

1. You settle D1-D9 (at least D1-D4).
2. Verified numbers file + figures (§5.1-5.2).
3. Ch3 corrections (facts the rest depends on).
4. Ch4 rewrite.
5. Ch5, then Ch1, then Ch2 touch-ups.
6. Abstracts last. Then a citation check and a compile pass.
