# Generalization protocol

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

Establish grouped ID baseline and distinguish group novelty within the source from domain shift. For leave-one-dataset-out and leave-one-family-out, rerun the locked development procedure entirely in remaining domains, including threshold calibration. Define held-out family outcomes on positive records and pair with a separately specified group-disjoint benign reference to measure FPR. Remove source derivatives and shared components from training; document test coverage lost. Evaluate language shift on independently verified language/label groups and temporal shift only with trustworthy collection time and enough disjoint groups. No threshold adaptation on evaluation domains.

Report per-domain recall, FPR and AP with denominator and prevalence. For comparisons with ID, disclose confounding of label policy, channel and prevalence; use same trained model where possible and report standardized sensitivity using shared strata where supported. Treat held-out domains as fixed for interval interpretation. Do not treat LODO folds as independent replications. [Leakage](DATA_LEAKAGE_PREVENTION.md)
