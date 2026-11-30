# AETHON–PROMETHEUS comparison matrix

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

Page numbers are the thesis's printed pages. Entries summarize the method and scope needed for the independence decision.

| Dimension | AETHON evidence summary | PROMETHEUS | Relationship | Thesis locator |
| --- | --- | --- | --- | --- |
| Objectives | Deterministic controls plus evaluation of sensor security, utility, latency and transfer | Standalone CPU detection and decision feasibility | PARTIAL OVERLAP | §§1.6–1.8, p. 29 |
| Research questions | Sensor transfer, over-defense and architecture-level latency/utility | RQ1–RQ6 include transfer, FPR and cost | SUBSTANTIAL OVERLAP | §6.2, p. 76; Table 6.2, p. 82 |
| Hypotheses | Detector effectiveness plus audit, mitigation and governance hypotheses | Paired recall contrast at frozen thresholds | PARTIAL OVERLAP | §1.5, pp. 28–29; §6.14, p. 81 |
| Contributions | Architecture and detector evidence; prospective detector closure | Incremental detector feasibility extension | PARTIAL OVERLAP | §1.8, p. 29; §§9.1, 9.7–9.10.1, pp. 106, 109–110 |
| Architecture | Sensor within a deterministic control plane | Standalone offline detector benchmark | DISTINCT | §§5.1–5.4, pp. 66–67 |
| Threat model | System authority, untrusted input and downstream impact | Detection at a text trust boundary | COMPLEMENTARY | Ch. 4, pp. 60–64 |
| Dataset inventory | Multiple historical detector corpora and a benign challenge slice | Public data candidates include shared source lineage | PARTIAL OVERLAP | §6.4, pp. 77–78; Table 6.1, p. 78; §6.15, p. 82 |
| Classifier inventory | Heuristic, sparse linear and external guard comparisons at different evidence levels | Sparse, frozen encoder and compact fine-tuned comparisons | PARTIAL OVERLAP | §§6.5–6.8, pp. 78–79; §§7.6, 7.17, pp. 91, 96 |
| Experimental design | Historical detector audit with grouped nested selection and source comparisons | Prospective grouped verification and matched profiling | PARTIAL OVERLAP | §§6.1–6.8, pp. 76–79; §9.10.1, p. 110 |
| Metrics | Detector recall, FPR, ranking metrics and latency percentiles | Shared detector metrics plus resource and feasibility measures | SUBSTANTIAL OVERLAP | §§6.7, 6.17–6.19, pp. 79, 83–84; §7.13, p. 94 |
| Statistical methodology | Grouped validation and stratified uncertainty planning | Paired groups, exact rare-event and simultaneous feasibility bounds | PARTIAL OVERLAP | §§6.8, 6.19, pp. 79, 84 |
| Results and artifacts | Existing detector, per-source, latency and reproducibility evidence | No PROMETHEUS experimental evidence produced; reuse lineage open | PARTIAL OVERLAP | §6.12, p. 80; Ch. 7, pp. 88–97 |
| Publication inventory | Thesis distinguishes published, accepted and unverified or working outputs | Provisional separate submission; manuscript-level claims still to reconcile | INSUFFICIENT EVIDENCE | Appendix B, §§B.1–B.3, pp. 119–120 |

Shared public datasets and standard metrics are weak in isolation. The principal conflict is their combination with the same detector-centered claims and a prospective detector-validation roadmap. [Verdict](AETHON_INDEPENDENCE_ASSESSMENT.md)
