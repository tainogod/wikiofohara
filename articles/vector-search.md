# Vector search

> **Last updated:** 2026-11-29 08:23 UTC · **Status:** Researched article · **Subject:** Information retrieval

**Vector search** retrieves records by comparing numerical representations of a query and candidate items. In AI applications, those representations are commonly [embeddings](embeddings.md) of text, images, or code. The search engine returns nearest candidates under a chosen distance measure. That result is a ranking, not a factual assertion. A passage can be close to a question because it discusses the same topic while giving the wrong answer or belonging to a user who cannot read it.

## Exact and approximate search

An exact search computes the score against every candidate and sorts the results. This is straightforward but can be expensive for a large corpus. Approximate nearest-neighbor (ANN) indexes trade some recall for lower latency and resource use. Different index families organize vectors differently; all need configuration and measurement on the actual distribution. Index build time, memory, update behavior, and filtering support matter alongside query latency. A vendor's million-vector demonstration is not a substitute for a test on the application's own data.

If the service uses cosine similarity, document whether vectors are normalized before indexing. If it uses Euclidean distance or inner product, record that too. Scores from different embedding models or preprocessing pipelines are generally not comparable. After a model upgrade, re-embed the corpus or maintain separate indexes until migration is complete. A mixed index can silently degrade retrieval without an obvious software error.

## Retrieval pipeline

The application authenticates the user, creates a query vector, applies access filters, searches the index, and reranks or merges candidates. It then retrieves the underlying source text and metadata for answer generation. Permission filtering must be designed with the index: fetching globally nearest results and discarding unauthorized ones afterward can leave too few valid candidates. In a multi-tenant system, test cross-tenant isolation directly (OWASP, 2025).

Keyword search remains valuable for identifiers, exact phrases, and names. A hybrid system can merge keyword and vector results, then use a reranker. Evaluate the whole pipeline with labeled queries: recall at k, ranking quality, latency, unauthorized-result rate, and citation accuracy in the generated answer. Include queries whose answer is absent from the corpus. A retrieval system should be able to return no evidence.

## Updates and security

### Example: exact identifier versus semantic similarity

A user asks for incident `INC-4821`. A vector search may return a nearby document about incident `INC-4827` because both describe the same outage. A keyword or metadata lookup on the exact identifier should lead this query, with vector search used only for related narrative. This is why a retrieval design needs query classification or hybrid search. The evaluation set should include identifiers differing by one character, near-duplicate titles, and documents that discuss the incident without being its authoritative record.

For a query such as “How did we restore the service after the database failover?”, semantic retrieval is more useful. The answer may require several passages: timeline, rollback decision, and verification. The system should return the source text and stable identifiers for each passage so the answer can cite them. If the relevant material is absent, returning a plausible neighboring incident is a failure; the application should surface insufficient evidence.

Attach document IDs, revisions, timestamps, and deletion state to vector records. A changed policy should replace its old chunks promptly. A deletion request must remove or invalidate both text and vectors, including copies in caches. Monitor index freshness and the number of failed ingestion jobs. Poisoned source material can be embedded and ranked like legitimate material, so source validation and editorial control still matter. A vector database is a data store requiring backup, encryption, access control, and security patching.

## References

Lewis, P., et al. (2020). *Retrieval-augmented generation for knowledge-intensive NLP tasks*. arXiv. https://arxiv.org/abs/2005.11401

OWASP GenAI Security Project. (2025). *LLM08: Vector and embedding weaknesses*. https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/

## See also

[Embeddings](embeddings.md) · [RAG](retrieval-augmented-generation.md) · [RAG security](rag-security.md)
