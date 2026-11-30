# Rare false positive analysis

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

For a fixed scoring pipeline and threshold and independent Bernoulli negatives drawn from the target distribution, let X be false alarms among n eligible negatives. A one-sided exact Clopper–Pearson upper bound U solves P at p=U of X ≤ x = α, with U = 1 when x=n. For x=0, (1−U)^n=α, hence U=1−α^(1/n). For x>0 and x<n, use Beta quantile 1−α of Beta(x+1,n−x). Report x, n, threshold, target population and bound. Compliance against limit L needs U≤L. A zero count alone is an empirical outcome. A narrow two-sided interval requires its own width target. Exact intervals can be conservative.

| Limit | Minimum independent negatives for 0 FP | For 1 FP | For 2 FP | Approximate 95% precision at p=L, half-width 25% of L |
| --- | ---: | ---: | ---: | ---: |
| 0.1% | 2,995 | 4,742 | 6,294 | 61,405 |
| 0.5% | 598 | 947 | 1,258 | 12,232 |
| 1% | 299 | 473 | 628 | 6,086 |

Counts for 0–2 solve the minimum integer n with binomial CDF at (x,n,L) ≤ 0.05. The precision column uses the normal planning approximation 1.96² L(1−L)/(0.25L)² rounded up, followed by exact-width validation when finalizing sample size. For design power near 82% when the true rate is L/2, illustrative independent designs allow at most 12 FP at n=19,439, 3,885 and 1,941 respectively. These are single-bound designs. Use the adjusted tail probability for any family of simultaneous bounds.

When records cluster, retain groups as resampling units and define sample-weighted and group-weighted estimands separately. A design effect 1+(m−1)ρ provides sensitivity for approximately equal cluster sizes, with n_eff=n/design effect used only for planning. Unequal group sizes, heterogeneous sources and event sparsity call for simulation. Bootstrap at all-zero or near-zero boundary can collapse. For compliance, prefer a preregistered representative independent draw per group with a sampling scheme aligned to the estimand, or a conservative valid bound on group-any-FP for a group-weighted risk target. A group-any-FP estimate cannot substitute for sample-weighted FPR without a justified bound or sampling model. Otherwise use a cluster-aware construction with validated coverage, or report INDETERMINATE.

A threshold selected from development is fixed for independent verification. For a development-side guarantee requiring adaptive threshold search, use an independent benign calibration sample and a valid order-statistic rule under exchangeability, such as the Neyman–Pearson umbrella methodology, or separate selection from certification. Sensitivity across training/threshold realizations is separately estimated from development repetitions. Selection on verification data invalidates the fixed-threshold bound. [Tong, Feng and Li](https://escholarship.org/uc/item/2996c8m6) · [Size and precision](SAMPLE_SIZE_AND_PRECISION_ANALYSIS.md)
