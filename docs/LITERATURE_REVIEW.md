# Literature review

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

## Detection and deployment
PromptShield evaluates practical operating points with stringent false-positive budgets and compares pretrained detectors. Its open manuscript tables motivate evaluation at a frozen threshold with separate realized FPR reporting. [Jacob et al.](https://arxiv.org/html/2501.15145v2)

Akinrele and Gowda already compare sparse and Transformer detectors under multiple OOD and deployment regimes. The proceedings abstract establishes direct overlap. BERM also frames runtime overhead as a research problem, using host model representations. Claims about their exact runtime coverage require full-text extraction. [Akinrele and Gowda](https://proceedings.mlr.press/v348/akinrele26a.html) · [Guo et al.](https://ijcai.org/proceedings/2026/68)

## Robustness and generalization
InjecGuard motivates a benign hard-negative endpoint, and Fomin's preprint motivates source-held-out evaluation and shortcut checks. The latter assesses a broader malicious-prompt construct. [Li and Liu](https://arxiv.org/abs/2410.22770) · [Fomin](https://arxiv.org/abs/2602.14161)

USENIX Security and InjecAgent evaluate application-level security outcomes. Their attack-success endpoints inform construct boundaries for this offline detector study. [Liu et al.](https://www.usenix.org/conference/usenixsecurity24/presentation/liu-yupei) · [Zhan et al.](https://aclanthology.org/2024.findings-acl.624/)

## Evidence synthesis
Use [the extraction matrix](references/literature_matrix.csv) for source types and evidence depth and [the gap analysis](RESEARCH_GAP_ANALYSIS.md) for inference. Reporting and artifact release follow the transparency principles in the NeurIPS reproducibility program report. [Pineau et al.](https://jmlr.org/papers/v22/20-303.html)
