# Literature review

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

## Detection and deployment
PromptShield evaluates practical operating points with stringent false-positive budgets and compares pretrained detectors. Its open manuscript tables motivate evaluation at a frozen threshold with separate realized FPR reporting. [Jacob et al.](https://arxiv.org/html/2501.15145v2)

Akinrele and Gowda already compare sparse and Transformer detectors under multiple OOD and deployment regimes. The open manuscript reports repeated ID splits, fixed OOD sets, canonical deduplication and development-only threshold selection. Its binary harmful-prompt construct includes jailbreak and harmful-request pools. BERM uses host representations and explicitly presents a latency–F1 frontier (Figure 1), so computational trade-off analysis is already established in this literature. [Akinrele and Gowda proceedings](https://proceedings.mlr.press/v348/akinrele26a.html) · [Open manuscript](https://arxiv.org/html/2605.26999) · [Guo et al.](https://ijcai.org/proceedings/2026/68)

## Robustness and generalization
InjecGuard motivates a benign hard-negative endpoint, and Fomin's preprint motivates source-held-out evaluation and shortcut checks. The latter assesses a broader malicious-prompt construct. [Li and Liu](https://arxiv.org/abs/2410.22770) · [Fomin](https://arxiv.org/abs/2602.14161)

USENIX Security and InjecAgent evaluate application-level security outcomes. Their attack-success endpoints inform construct boundaries for this offline detector study. [Liu et al.](https://www.usenix.org/conference/usenixsecurity24/presentation/liu-yupei) · [Zhan et al.](https://aclanthology.org/2024.findings-acl.624/)

## Evidence synthesis
Use [the extraction matrix](references/literature_matrix.csv) for source types and evidence depth and [the gap analysis](RESEARCH_GAP_ANALYSIS.md) for inference. Reporting and artifact release follow the transparency principles in the NeurIPS reproducibility program report. [Pineau et al.](https://jmlr.org/papers/v22/20-303.html)

## Phase 01.1 evidence update
Archival PIGuard establishes hard-negative over-defense as prior work. Its authorship and venue are recorded independently of the earlier InjecGuard preprint entry. See the [extended search](references/extended_search_log.csv) and [closest-work assessment](validation/CLOSEST_RELATED_WORKS_COMPARISON.md). [ACL PIGuard](https://aclanthology.org/2025.acl-long.1468/)
