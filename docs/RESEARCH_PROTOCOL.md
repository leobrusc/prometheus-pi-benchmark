# Master research protocol

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

## 1. Executive Summary

Compare sparse and compact contextual pipelines under shared data and CPU conditions. Scope includes fixed-text robustness and transfer.

## 2. Research Background

Use practical operating points, hard-negative evaluation and source-aware transfer evidence. [Literature review](LITERATURE_REVIEW.md)

## 3. Problem Statement

Measure how detection quality changes with compute, domain and operating constraints.

## 4. Literature Review Summary

Targeted primary-source review uses dated searches, extraction and screening records. [Review protocol](LITERATURE_REVIEW_PROTOCOL.md)

## 5. Research Gap

A controlled CPU, group-isolated and uncertainty-aware comparison is proposed pending close-prior validation. [Gap analysis](RESEARCH_GAP_ANALYSIS.md)

## 6. Scientific Objectives

Estimate detection differences, quantify full pipeline resources and characterize robustness, transfer and scenario feasibility.

## 7. Research Questions

Six questions span detection, compute, trade-offs, robustness, transfer and feasibility. [Questions](RESEARCH_QUESTIONS.md)

## 8. Hypotheses

One two-sided confirmatory recall contrast. RQ2–RQ6 are exploratory. [Hypotheses](HYPOTHESES.md)

## 9. Threat Model

Offline binary interpretation of untrusted text at a documented trust boundary. [Threat model](THREAT_MODEL.md)

## 10. Dataset Methodology

Source registry, documented label mappings, deduplication and sealed group splits. [Dataset specification](DATASET_SPECIFICATION.md)

## 11. Model Selection

Sparse and contextual classifiers and simple baselines under matched controls. [Model selection](MODEL_SELECTION_PROTOCOL.md)

## 12. Experimental Design

Select by development AP, calibrate on disjoint development groups and freeze. [Experimental protocol](EXPERIMENTAL_PROTOCOL.md)

## 13. Evaluation Metrics

Primary attack recall with realized FPR and warm CPU pipeline P95. Secondary metrics diagnose errors, ranking and operational costs. [Traceability](RESEARCH_TRACEABILITY_MATRIX.md)

## 14. Computational Profiling

Pair CPU session blocks and independently record cold, warm and memory workloads. [Profiling](COMPUTATIONAL_PROFILING_PROTOCOL.md)

## 15. Robustness Evaluation

Paired approved static records conditional on semantic and label preservation. [Robustness](ROBUSTNESS_EVALUATION_PROTOCOL.md)

## 16. Generalization Evaluation

Source, family and supported linguistic or temporal holds. [Generalization](GENERALIZATION_PROTOCOL.md)

## 17. Statistical Analysis

Conditional paired group inference, precision gate and stratified exploratory reporting. [Statistics](STATISTICAL_ANALYSIS_PLAN.md)

## 18. Multiobjective Analysis

Use nondominance and simultaneous scenario feasibility bounds. [Multiobjective protocol](MULTIOBJECTIVE_ANALYSIS_PROTOCOL.md)

## 19. Reproducibility

Lock runtime and source artifacts, log runs and verify identifiers. [Reproducibility](REPRODUCIBILITY.md)

## 20. Research Integrity

Document reuse, review separation from AETHON and maintain decision history. [Integrity](RESEARCH_INTEGRITY.md)

## 21. Threats to Validity

Control label, data, measurement and statistical threats and report residual scope. [Validity](THREATS_TO_VALIDITY.md)

## 22. Publication Strategy

Target June 2027 subject to evidence and verified venue terms. [Publication](PUBLICATION_STRATEGY.md)

## 23. Research Risks

Maintain explicit owners, decisions and residual risk. [Risk register](RESEARCH_RISK_REGISTER.md)

## 24. Acceptance Criteria

Use the 34-item acceptance ledger in the phase report and require explicit investigator approval. [Phase report](PHASE_01_RESEARCH_PROTOCOL_REPORT.md)

## 25. Open Decisions

Approve the novelty framing, AETHON comparison, sources, exact workloads, margins, confidence targets, budgets and venue identity before dependent work.

## 26. References

See [BibTeX](references/references.bib) and [literature matrix](references/literature_matrix.csv).

## 27. Phase 01.1 revision
The earlier CPU benchmark proposal is refined to a replication and extension centered on decision uncertainty under explicit constraints. The existing working title remains provisional. One confirmatory comparison and five exploratory questions remain. A 1% FPR ceiling and 0.02 recall margin are proposed pending approval; rare-event adequacy and joint bounds govern operational claims. Scientific closure remains incomplete because the local AETHON review found substantive detector-claim overlap. Redesign and explicit approval are pending. [Phase 01.1 report](PHASE_01_1_SCIENTIFIC_VALIDATION_REPORT.md)

## 28. Phase 01.2 operational redesign candidate

The proposed primary object is reliability of fixed standalone CPU detectors under open-arrival load. OQ1 concerns a paired session-level burstiness contrast, and OQ2–OQ3 describe resource-constrained capacity and degradation. Earlier detector-centered hypotheses and configurations are retained as historical proposals and do not authorize operation under the redesigned protocol. The detector security gate remains essential. The redesign is under review, with AC-26 FAIL pending independent evidence and AC-34 PENDING. [Phase 01.2 report](PHASE_01_2_SCIENTIFIC_REDESIGN_REPORT.md) · [Workload design](validation/WORKLOAD_DESIGN_SPECIFICATION.md)
