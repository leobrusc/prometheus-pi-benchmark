# Research gap and proposed contribution

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

| ID | Evidence of prior coverage | Narrow remaining question |
| --- | --- | --- |
| G1 | PromptShield, BERM and the PMLR proceedings already address practical detection or efficiency. | Under matched data and workload, how much CPU latency and memory do sparse, frozen-encoder and fine-tuned detectors buy or cost at fixed security operating points? |
| G2 | InjecGuard, PMLR and Fomin address hard negatives and distribution changes. | How stable are locked decisions across deduplicated source/family holds and matched defensive text conditions for the same trained candidates? |
| G3 | PromptShield and PMLR address deployment-sensitive operating points. | Which configurations stay feasible under measured CPU constraints and joint uncertainty in detection and cost? |

The proposed contribution is a reproducible CPU experiment with complete pipeline costs, audited source grouping, frozen thresholds and uncertainty-aware Pareto comparisons. Existing work overlaps individual axes and some combinations. The nearest prior designs already include repeated splits, hard-negative OOD and development-only thresholds (Akinrele and Gowda, Sections 3–5), and an explicit detection latency–F1 frontier (BERM, Figure 1). The remaining claim is an inference about the combined design: CPU-only standalone pipelines, group-aware matches, resource measurements beyond latency and FPR-constrained joint uncertainty. A broader quantitative comparison across close work remains necessary before claiming priority. The cross-domain preprint was inspected for corpus overlap and evaluates heterogeneous detector ablations, including deepset and NotInject; keep those lineages explicit. [Open manuscript](https://arxiv.org/html/2605.26999) · [BERM](https://ijcai.org/proceedings/2026/68) · [Cross-domain study](https://arxiv.org/pdf/2604.18248) If a substantially equivalent design exists, recast as a reproducibility and external-validity study with a named novel workload or narrow the scope. [Review](LITERATURE_REVIEW.md) · [Traceability](RESEARCH_TRACEABILITY_MATRIX.md)

## Phase 01.1 evidence disposition
Closest-work extraction supports a narrowly scoped replication and extension. Prior work establishes FPR-sensitive evaluation and latency–F1 trade-offs. The extension is the joint uncertainty of security and complete standalone CPU costs in a prespecified deployment decision. [Novelty assessment](validation/SCIENTIFIC_NOVELTY_ASSESSMENT.md)
