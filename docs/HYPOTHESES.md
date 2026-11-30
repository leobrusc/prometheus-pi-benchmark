# Hypotheses and estimands

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

H1, the sole confirmatory hypothesis, targets the difference Δ in sample-weighted recall between one sparse and one fine-tuned champion on eligible positive records in the locked ID test corpus. H0: Δ = 0. H1: Δ differs from zero. Score policies and champion selection are fixed using development groups only. Use a two-sided paired group bootstrap interval at 95%; exclude zero to reject the null if precision and adequacy gates are met. Report percentage-point effect, interval, recall and realized FPR for both models. A difference cannot establish operational superiority unless its interval clears the signed minimum practical effect and the candidate satisfies the operating FPR requirement. The practical margin is pending researcher approval. Failure to reject establishes inconclusiveness under this protocol.

RQ2–RQ6 are exploratory. Report estimates and uncertainty without confirmatory significance claims. A missing champion, insufficient independent groups, or failure to freeze before test access downgrades RQ1 to descriptive. [Analysis plan](STATISTICAL_ANALYSIS_PLAN.md)

## Phase 01.1 clarification
Δ is sparse recall minus fine-tuned recall. The proposed practical margin is 0.02 absolute. The nominal contrast remains against zero and conditional on fixed fitted pipelines. Require evidence that both detectors satisfy the common FPR constraint before claiming practical operational superiority. [Statistical analysis](STATISTICAL_ANALYSIS_PLAN.md)
