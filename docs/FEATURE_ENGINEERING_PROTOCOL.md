# Feature engineering protocol

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

Compare count bag-of-words, word TF-IDF, character TF-IDF and their sparse concatenation under training-only vocabulary, IDF and cap selection. Candidate word n-grams 1–2 and character n-grams 3–5 are proposed ranges. Report casing, Unicode treatment, token boundaries, minimum document frequency, dimensionality and sparse density. Separate preprocessing and representation fit from transform. Disable implicit corpus-wide fitting and record library semantics. In frozen embedding trials retain checkpoint, pooling, precision and dimensions. Fine-tuning updates encoder parameters and carries its own fit budget. Use the same input boundary for both and report divergence in truncation by class and length. [Models](MODEL_SELECTION_PROTOCOL.md)
