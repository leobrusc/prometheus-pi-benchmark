# Closest related works comparison

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

## Evidence and versioning

Akinrele and Gowda, PMLR 348, pp. 12–30, 2026. Proceedings identity was verified and the public manuscript sections 3–7 were inspected. The linked proceedings PDF could not be parsed by the browser. Guo, Zhao and Wang, IJCAI 2026, pp. 599–607, DOI 10.24963/ijcai.2026/68. The publisher's complete text extraction supplied Sections 3–4 and Figures/Tables; its formatting may differ from the PDF. Jacob et al., ACM CODASPY 2025, DOI 10.1145/3714393.3726501, was inspected through its university repository and open manuscript. In this table, “unverified” identifies evidence that could not be established from inspected material.

| Dimension | Akinrele and Gowda | BERM | PromptShield |
| --- | --- | --- | --- |
| Research problem | Detector effectiveness across deployment regimes | Low marginal cost of detecting injection using host representations | Operationally useful detection at low false alarm rates |
| Threat model | Binary harmful prompt construct mixes injection and jailbreak/harm inputs | Input-level injection detector using host prefill | Attempts to manipulate LLM-integrated tasks |
| Provenance | AdvBench, JailbreakBench, deepset; several separate OOD sources | SafeGuard, Jailbreak Classification, deepset, PromptShield in the reported evaluations | Curated conversational and application-structured prompts |
| Partitioning | Three resampled ID splits with fixed OOD sets | Source test partition plus distinct unseen corpora; few-shot subset | Supplied train, validation and test partitions |
| Leakage intervention | Canonicalization, deduplication and conflict screening across partitions | Source separation reported; semantic group isolation unverified | Source curation documented; comprehensive cross-source groups unverified |
| Architectures | Lexical, shallow, contextual and hybrid detectors, plus external guard | In-situ scoring on several host LLMs, plus standalone guards | Fine-tuned Llama and other pretrained guard baselines |
| Representations | Sparse lexical, semantic and interpretable structural signals | Hidden prefill states and benign subspace scoring | Tokenized pretrained model representations |
| Hardware | Matched CPU benchmark unverified | Same GPU for baseline timing; CPU claims unsupported | Comparable CPU profiling unverified |
| End-to-end cost | No latency measurement found in inspected manuscript | GFLOPs and marginal inference latency in Table 1; standalone P95/RSS unverified | Parameter counts across detectors; matched CPU P95 and RSS unverified |
| FPR constraint | Low-FPR operating metrics and threshold sensitivity | FPR appears in transfer analyses; formal constraint unverified | Compares TPR across low-FPR operating points |
| Threshold selection | Development constraints and frozen OOD thresholds | Scoring specified; equivalence to independent constrained calibration unverified | Operating curve comparisons; equivalent locked compliance verification unverified |
| Robustness | Regime/slice analysis | Unforeseen source performance interpreted as robustness | Curated deployment scenarios; comparable fixed paired-text experiment unverified |
| OOD generalization | Separate standard, hard-negative and broader harmful-prompt regimes | Unforeseen source results and transfer tables | Diverse application settings and training sources; matched LODO unverified |
| Uncertainty | Variation across splits sharing OOD sets | Equivalent joint uncertainty bands unverified | Formal equivalent joint bounds unverified |
| Pareto | Equivalent decision procedure unverified | Explicit latency–F1 frontier in Figure 1 | Equivalent Pareto analysis unverified |
| Deployment constraints | Ranking versus deployment operating thresholds | GPU marginal latency for host-based deployment | Low false-positive operating targets |
| Reproducibility | Proceedings link code and detail datasets and splits | Text details training, evaluation and measured costs; artifact availability unverified | Author benchmark card and open manuscript |
| Limitations | Mixed outcome construct and shared OOD cases across repeats | Host coupling prevents direct comparison to standalone CPU resource costs | Threshold curves and model size cannot establish paired CPU feasibility |

[Proceedings](https://proceedings.mlr.press/v348/akinrele26a.html) · [Akinrele and Gowda manuscript](https://arxiv.org/html/2605.26999) · [BERM proceedings and text](https://ijcai.org/proceedings/2026/68) · [PromptShield author manuscript](https://arxiv.org/html/2501.15145v2) · [PromptShield university record](https://escholarship.org/uc/item/9k36f725)

## Adjacent evidence

Backward exploration from BERM Table 1 and its references identified the archival PIGuard paper, which establishes hard-negative over-defense as a prior contribution. Forward exploration from PromptShield used full-title discovery and verified that BERM's source transfer table includes PromptShield. Ranked discovery also surfaced recent CPU/runtime evaluations, including a healthcare preprint whose full PDF returned HTTP 403 and community benchmarks. These limit priority claims and remain outside the detailed comparison where provenance or scope could not be verified. A citation index with enumerable forward results was unavailable. [PIGuard](https://aclanthology.org/2025.acl-long.1468/) · [BERM](https://ijcai.org/proceedings/2026/68) · [Healthcare preprint](https://doi.org/10.64898/2026.06.04.26354950)
