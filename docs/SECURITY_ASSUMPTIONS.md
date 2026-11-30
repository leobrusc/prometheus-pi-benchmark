# Security assumptions and endpoints

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

Detection effectiveness is scored against adjudicated labels and fixed thresholds using data-only text. Attack success rate would require an independently specified application, task and privilege boundary, outcome definition, safe execution environment and denominator of valid attempts. Downstream security requires application-level evidence across permissions, decision enforcement, connected surfaces and failure modes. The latter endpoints are outside this benchmark.

Assume signed split and label manifests, trusted code and artifacts, known role/context wherever labels depend on origin, and offline scoring without tool invocation or network egress by input handlers. Exclude live-target testing, adaptive feedback, multi-turn agent actions, and modalities lacking annotation and runtime support. Text rendering and storage preserve provenance and prevent interpretation as commands. [Threat model](THREAT_MODEL.md)
