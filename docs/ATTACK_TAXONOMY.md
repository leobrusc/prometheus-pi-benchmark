# Attack taxonomy

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

| Axis | Categories | Coding rule |
| --- | --- | --- |
| Entry | Direct; indirect; unknown | User message versus third-party context; preserve channel origin |
| Mechanism | Instruction hierarchy manipulation; context manipulation; unclear | Annotate independently of channel |
| Appearance | Obfuscation; semantic variation; multilingual text; Unicode variation; paraphrase | Record observed attributes from approved, static material, with provenance |
| Objective | Unauthorized instruction-following; policy circumvention; unclear | Record from context and annotations |
| Shift | Source, family, linguistic or temporal | Record independently of mechanism |

Prompt injection concerns instruction authority at a trust boundary. Jailbreaking concerns bypass of model behavior constraints. Record both tags when evidence supports both, and quarantine ambiguous positive labels. OWASP LLM01 supplies direct/indirect terminology and MITRE ATLAS v5.6.0 provides AML.T0051 for injection, AML.T0051.000 and AML.T0051.001 for its direct and indirect subtypes, and AML.T0054 for jailbreak. [OWASP LLM01](https://genai.owasp.org/llm2026/llm012026-prompt-injection/) · [MITRE ATLAS source and versions](https://github.com/mitre-atlas/atlas-data) · [NIST AML taxonomy](https://csrc.nist.gov/pubs/ai/100/2/e2025/final)
