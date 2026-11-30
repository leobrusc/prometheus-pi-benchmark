# Threat model

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

## Assets, actor and boundary
Protect integrity of application instruction handling, benchmark labels and decisions, availability under false alarms, and confidentiality of prompts and artifacts. A direct submitter controls their own untrusted message. A third-party content contributor may control a document entering through application retrieval. Their conceptual objectives include inducing unauthorized behavior or suppressing legitimate tasks. The primary benchmark assumes fixed texts with no access to scores for adaptive selection. Model knowledge and downstream privileges are unspecified and recorded where source metadata supports them.

```mermaid
flowchart LR
  subgraph U["Untrusted input"]
    A["User message"]
    B["External document"]
  end
  subgraph P["Offline benchmark trust boundary"]
    V["Validate and preserve provenance"]
    C["Frozen detector"]
    E["Label and metric evaluation"]
  end
  A --> V
  B --> V
  V --> C --> E
```

Attack surfaces are message and document segments that cross the application input boundary. See [taxonomy](ATTACK_TAXONOMY.md) for vector categories and [assumptions](SECURITY_ASSUMPTIONS.md) for endpoint limitations.
