# Embeddings

> **Last updated:** 2026-11-29 08:23 UTC · **Status:** Researched article · **Subject:** Information retrieval

An **embedding** is a numerical vector produced by a model to represent an input such as text, code, or an image. In a retrieval system, the application compares a query vector with document vectors and ranks candidates by a similarity measure. Similarity is a property of the model and task; two passages with close vectors are not necessarily factually equivalent, equally authoritative, or safe for the same user to read.

Embeddings are used in [retrieval-augmented generation](retrieval-augmented-generation.md), clustering, recommendation, and duplicate detection. A retrieval pipeline usually also needs chunking, metadata, access control, and a final ranking step. The vector alone does not preserve the complete source document or explain why a result was selected.

## Geometry and scoring

Common scores include cosine similarity, dot product, and Euclidean distance. They are not interchangeable without considering vector normalization and the model's training objective. If all vectors are normalized to unit length, cosine similarity and dot product give the same ordering. Otherwise vector magnitude can affect dot-product ranking. A system should document the embedding model, dimensionality, normalization, distance function, and index configuration. Mixing vectors from different model revisions in one index can make scores meaningless.

## Build a retrieval corpus

Split documents into chunks that retain enough context for interpretation. Store each chunk with source ID, revision, location, creation or modification date, and access-control metadata. Generate vectors with one pinned model revision. When a document changes, update or remove stale chunks. At query time, authenticate the user before selecting accessible candidates; filtering after retrieval can return too few results and may leak metadata through timing or counts. Rerank the candidates when needed, then pass the source text, not only the vector, to the answer model.

## Quality measurement

### Example: a versioned operations manual

An operations team has three revisions of a recovery manual. If all three are indexed without revision metadata, a query about the current restart procedure may retrieve an obsolete passage because it is semantically closer to the question. The index should mark each chunk with manual version and effective date. A query for the current procedure should filter to the active version before ranking. If historical procedures are relevant to an incident investigation, they should be searched in a separate, explicitly historical context. The answer should cite the version used.

An embedding vector cannot by itself tell whether “disable the backup job” is an instruction quoted as a warning, an old procedure, or the current procedure. Preserve surrounding headings and conditions in the chunk. Test with questions that differ by one negation, product version, or environment. If the retriever returns the right document but the wrong passage, adjust chunk boundaries or reranking; swapping the answer model alone may not solve it.

Build queries with known relevant documents. Measure recall at a fixed candidate count, ranking quality, and answer citation accuracy. Include exact identifiers, rare names, negations, and recent changes. Dense embeddings may miss an exact product code that keyword search finds. Hybrid retrieval can combine lexical and vector methods, but its weighting must be tuned on held-out queries. Human review of failed queries often reveals chunking or permission errors that a single average score obscures.

## Security

Embeddings can encode sensitive information; do not assume that replacing text with vectors anonymizes it. OWASP documents risks including unauthorized access, cross-tenant leakage, poisoning, and inversion attacks (OWASP, 2025). Protect vector stores with the same identity and retention controls as source documents. A poisoned chunk can both rank well and carry a prompt injection for the answer model. Keep retrieved content at a lower trust level than application policy.

## References

Lewis, P., et al. (2020). *Retrieval-augmented generation for knowledge-intensive NLP tasks*. arXiv. https://arxiv.org/abs/2005.11401

OWASP GenAI Security Project. (2025). *LLM08: Vector and embedding weaknesses*. https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/

## See also

[Vector search](vector-search.md) · [RAG security](rag-security.md) · [Context engineering](context-engineering.md)
