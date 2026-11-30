# Model selection protocol

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

| Family | Scientific role | Comparison rules |
| --- | --- | --- |
| Majority, stratified random, fixed keyword | Prevalence, chance and simple lexical references | Estimate prevalence on train. Freeze keyword policy from development only. Report discrete operating points |
| Logistic regression, multinomial naive Bayes, linear SVM | Sparse discriminative, generative and margin comparators | Use nonnegative input for NB. Continuous SVM margins support ranking and threshold selection |
| Random forest, XGBoost, LightGBM | Nonlinear comparators and resource stress cases | Require viable sparse interfaces and predeclared memory ceilings. XGBoost and LightGBM are conditional on dependency review |
| DistilBERT, MiniLM | Compact contextual pipelines | Pin checkpoints, license, tokenizer, length and precision. Train a classification head with full fine-tuning for the confirmatory family |
| Frozen compact encoder plus linear head | Intermediate deployment cost and representation control | Charge encoder and tokenizer cost per uncached request and identify caches separately |
| Published guard | External comparator if rights and overlap are documented | Describe unknown training overlap and separate from matched-data inference |

Shared data, group splits, seeds, objective and target CPU workload. Predefine pipeline-specific search spaces with common trial and CPU-time caps; report effective budget, invalid fits and pretrained cost asymmetry. Model-specific truncation, optimization and early stopping are selected within development. Resolve checkpoint availability and dependency changes after Phase 01 approval. [Candidate configuration](../configs/model_candidates.yaml) · [DistilBERT](https://arxiv.org/abs/1910.01108) · [MiniLM](https://arxiv.org/abs/2002.10957)
