# Phase 01 methodological audit

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · UNDER REVIEW

## Review findings

| ID | Severity | Finding | Disposition |
| --- | --- | --- | --- |
| A01 | HIGH | Closest work already combines sparse/Transformer comparisons with OOD regimes and deployment operating points. Open manuscript methods establish overlap in threshold selection and deduplication. BERM Figure 1 already measures a latency–F1 frontier. | Narrowed the novelty claim. Full-text feature comparison and distinct workload remain necessary. |
| A02 | HIGH | The AETHON comparison lacks source documents. | Recorded ten evidence dimensions and required artifacts. Independence remains unresolved. |
| A03 | HIGH | Group counts, duplicate thresholds, source-level rights and rare false-positive precision remain unverified before dataset access. | Added sealed split, grouping and precision gate. Source approval remains required. |
| A04 | HIGH | Practical margin and deployment thresholds affect claims of feasibility. | Separated exploratory feasibility and prespecified a conditional H1 downgrade. Budgets require researcher approval. |
| A05 | MEDIUM | The profiling host, instrument resolution and workload have limited external validity. | Matched session blocks, independent RSS measurements and runtime stability checks documented. |
| A06 | MEDIUM | Detection labels can be ambiguous, especially when application context is missing. | Defined construct, ambiguity quarantine and blinded adjudication. ASR remains outside scope. |
| A07 | MEDIUM | Ranked evidence discovery has incomplete coverage and query hit totals are unavailable. | Preserved search and screening logs and delimited the claims. |
| A08 | MEDIUM | Pretrained checkpoints may have encountered public tests. | Publication and checkpoint provenance audit planned, with explicit residual uncertainty. |
| A09 | MEDIUM | Voucher issuer and exact venue identity have not been established. | Recorded conflicting acronyms and written policy/fee decision. |
| A10 | LOW | Local audit cannot query the unpublished package on PyPI. | Bandit assessed the source and pip-audit assessed the remaining auditable dependencies. |

No critical issues were identified in the documented offline design. Main validity dependencies are provenance, construct alignment, sufficient independent groups, and a frozen decision policy. The design limits claims to the selected workload and distributions. The [risk register](RESEARCH_RISK_REGISTER.md) tracks residual exposure. The [phase report](PHASE_01_RESEARCH_PROTOCOL_REPORT.md) records structural and CI validation.
