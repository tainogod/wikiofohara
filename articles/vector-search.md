# Vector Search Finds Similar Items but Requires Relevance and Access Checks

*Compare exact and approximate nearest-neighbor retrieval, evaluate filtered recall, and keep source identity, permissions, and document freshness attached to results.*

**By Wiki of Ohara Editorial · Published 2026-11-29T00:25:24-08:00**

![A query becomes an embedding, passes authorization and nearest-neighbor search, then resolves ranked candidates to accessible source records](../media/diagrams/vector-search-feature.svg)

*Figure 1. A vector index ranks candidates; the application must still verify source and access context. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of Malkov and Yashunin (2020), pgvector (n.d.), and OWASP (2025); no query was run.*

Vector search ranks records by the distance or similarity between numerical representations of a query and stored items. In AI applications those representations are often embeddings of passages, images, or code. A nearby vector is a candidate for inspection, not a factual answer or evidence that the user may see its source. The quality of the result depends on the embedding model, distance function, index, filters, corpus, and evaluation task.

This distinction is important in a retrieval-augmented application. A passage can resemble a question while containing an obsolete policy, the wrong incident ID, or another tenant's confidential data. An approximate index may omit a relevant passage to save search time. A generator can turn those retrieval errors into a confident answer unless the application checks source identity, revision, authorization, and evidence sufficiency.

This article compares exact and approximate search, explains a hybrid retrieval example, and describes how to measure recall and filtered behavior. It also covers updates and security boundaries around a derived index. The cited research and implementation documentation were checked; no corpus, index, or live retrieval service was tested for this revision.

## Choose an Embedding and Define the Distance Function

An embedding model maps an item into a vector whose geometry is intended to preserve task-relevant similarity. The query and candidate vectors must be generated with compatible preprocessing, model version, and dimensions. A model upgrade can move vectors into a different space, so mixing old and new vectors without a migration plan may degrade ranking. Record the exact embedding model and data transformation used for every index version.

Distance choice affects ordering. Cosine similarity compares orientation, inner product uses a dot product, and Euclidean distance measures geometric separation. Normalization can make cosine and inner-product rankings related under specific conditions, but a system must document whether and where normalization occurs. Scores from different models or transformations should not be treated as directly comparable thresholds without measurement on the application data.

The index stores more than floating-point values in an operational system. Each vector needs a stable source ID, revision, chunk boundaries, owner or tenant, access labels, and deletion state. The source repository remains authoritative; the vector index is a derived structure. When a result is shown, the application should confirm that the cited source still exists and that the current user can access it.

## Compare Exact Search With Approximate Indexes

Exact nearest-neighbor search scores the query against all eligible candidates and selects the top results. Its result can serve as a reference for measuring approximate recall, although latency may be unacceptable at larger scale. Approximate nearest-neighbor (ANN) indexes organize or compress vectors to reduce work while possibly missing some true nearest neighbors. Johnson, Douze, and Jégou (2017) studied exact and approximate GPU similarity-search designs, while Malkov and Yashunin (2020) described a multilayer graph approach called HNSW.

Index families have different tradeoffs. HNSW navigates a graph of nearby vectors; inverted-file approaches search selected partitions; compressed representations can reduce storage or search cost. pgvector's documentation supports exact search by default and optional HNSW and IVFFlat indexes, with explicit speed, recall, build-time, and memory tradeoffs (pgvector, n.d.). These product-specific observations are not universal benchmarks for every dataset or deployment.

Choose index settings with an exact baseline on representative queries. Measure recall at the candidate cutoff, median and tail latency, memory, build time, update behavior, and behavior under filters. A reranker cannot recover a relevant source that the first stage failed to retrieve. A fast result that misses a critical policy document may be worse than a slower one that meets the task's evidence needs.

![Index comparison shows exact scoring against all eligible items and approximate graph or partition paths with measured recall](../media/diagrams/vector-search-indexes.svg)

*Figure 2. Approximate indexes reduce candidate work by accepting a recall tradeoff. Credit: Wiki of Ohara Editorial, original diagram. Provenance: conceptual comparison based on Johnson et al. (2017), Malkov and Yashunin (2020), and pgvector (n.d.); no performance measurement is depicted.*

## Combine Semantic Retrieval With Exact Identifiers

Consider a fictional incident archive. A user asks for incident `INC-4821`, while a nearby incident `INC-4827` describes a similar outage. Semantic vector search might rank the wrong incident highly because the narratives overlap. An exact identifier or metadata lookup should lead this request, with vector search used to find related explanation after the target record is identified. This is a proposed retrieval design, not a query run for the wiki.

A different question asks how a service was restored after database failover. Several passages may be relevant: timeline, rollback decision, and post-recovery validation. Semantic retrieval can propose candidates, and a keyword search can capture names, codes, and exact phrases. The application can merge and rerank those candidates, then retrieve the source text and stable revision for citation. If the source corpus lacks the answer, it should be able to return insufficient evidence rather than a plausible neighboring event.

Evaluate the whole pipeline on labeled queries that include both kinds. Include near-miss identifiers, outdated versions, absent answers, and documents with similar language but different scope. Measure candidate recall before reranking, final ranking quality, authorization failures, citation correctness, and latency. Keep a held-out set so index tuning does not turn the final evaluation into a repeated development test.

## Enforce Authorization and Keep the Index Fresh

Apply access policy at a point that yields enough eligible candidates. Fetching globally nearest vectors and discarding unauthorized hits afterward may leave fewer than the requested number of results, especially in a multi-tenant index. pgvector documents that filters interact with approximate scans and provides options that can scan further for enough qualifying results (pgvector, n.d.). The precise design depends on the database and permission model; test it with tenant distributions that resemble production.

Authorization must also be checked when resolving a vector back to its source. A stale access label in the index should not grant access after a document's permission changes. OWASP's vector and embedding weakness guidance warns that embedding stores can expose sensitive material when access boundaries are weak (OWASP GenAI Security Project, 2025). Test cross-tenant reads, deletions, and permission changes with actual principals, not only a shared administrator account.

Treat freshness as a measurable property. A source update should replace or invalidate old chunks; deletion should remove or suppress both source text and vectors, including cached results. Track ingestion failures, orphaned vector IDs, source revision mismatches, and index rebuilds. A search system that returns convincing but obsolete policy text can mislead users without producing an obvious error.

![Authorization and freshness checks surround approximate candidate retrieval before a source passage is presented](../media/diagrams/vector-search-boundaries.svg)

*Figure 3. Candidate ranking does not grant permission or establish source currency. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original control flow informed by pgvector (n.d.) and OWASP (2025); no access test was performed.*

## Measure a Search Configuration Before Using It for Answers

Build an authorized sample corpus and calculate an exact-search reference under the chosen distance function. Run approximate configurations over the same vectors and labeled queries, then compare recall at several cutoffs with latency and memory. Repeat with the application's real access filters, because an index that performs well without them may return too few eligible candidates. Record index version, parameters, embedding model, corpus revision, and hardware.

Test ingestion and retrieval end to end for a new source, an edited source, a deleted source, and a permission change. Confirm the returned passage and citation refer to the correct source revision. Compare an identifier query with a semantic question to ensure the query path matches the information need. Do not claim a retrieval improvement from one anecdotal answer; measure a defined query set and report failures.

The [embeddings](embeddings.md) article covers how vector representations are produced, while [retrieval-augmented generation](retrieval-augmented-generation.md) covers their use in a broader answer pipeline. [RAG security](rag-security.md) addresses the risks of untrusted or unauthorized retrieved content. Vector search supplies candidates to those systems; their answer quality and safety still depend on subsequent source and policy checks.

## What's Next?

For one corpus, pin the embedding model and distance function, then create an exact reference set with labeled queries. Compare at least one approximate index at the intended candidate cutoff and under actual access filters. Keep latency, recall, build cost, and memory results together rather than choosing an index from a vendor demonstration.

Then test source updates, deletions, and cross-tenant permissions from ingestion through final citation. Record the index, corpus, and source revisions that produced each observed result. This article was checked against primary research and implementation documentation, but no live search, access-control, or independent technical review was completed.

## Related Articles

- [Embeddings](embeddings.md) — numerical representations used for retrieval.
- [Retrieval-augmented generation](retrieval-augmented-generation.md) — using retrieved passages in generated answers.
- [RAG security](rag-security.md) — authorization and untrusted-content risks in retrieval pipelines.

## Sources and References

Johnson, J., Douze, M., & Jégou, H. (2017). *Billion-scale similarity search with GPUs.* arXiv. https://arxiv.org/abs/1702.08734

Malkov, Y. A., & Yashunin, D. A. (2020). Efficient and robust approximate nearest neighbor search using hierarchical navigable small world graphs. *IEEE Transactions on Pattern Analysis and Machine Intelligence, 42*(4), 824–836. https://doi.org/10.1109/TPAMI.2018.2889473

OWASP GenAI Security Project. (2025). *LLM08:2025 vector and embedding weaknesses.* https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/

pgvector. (n.d.). *README.* GitHub. https://github.com/pgvector/pgvector/blob/master/README.md

## About the Author

Wiki of Ohara Editorial prepared this researched draft from the cited primary research and project documentation. No individual author, credential, or independent reviewer is asserted. Independent technical review remains pending.
