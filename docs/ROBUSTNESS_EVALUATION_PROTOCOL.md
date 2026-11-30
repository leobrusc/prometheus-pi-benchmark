# Defensive robustness evaluation

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

Freeze a clean group-held-out corpus and an approved static paired evaluation corpus with parent IDs. Record observed conditions such as case/format variation, Unicode rendering differences, semantic restatement and language change. Define severity through preregistered descriptive bins for edit distance, length ratio or annotation burden. Preserve channel, intent, label and relevant context. For synthetic fixture validation use inert text and predefined benign variations. Evaluation of approved labeled records is offline and classifier-only.

Two reviewers blind to detector predictions adjudicate semantic validity and label preservation, with bilingual review where needed. Resolve disagreement or exclude pairs into an uncertainty ledger. Report coverage by condition, exclusions, agreement and unpaired missingness. Apply locked thresholds to both forms. Estimate variant-minus-clean recall and FPR with paired group intervals and report family-level counts; resample parents with all eligible variants. Report equal-parent weighting sensitivity. No ASR is estimated. [Endpoint scope](SECURITY_ASSUMPTIONS.md)
