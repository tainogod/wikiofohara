# Hybrid Search Combines Exact Terms and Semantic Matches for Better Retrieval

*Lexical and vector retrieval find different evidence; rank fusion, access filters, and measured relevance determine whether their combination helps users.*

**By Wiki of Ohara Editorial · Published 2026-12-11T12:07:40-08:00**

![A query branches into keyword and vector retrieval and joins at rank fusion](../media/diagrams/hybrid-search-feature.svg)

*Figure 1. Two retrieval paths contribute candidates to one ranked result list. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Conceptual architecture based on Microsoft Azure AI Search and OpenSearch documentation; no production index is depicted.*

Hybrid search runs more than one retrieval method for the same information need and combines their results. In a common design, a lexical index scores documents by terms while a vector index finds nearby representations of meaning. The methods can recover different relevant documents, so a fused list may be more useful than either list alone (Microsoft, n.d.-a; OpenSearch, n.d.).

The distinction matters when a query contains both exact identifiers and ordinary language. A lexical search can preserve a product code, error string, or quoted phrase; a vector search can retrieve a passage that describes the same idea using different words. Neither method proves that a result answers the question, and combining two weak rankings does not automatically create a strong one.

This article explains candidate generation, reciprocal rank fusion, filters, evaluation, and operational limits for practitioners building search or retrieval-augmented generation systems. The examples are illustrative and use a small invented document set. Primary vendor documentation and the original rank-fusion paper were checked on December 11, 2026; no hosted search service was provisioned for this entry.

## Why Two Retrieval Paths Find Different Evidence

Lexical retrieval compares query terms with indexed text. Modern search engines commonly use BM25 to rank matches according to term frequency, document length, and term rarity. A rare advisory identifier can therefore be a strong lexical signal, while a paraphrase with few shared terms may never enter the candidate list. Tokenization, stemming, field selection, and analyzers change what counts as a match (Microsoft, n.d.-a).

Vector retrieval maps a query and documents into embeddings and compares their positions under a configured similarity measure. It can retrieve descriptions that use related language, even when they do not share exact words. The representation also loses or blurs distinctions; numbers, names, versions, and negation can be especially important in a technical corpus. An embedding match is a candidate for inspection, not proof of factual equivalence.

The two indexes must refer to the same stable document identity if their results are to be fused. A document may have separate title, body, and vector fields, but the retrieval layer needs a common key for deduplication. Reindexing must preserve access labels and version information as well as content. Otherwise a fused result may point to stale text or cross a permission boundary.

## Combine Ranked Candidates Without Comparing Raw Scores

A hybrid request can execute a text query and one or more vector queries in parallel, then merge their candidate lists. Microsoft documents this pattern for Azure AI Search and uses reciprocal rank fusion, or RRF, for the merge (Microsoft, n.d.-b). OpenSearch likewise offers a rank-based processor for hybrid queries (OpenSearch, n.d.). A system may choose another fusion rule, but its inputs and tie handling should be documented.

RRF assigns each candidate a contribution based on its position in each list: **score(d) = Σ 1/(k + rank(d))** over lists in which document *d* appears. A document absent from a list contributes zero from that list. The constant *k* dampens the influence of very high ranks; it is a configuration parameter, not the number of vector neighbors. Cormack, Clarke, and Büttcher (2009) introduced the method for combining independent rankings.

Consider three selected documents, A, B, and C, from an invented corpus of at least five. If A ranks first in lexical retrieval and fifth in vector retrieval, while B ranks fifth and first, their two-list RRF contributions tie when both lists use the same constant. C, ranked second in both lists, outranks both when the rank constant is 60 because it is consistently strong. This arithmetic illustrates the method; it is not a measured relevance result or a claim that C is actually the best answer.

![Ranks from two candidate lists contribute reciprocal values to a fused order](../media/diagrams/hybrid-search-fusion.svg)

*Figure 2. Rank fusion rewards evidence appearing across lists without comparing BM25 and vector score magnitudes. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Formula from Cormack et al. (2009), interpreted with invented ranks; arithmetic checked separately.*

## Control Candidate Depth, Filters, and Reranking

Fusion can only rank candidates that a retriever supplies. If the lexical side returns five documents and the vector side returns fifty, relevant exact matches beyond the lexical cutoff cannot be recovered by fusion. Candidate depth therefore affects recall, latency, and cost. Microsoft exposes text-recall and vector-query controls that change how many candidates enter the RRF stage (Microsoft, n.d.-b).

Authorization filters must apply to every retrieval path before results reach the fusion layer or a model. A tenant filter on the keyword query alone leaves the vector query able to surface another tenant's content. Filtering only the final displayed list may still expose unauthorized text to intermediate processing or logs. Treat access control as a property of the retrieval operation, then test each branch with identities that should see different corpora.

A reranker may inspect the top fused candidates and assign a second relevance score. This can help when a short title match outranks a passage with the actual answer, but it adds latency and another failure mode. Azure AI Search reports semantic reranker scores separately from RRF scores (Microsoft, n.d.-c). A reranker should never be used to repair missing access filters or to imply that a cited answer is supported by a source.

## Measure Relevance and Identify Failure Modes

Build a small judgment set from real user questions and known relevant documents before tuning. Include exact identifiers, paraphrases, ambiguous terms, and queries with no answer. Compare lexical-only, vector-only, and hybrid results at fixed candidate depths using measures such as recall at *k* and nDCG at *k*. Record the corpus version, embedding model, analyzer settings, fusion constant, and filter policy so a later comparison remains meaningful.

RRF discards raw score margins. That is useful when scores have incompatible scales, but it can lose information when one retriever has an overwhelmingly strong first match and weak remaining candidates. OpenSearch documents both rank-based RRF and score-normalization approaches, with different tuning and relevance tradeoffs (OpenSearch, n.d.). Selection should follow representative judgments rather than a universal claim that either method always wins.

Freshness and duplication can distort evaluation. A recently updated procedure may be split into old and new chunks, giving one answer several opportunities to rank. A security advisory with many mirrored copies can crowd out a primary source. Canonical document IDs, version-aware indexing, source priority, and deduplication rules should be inspected alongside relevance scores.

![A decision matrix compares exact-match, paraphrase, access, and no-answer cases](../media/diagrams/hybrid-search-evaluation.svg)

*Figure 3. Evaluation includes retrieval quality and authorization, not just a visually plausible ranked list. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Original proposed test matrix informed by vendor retrieval documentation; no benchmark was run.*

## Deploy a Reviewable Retrieval Pipeline

Document the path from query parsing through text analysis, embedding generation, candidate retrieval, filtering, fusion, optional reranking, and citation. Each stage should expose enough trace data to explain why a document was eligible and where it ranked. Store identifiers and scores with care: query text and retrieved snippets may contain sensitive information. A concise trace is more useful than a raw dump that nobody can safely review.

For a fictional internal operations wiki, search for a specific error code paired with a plain-language symptom. Lexical retrieval may find the exact error in a runbook; vector retrieval may find a troubleshooting note that uses a different term. Fuse the authorized candidates and show the source title, version, and passage to the reader. This is a design example only; no organization or deployed search result is being reported.

When hybrid search feeds a language model, keep answer grounding separate from retrieval ranking. A high RRF rank identifies a promising passage, not a verified citation. Check whether the cited span supports each material claim and whether the source is current and authorized. The related [RAG citation grounding](rag-citation-grounding.md) and [retrieval access control](retrieval-access-control.md) entries address those later boundaries.

## What's Next?

Start with a representative query set and record what lexical search misses, what vector search misses, and which results users actually judge relevant. Add hybrid fusion with equal candidate depth as a controlled baseline, then tune depth, weighting, or reranking only when the evidence shows a specific failure. Repeat the comparison when the corpus, analyzer, or embedding model changes.

Validate access filters on every query branch before using the pipeline with sensitive content. This entry is a researched draft based on checked primary sources and an arithmetic example; it has no live deployment test or independent technical review. Treat any improvement claim as local to a measured corpus and query set.

## Related Articles

- [Vector search](vector-search.md)
- [Retrieval reranking](retrieval-reranking.md)
- [RAG citation grounding](rag-citation-grounding.md)

## Sources and References

Cormack, G. V., Clarke, C. L. A., & Büttcher, S. (2009). Reciprocal rank fusion outperforms Condorcet and individual rank learning methods. *Proceedings of the 32nd International ACM SIGIR Conference on Research and Development in Information Retrieval*, 758–759. https://doi.org/10.1145/1571941.1572114

Microsoft. (n.d.-a). *Relevance scoring in hybrid search using reciprocal rank fusion*. Microsoft Learn. https://learn.microsoft.com/en-us/azure/search/hybrid-search-ranking

Microsoft. (n.d.-b). *Create a hybrid query in Azure AI Search*. Microsoft Learn. https://learn.microsoft.com/en-us/azure/search/hybrid-search-how-to-query

Microsoft. (n.d.-c). *Semantic ranking overview*. Microsoft Learn. https://learn.microsoft.com/en-us/azure/search/semantic-ranking

OpenSearch. (n.d.). *Reciprocal rank fusion*. OpenSearch Documentation. https://docs.opensearch.org/latest/vector-search/ai-search/hybrid-search/rrf/

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
