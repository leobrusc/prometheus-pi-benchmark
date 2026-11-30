# Literature review protocol

PROMETHEUS · v0.1 · Created and revised 2026-11-30 · DRAFT

## Purpose and scope
Structured, targeted evidence review through 2026-11-30. The discovery corpus is a ranked web-index sample. Maintain a separate source-type stratum for peer-reviewed studies, preprints and official guidance.

## Search and decisions
[Search log](references/search_log.csv) records executed evidence queries, date, filters and logged counts. Discover via exact terms and combinations of prompt injection detection, indirect injection, lightweight classifiers, latency and cross-dataset transfer. For the next evidence refresh query these concepts alongside robustness, inference resources and Pareto efficiency in ACL Anthology, IEEE Xplore, ACM DL, Scopus, Web of Science, SpringerLink, ScienceDirect, arXiv, Google Scholar, Semantic Scholar, Crossref and OpenAlex where accessible. Record native query, date, filters, exported count and export hash.

Include original detector studies, benchmarks, directly relevant measurement methods and official taxonomies. Exclude secondary marketing, duplicate versions, generic safety classifiers with unresolvable outcomes, and records beyond cutoff. At title/abstract stage retain ambiguous close work for full text. Normalize DOI and title, reconcile authors and year, then merge preprint and proceedings under one ID. Track record decisions in the [screening ledger](references/screening_log.csv). Extract available endpoints, costs, limitations and evaluation scope into the [matrix](references/literature_matrix.csv). For abstract-only evidence restrict attribution to claims in that abstract.

## Limitations
A single reviewer screened selected surfaced items and followed primary records. No native bulk search or exhaustive export was performed. The web engine pooled and ranked results across queries and did not expose query totals. Direct Crossref retrieval was inaccessible and ACM DOI retrieval returned HTTP 403. Subscription database coverage and full-text extraction of close comparators remain open. Verification distinguishes checked source identity from evidence depth. A partial record lacks corroborated core metadata. An unverified record remains a lead and cannot establish a claim.
