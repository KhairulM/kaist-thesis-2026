# Verified numbers for Chapter 4

Recomputed on 2026-11-17 from `RLInterceptorDrone/experiments/thesis/` (F15 `results.json`; F14 `baseline_results.json`, `stageC_results.json`, `stageE_results.json`, `evals/*thesis*.json`) by `verify.py`. All F8 comparisons are paired by training seed. Verdicts use the 0.05 rule: notable when |mean| >= 0.05 and all three seeds share the sign; otherwise inconclusive (not equivalence). Write Chapter 4 from these tables.

## A. F15: evaders that switch strategy (0.10 m)

Post-switch metrics count only episodes still running at the switch. Means are over directions and switch times, as stored in `switch_means_by_seed`. Fixed controls average the two fixed opponents per seed.

| Quantity | Seed 0 | Seed 100 | Seed 200 | Mean ± SD | Verdict (0.05 rule) |
|---|---:|---:|---:|---:|---|
| f8: Post-switch capture | 0.604 | 0.636 | 0.536 | 0.592 ± 0.051 |  |
| f8: Failure-penalized capture time (s) | 14.51 | 13.67 | 15.66 | 14.61 ± 0.997 |  |
| f8: Post-switch J | 0.883 | 0.898 | 0.684 | 0.822 ± 0.119 |  |
| f8: Full-episode J | 0.884 | 0.900 | 0.682 | 0.822 ± 0.121 |  |
| f8: Alive at switch | 0.331 | 0.329 | 0.330 | 0.330 ± 0.001 |  |
| f8: Fixed-evader capture | 0.562 | 0.626 | 0.532 | 0.573 ± 0.048 |  |
| f8: Fixed-evader J | 0.859 | 0.886 | 0.683 | 0.809 ± 0.110 |  |
| rls: Post-switch capture | 0.691 | 0.671 | 0.767 | 0.710 ± 0.051 |  |
| rls: Failure-penalized capture time (s) | 9.80 | 10.52 | 9.77 | 10.03 ± 0.427 |  |
| rls: Post-switch J | 0.884 | 0.832 | 0.905 | 0.874 ± 0.038 |  |
| rls: Full-episode J | 0.886 | 0.837 | 0.905 | 0.876 ± 0.035 |  |
| rls: Alive at switch | 0.290 | 0.307 | 0.330 | 0.309 ± 0.020 |  |
| rls: Fixed-evader capture | 0.722 | 0.687 | 0.768 | 0.726 ± 0.041 |  |
| rls: Fixed-evader J | 0.891 | 0.831 | 0.902 | 0.875 ± 0.038 |  |
| rls_frozen: Post-switch capture | 0.674 | 0.670 | 0.757 | 0.700 ± 0.049 |  |
| rls_frozen: Failure-penalized capture time (s) | 10.27 | 10.60 | 9.94 | 10.27 ± 0.326 |  |
| rls_frozen: Post-switch J | 0.874 | 0.827 | 0.893 | 0.864 ± 0.034 |  |
| rls_frozen: Full-episode J | 0.875 | 0.831 | 0.893 | 0.867 ± 0.032 |  |
| rls_frozen: Alive at switch | 0.290 | 0.307 | 0.330 | 0.309 ± 0.020 |  |
| rls_frozen: Fixed-evader capture | 0.700 | 0.684 | 0.758 | 0.714 ± 0.039 |  |
| rls_frozen: Fixed-evader J | 0.875 | 0.825 | 0.889 | 0.863 ± 0.034 |  |
| no_rls: Post-switch capture | 0.483 | 0.526 | 0.696 | 0.569 ± 0.113 |  |
| no_rls: Failure-penalized capture time (s) | 15.83 | 14.91 | 9.66 | 13.46 ± 3.328 |  |
| no_rls: Post-switch J | 0.720 | 0.658 | 0.774 | 0.717 ± 0.058 |  |
| no_rls: Full-episode J | 0.713 | 0.657 | 0.775 | 0.715 ± 0.059 |  |
| no_rls: Alive at switch | 0.282 | 0.297 | 0.313 | 0.297 ± 0.015 |  |
| no_rls: Fixed-evader capture | 0.486 | 0.527 | 0.694 | 0.569 ± 0.110 |  |
| no_rls: Fixed-evader J | 0.685 | 0.650 | 0.767 | 0.700 ± 0.060 |  |

Paired differences (same seed):

| Quantity | Seed 0 | Seed 100 | Seed 200 | Mean ± SD | Verdict (0.05 rule) |
|---|---:|---:|---:|---:|---|
| Post-switch capture, RLS − F8 | +0.087 | +0.035 | +0.231 | +0.118 ± 0.102 | Notable |
| Failure-penalized time, RLS − F8 (s) | -4.713 | -3.145 | -5.885 | -4.581 ± 1.375 | Notable |
| Post-switch J, RLS − F8 | +0.001 | -0.067 | +0.220 | +0.052 ± 0.150 | Inconclusive |
| Fixed-evader capture, RLS − F8 | +0.161 | +0.062 | +0.236 | +0.153 ± 0.087 | Notable |
| Fixed-evader J, RLS − F8 | +0.032 | -0.055 | +0.219 | +0.065 ± 0.140 | Inconclusive |
| Post-switch J, RLS − no-RLS | +0.164 | +0.174 | +0.131 | +0.156 ± 0.023 | Notable |
| Post-switch capture, RLS − no-RLS | +0.208 | +0.145 | +0.071 | +0.141 ± 0.069 | Notable |
| Post-switch J, live − frozen RLS | +0.011 | +0.005 | +0.012 | +0.009 ± 0.004 | Inconclusive |
| Post-switch capture, live − frozen RLS | +0.017 | +0.001 | +0.010 | +0.009 ± 0.008 | Inconclusive |
| Failure-penalized time, live − frozen (s) | -0.471 | -0.072 | -0.173 | -0.239 ± 0.208 | Notable |
| Post-switch J, no-RLS − F8 | -0.163 | -0.241 | +0.090 | -0.105 ± 0.173 | Inconclusive |

Note: the failure-penalized-time verdict uses the same 0.05 threshold in seconds, which is not meaningful; read its signs only.

**Correction on "Alive at switch":** each episode draws one switch time (0.5 / 1.0 / 1.5 s), and `alive_fraction_at_switch` is the share of *all* episodes in a job that drew a given time and were still running at it. The rows above average that share over the three times, so they read about one third. The fraction of episodes still running at their switch is the *sum* over the three times: F8 0.992 / 0.987 / 0.991 (mean 0.990), RLS 0.870 / 0.920 / 0.989 (0.926), RLS frozen 0.871 / 0.922 / 0.989 (0.927), no-RLS 0.846 / 0.890 / 0.938 (0.891). Conditional time to capture after the switch: F8 4.67 / 4.66 / 3.97 s, RLS 1.24 / 1.50 / 3.90 s.

Post-switch capture, RLS − F8, by switch time: 0.5 s +0.129 / +0.050 / +0.222 (mean +0.134); 1.0 s +0.110 / +0.039 / +0.236 (+0.128); 1.5 s +0.020 / +0.017 / +0.235 (+0.091).

## B. F14: generalization and own-rules exploitability (0.10 m)

F8 per seed from `baseline_results.json`. Gaps below are paired by seed; `stageE_summary.md` instead subtracts F8's 3-seed mean.

| Quantity | Seed 0 | Seed 100 | Seed 200 | Mean ± SD | Verdict (0.05 rule) |
|---|---:|---:|---:|---:|---|
| F8 (26): G1 | 0.870 | 0.906 | 0.871 | 0.882 ± 0.021 |  |
| RLS (26): G1 | 0.823 | 0.787 | 0.934 | 0.848 ± 0.077 |  |
| no-RLS (26): G1 | 0.656 | 0.633 | 0.836 | 0.708 ± 0.111 |  |
| plain v2d (13): G1 | 0.916 | 0.795 | 0.929 | 0.880 ± 0.074 |  |
| RLS (13): G1 | 0.803 | 0.786 | 0.909 | 0.833 ± 0.067 |  |
| no-RLS (13): G1 | 0.703 | 0.769 | 0.766 | 0.746 ± 0.038 |  |
| F8 (26): Strong-set J | 0.858 | 0.876 | 0.786 | 0.840 ± 0.047 |  |
| RLS (26): Strong-set J | 0.679 | 0.599 | 0.932 | 0.737 ± 0.174 |  |
| no-RLS (26): Strong-set J | 0.482 | 0.481 | 0.738 | 0.567 ± 0.148 |  |
| plain v2d (13): Strong-set J | 0.873 | 0.679 | 0.904 | 0.819 ± 0.122 |  |
| RLS (13): Strong-set J | 0.646 | 0.607 | 0.873 | 0.709 ± 0.144 |  |
| no-RLS (13): Strong-set J | 0.586 | 0.679 | 0.673 | 0.646 ± 0.052 |  |
| F8 (26): Cross-campaign J | 0.882 | 0.936 | 0.956 | 0.925 ± 0.038 |  |
| RLS (26): Cross-campaign J | 0.966 | 0.975 | 0.935 | 0.959 ± 0.021 |  |
| no-RLS (26): Cross-campaign J | 0.830 | 0.785 | 0.933 | 0.849 ± 0.076 |  |
| plain v2d (13): Cross-campaign J | 0.960 | 0.912 | 0.953 | 0.942 ± 0.026 |  |
| RLS (13): Cross-campaign J | 0.959 | 0.965 | 0.945 | 0.957 ± 0.010 |  |
| no-RLS (13): Cross-campaign J | 0.819 | 0.858 | 0.860 | 0.846 ± 0.023 |  |
| F8 (26): Own-rules exploitability | 0.338 | 0.706 | 0.075 | 0.373 ± 0.317 |  |
| RLS (26): Own-rules exploitability | 0.034 | 0.100 | 0.016 | 0.050 ± 0.044 |  |
| no-RLS (26): Own-rules exploitability | 0.813 | 0.002 | 0.004 | 0.273 ± 0.468 |  |
| plain v2d (13): Own-rules exploitability | 0.275 | 0.016 | 0.082 | 0.124 ± 0.134 |  |
| RLS (13): Own-rules exploitability | 0.002 | 0.002 | 0.023 | 0.009 ± 0.012 |  |
| no-RLS (13): Own-rules exploitability | 0.726 | 0.001 | 0.667 | 0.465 ± 0.403 |  |

Paired differences:

| Quantity | Seed 0 | Seed 100 | Seed 200 | Mean ± SD | Verdict (0.05 rule) |
|---|---:|---:|---:|---:|---|
| G1, RLS(26) − F8 | -0.047 | -0.119 | +0.063 | -0.035 ± 0.092 | Inconclusive |
| Strong-set J, RLS(26) − F8 | -0.179 | -0.277 | +0.146 | -0.103 ± 0.221 | Inconclusive |
| Cross J, RLS(26) − F8 (not bank-matched) | +0.084 | +0.039 | -0.021 | +0.034 ± 0.052 | Inconclusive |
| Own exploitability, F8 − RLS(26) | +0.304 | +0.607 | +0.059 | +0.323 ± 0.274 | Notable |
| Own exploitability, plain(13) − RLS(13) | +0.272 | +0.014 | +0.059 | +0.115 ± 0.138 | Notable |
| Own exploitability, F8 − plain(13) | +0.064 | +0.690 | -0.007 | +0.249 ± 0.384 | Inconclusive |
| Own exploitability, no-RLS(13) − RLS(13) | +0.724 | -0.001 | +0.644 | +0.456 ± 0.397 | Inconclusive |
| Own exploitability, no-RLS(26) − RLS(26) | +0.779 | -0.098 | -0.012 | +0.223 ± 0.483 | Inconclusive |
| G1, RLS(26) − no-RLS(26) | +0.167 | +0.154 | +0.098 | +0.140 ± 0.036 | Notable |
| G1, RLS(13) − no-RLS(13) | +0.100 | +0.018 | +0.143 | +0.087 ± 0.064 | Notable |
| G1, plain(13) − RLS(13) | +0.114 | +0.009 | +0.019 | +0.047 ± 0.058 | Inconclusive |
| Strong-set J, plain(13) − RLS(13) | +0.227 | +0.071 | +0.031 | +0.110 ± 0.103 | Notable |
| G1, no-RLS(26) − F8 | -0.214 | -0.273 | -0.036 | -0.174 ± 0.124 | Notable |

## C. F14: common thesis-rule attacker (0.10 m)

This result is not reported in RESULTS.md for the estimator arms; it is tabulated here directly from `F14_generalization_sp/evals/`.

| Quantity | Seed 0 | Seed 100 | Seed 200 | Mean ± SD | Verdict (0.05 rule) |
|---|---:|---:|---:|---:|---|
| F8 (26): J | 0.369 | 0.487 | 0.424 | 0.427 ± 0.059 |  |
| F8 (26): pursuer crash | 0.010 | 0.030 | 0.001 | 0.014 ± 0.015 |  |
| plain v2d (13): J | 0.688 | 0.307 | 0.800 | 0.598 ± 0.259 |  |
| plain v2d (13): pursuer crash | 0.314 | 0.723 | 0.012 | 0.350 ± 0.357 |  |
| RLS (13): J | 0.033 | 0.039 | 0.807 | 0.293 ± 0.445 |  |
| RLS (13): pursuer crash | 0.977 | 0.968 | 0.196 | 0.714 ± 0.449 |  |
| no-RLS (13): J | 0.033 | 0.994 | 0.413 | 0.480 ± 0.484 |  |
| no-RLS (13): pursuer crash | 0.974 | 0.016 | 0.016 | 0.335 ± 0.553 |  |
| RLS (26): J | 0.071 | 0.048 | 0.674 | 0.264 ± 0.355 |  |
| RLS (26): pursuer crash | 0.943 | 0.965 | 0.094 | 0.667 ± 0.496 |  |
| no-RLS (26): J | 0.028 | 0.036 | 0.163 | 0.076 ± 0.075 |  |
| no-RLS (26): pursuer crash | 0.975 | 0.974 | 0.859 | 0.936 ± 0.067 |  |

| Quantity | Seed 0 | Seed 100 | Seed 200 | Mean ± SD | Verdict (0.05 rule) |
|---|---:|---:|---:|---:|---|
| J, RLS(26) − F8 | -0.298 | -0.439 | +0.250 | -0.162 ± 0.364 | Inconclusive |
| J, RLS(13) − plain(13) | -0.656 | -0.268 | +0.007 | -0.305 ± 0.333 | Inconclusive |

Episodes per common-attacker evaluation: F8 (26) [8813, 10014, 9142], plain v2d (13) [26844, 54663, 17767], RLS (13) [78724, 73354, 35988], no-RLS (13) [77012, 59036, 9436], RLS (26) [75487, 72982, 11354], no-RLS (26) [77673, 76299, 56299]


## D. F19: plain pursuer after 26 stages (0.10 m)

Plain-26 per seed (0 / 100 / 200): strong J 0.843 / 0.748 / 0.895; cross J 0.931 / 0.968 / 0.957; G1 0.887 / 0.858 / 0.926 (0.890); own-rules exploitability 0.501 / 0.140 / 0.473 (0.371); lure J 0.707 / 0.376 / 0.819, lure pursuer crash 0.309 / 0.636 / 0.075; post-switch capture 0.444 / 0.600 / 0.594 (0.546); post-switch J 0.868 / 0.813 / 0.783 (0.821); failure-penalized time 18.06 / 12.97 / 13.07 s (14.70); fixed capture 0.425 / 0.614 / 0.567.

Paired: own exploitability F8 - plain26 -0.163 / +0.567 / -0.398 (+0.002, inconclusive); plain26 - RLS26 +0.467 / +0.040 / +0.457 (+0.321, notable). Post-switch capture plain26 - RLS26 -0.247 / -0.071 / -0.173 (-0.163, notable); plain26 - F8 -0.160 / -0.035 / +0.059 (-0.046, inconclusive). Lure J plain26 - RLS26 +0.636 / +0.329 / +0.145 (+0.370, notable). Strong J plain26 - RLS26 +0.164 / +0.149 / -0.037 (+0.092, inconclusive); G1 +0.065 / +0.071 / -0.008 (+0.043, inconclusive). Source: RLInterceptorDrone `experiments/thesis/F19_plain26/results.json`.
