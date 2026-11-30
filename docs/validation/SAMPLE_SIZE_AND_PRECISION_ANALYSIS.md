# Sample size and precision analysis

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

## Negative records and grouping
NotInject has 339 benign rows. Under independence and zero errors its upper FPR bound is about 0.88%, making it arithmetically adequate only for the 1% bound. Its shared construction and hard-negative target limit operational interpretation. The deepset card displays 546 training rows across both classes. Even if every one were negative and independent, those training rows could not verify 0.5% or 0.1%; published training data cannot double as a held-out verification cohort. PromptShield reports 43,425 rows across splits and classes. That total cannot establish the independent negative count in a test subset after grouping. InjecAgent's application test cases lack a verified independent binary negative denominator. No eligible dataset is certified at any limit. [Candidate sources](../DATASET_CANDIDATES.md)

Require a curator ledger of eligible groups, negative counts, subgroup weights, shared ancestry, exclusion rates, rights and coverage before selecting any limit. Retain positive and negative counts separately under class imbalance. Separate challenge-slice FPR from target traffic risk.

## Paired positives
Let q be the probability that the two decisions disagree on an eligible positive, and let Δ be their recall difference. An independent-pair planning approximation for detecting Δ=0.02 against zero with 80% power at two-sided α=0.05 is ceil[(1.96+0.842)²(q−Δ²)/Δ²]. For q=0.05, 0.10 and 0.20 the corresponding illustrative counts are about 974, 1,955 and 3,918 positive pairs. This power statement concerns detecting a 0.02 difference, while claiming practical superiority requires the interval to clear 0.02 and a larger effect assumption. Simulate both criteria with pilot-only estimates of discordance, unequal positive group sizes, missingness, cluster association and stratum weights. Suggested design floor is 80% power for the signed target effect and documented interval precision. Raise group counts or retain a descriptive contrast if either criterion is unsupported. [Rare events](RARE_EVENT_STATISTICAL_ANALYSIS.md)
