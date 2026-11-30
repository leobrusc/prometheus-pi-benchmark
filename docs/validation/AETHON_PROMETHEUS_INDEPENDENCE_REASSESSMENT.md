# AETHON–PROMETHEUS independence reassessment

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Documentary basis and verdict

Read-only local consultation checked the thesis's detector latency evidence, experimental questions and roadmap against the Phase 01.1 comparison. Page numbers are printed thesis pages. The revised operational estimand and unit differ substantively from the historical detector benchmark. Shared detector classes, security endpoints, latency concepts and planned detector validation remain material overlaps. Independent evidence lineage and claim boundaries have yet to be demonstrated. **AC-26 remains FAIL for closure.** This is a viable redesign candidate, with a documentary route to reassessment.

| Dimension | AETHON documentary evidence | Proposed operational benchmark | Classification |
| --- | --- | --- | --- |
| Objectives | Deterministic architecture and assessment of security, utility and latency, §§1.6–1.8 p. 29 | Estimate reliable offered load for isolated CPU detector services | PARTIAL OVERLAP |
| Research questions | Detector transfer/over-defense and system security–utility–latency frontier, §6.2 p. 76 | How burstiness and CPU/memory limits change sustainable timely service | PARTIAL OVERLAP |
| Hypotheses | Detector effectiveness plus architectural mitigation and governance, §6.14 p. 81 | Fixed-rate workload contrast for deadline misses | DISTINCT |
| Units | Prompt records, detector conditions and application scenarios, §§6.3–6.5 pp. 76–78 | Independent fresh workload sessions, with separate provenance groups for security | DISTINCT |
| Evaluation datasets | Historical public-source cohorts and prospective holdout roadmap, Table 6.1 p. 78 and §9.10.1 p. 110 | Independent inert operational traces plus separately adjudicated security cohort | INSUFFICIENT EVIDENCE until manifests exist |
| Independent variables | Detector and architectural ablations, §6.5 p. 78 | Open arrival process, assigned CPU capacity, memory policy and in-flight limits | DISTINCT |
| Dependent variables | Detector FPR/recall and latency percentiles, §§6.7, 6.18 pp. 79, 83–84 | Deadline violations, timely goodput, backlog and feasible rate region; FPR/recall gates | PARTIAL OVERLAP |
| Experimental procedures | Historical detector-only profiling, nested grouped selection and limited service checks, §§6.8–6.10 pp. 79–80; §§7.13, 7.17 pp. 94, 96 | Randomized, blocked open-loop replay and deliberate saturation bracketing | DISTINCT for inspected scope |
| Statistical estimands | Detector outcome and latency across cases/conditions, §6.19 p. 84 and §7.13 p. 94 | Session-averaged all-arrival deadline miss probability and supported capacity bracket | DISTINCT |
| Scientific claims | Detection supports a deterministic security architecture; roadmap includes detector closure, §§9.1, 9.10.1 pp. 106, 110 | Capacity evidence conditional on fixed security policy and measured workload | COMPLEMENTARY |
| Expected contributions | Architecture and detector evidence, §§9.7–9.9 pp. 109–110 | Reproducible capacity envelope and reliability failure characterization under budget | COMPLEMENTARY |
| Threats to validity | Historical cohort overlap and limited prospective and application evidence, §§6.16, 7.17, 9.5.5 pp. 83, 96, 109 | Generator bottleneck, workload realism, session dependence and opaque checkpoint training | PARTIAL OVERLAP |

To reconsider AC-26, require a researcher-reviewed claim inventory mapped against thesis Chapters 6–7, §9.10.1 and Appendix B; independent workload and security manifests with lawful lineage; documented exclusion of thesis evaluation data and derivative groups; and evidence that the contribution survives without reusing thesis results, figures, code or splits. An explicitly linked extension is a distinct publication decision and does not confer an independence pass. This summary excludes confidential paths, unpublished numerical outcomes and source extracts. [Phase 01.1 comparison](AETHON_PROMETHEUS_COMPARISON_MATRIX.md) · [Provenance gate](DATASET_AND_PRETRAINING_PROVENANCE.md)
