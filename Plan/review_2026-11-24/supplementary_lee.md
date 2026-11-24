# Supplementary Seat: RL Theory and Control (based on Prof. Dong-Hwan Lee's research background)

This seat is simulated from public research profiles. It is not Prof. Lee's opinion. It sits outside the five-seat contract and does not count toward the editorial decision.

## Overall assessment

The empirical work is careful and the thesis is unusually honest about its own negative results. My concerns are formal: what objective each agent actually optimizes, what the exploitability number bounds, what RLS with these settings does in theory, and whether the notation lets a reader check any of this. Most of it can be fixed in writing, plus one evaluation-only experiment.

## Strengths

- **S1. Exploitability is defined as an outcome-based lower bound, not a payoff gap** (Section 2.3.2). Avoiding a payoff-based gap in a general-sum game is the right choice.
- **S2. Termination is kept separate from truncation, both in GAE and in the argument about the evader's incentives** (Sections 2.2.2, 3.1.4, 3.3.3). Many self-play papers get this wrong silently.
- **S3. RLS is derived from the weighted normal equations, with the shared gain and covariance across output rows made explicit** (Sections 2.1.3, 3.2.4).

## Weaknesses

### L1. Define the outcome game that exploitability lives in, and report the tightest bound (Major)
The pursuer's outcome metric induces a zero-sum game with payoff J for the pursuer and 1 − J for the evader. Exploitability of a pursuer is then max over evader policies of 1 − J, and *any* evader policy gives a lower bound on it, whatever reward it was trained on. Two consequences:
1. The tightest bound the thesis has is the maximum over all attackers evaluated against a pursuer, own-rules and single-rules alike. On that bound the RLS-trained pursuer is not less exploitable than AMSPBH (Table 4.6 gives 0.736 against 0.638 on average, higher on two of three seeds).
2. Section 4.3.1 describes the own-rules comparison as distance "from a best response in its own game". That is a statement about the *reward* game, but the number reported is computed in the *outcome* game. The two coincide only if the attacker's reward is a monotone transform of 1 − J. It is not under either rule set, because pursuer crashes count for 1 − J but carry no reward for the attacker.

**Fix.** State the induced outcome game in Section 2.3.2 and make the maximum over attackers the primary RQ2 quantity. Present the own-rules attacker as one approximate best response among several. An attacker trained directly on the outcome reward (+1 if not neutralized at episode end) would be the natural approximate best response to that game.

### L2. RLS with these settings is strongly regularized ridge regression; say so and quantify it (Major)
With θ0 = θ̄ and P0 = δI, exponentially weighted RLS minimizes Σ λ^{t−i}‖y_i − θφ_i‖² + λ^t (1/δ)‖θ − θ̄‖_F². With δ = 0.01 the prior weight is 100, and the trace cap keeps the covariance at or below its initial size, so the regularization never weakens below its starting strength. The features are tanh outputs bounded in [−1, 1]. A feature direction therefore needs about 100 units of accumulated excitation before the data term matches the prior, which is consistent with the reported 7% drift at 2 s. The deployment result in RQ3 is then mainly a consequence of this tuning, which was chosen against a different pursuer's offline data, rather than a general finding about online adaptation. **Fix.** State the ridge equivalence, report the effective memory in both λ and δ, and run an evaluation-only sweep of (λ, δ) on the existing RLS-trained pursuers.

### L3. Treating the pursuer's own crash as a truncation changes the objective it optimizes (Major)
Bootstrapping at a time limit is justified because the task continues beyond the cutoff (Pardo et al., 2018). A crash is a true absorbing failure for the crashing agent. Treating it as a truncation means the pursuer's return after a crash is −W + γV(o_crash), where V is extrapolated to a state the policy rarely visits. The optimized objective is then not the one in Table 3.2, and the effective crash penalty can be smaller than W wherever V(o_crash) is positive. The argument in Section 3.1.4 is about the *evader's* incentive to lure. It does not address what the truncation does to the *pursuer's* aversion to crashing, which is the weakness the single-rules attacker exploits (67% pursuer crashes). The same convention also holds for AMSPBH, whose pursuer crashes rarely, so this is not shown to be the cause. But the thesis should state the objective each agent actually optimizes and discuss this possibility. A cheap diagnostic is to log V(o) at pursuer crashes.

### L4. The critic does not see the adaptive state (Minor)
In the RLS-trained arm the policy's input includes an estimate that depends on θ_t, which depends on the whole episode history. The critic V(o_t) sees the estimate but not θ_t or P_t. This is a legitimate POMDP approximation, but it should be stated in Section 3.3.3, because it is one candidate explanation of why training with a moving estimate differs from training with a fixed one.

### L5. The retention claim for the Hedge sampler is not supported (Minor)
Section 3.3.1 says the uniform term ensures that "the learner retains its response to older strategies". Keeping every opponent in the training mixture with probability at least γ_h/N does not imply retention, and retention was not measured. Either cite the evidence in Roncero et al. or soften the sentence to "keeps older strategies in the training mixture". Relatedly, the sampler has no no-regret or convergence guarantee in this alternating, deep-RL setting, and none should be implied.

### L6. Symbols are overloaded and Chapter 2 notation does not match Chapter 3 (Minor)
- **δ** has three meanings: the RLS initial covariance, the Huber parameter (δ = 10 in Table 3.4) and the TD error δ_t.
- **ε** is both the PPO clip range and the episode-end flag ε_t.
- **τ** is the motor time constant, torque, the dummy integration variable and the termination flag τ_t.
- **The GAE flags** are d^term and d^end in Chapter 2 but τ_t and ε_t in Chapter 3.
- **J** is the neutralization rate, while calligraphic 𝒥 is the expected return.

Use one set of symbols across chapters and rename the Huber δ and the end flags.

## Questions for the author

1. Was any attacker trained on an outcome reward, and if not, why was each pursuer's own reward chosen as the attacker objective?
2. What is V(o) at the pursuer's crash states in the RLS-trained arm compared with AMSPBH?
3. Under a faster RLS setting at deployment (for example λ = 0.98, δ = 0.1), does post-switch capture change, or does the estimate become too noisy for a policy trained on the slow version?

## Suggested reference

- Pardo, F., Tavakoli, A., Levdik, V., and Kormushev, P., "Time Limits in Reinforcement Learning," ICML 2018 (arXiv:1712.00378).
