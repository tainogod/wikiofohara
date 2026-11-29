# Security of retrieval-augmented generation

> **Last updated:** 2026-11-29 08:23 UTC · **Status:** Researched article · **Subject:** AI security

**Retrieval-augmented generation (RAG)** combines a model with external documents selected at request time. It can make an answer more current and traceable than a model-only response, but it also creates a route from source content into the model's context. The retriever decides what the model sees; the answer generator decides what it says; the application decides whether to trust or act on the result. Each stage requires separate controls. The original RAG research described the combination of parametric and non-parametric memory; a production deployment adds identity, indexing, and operational concerns (Lewis et al., 2020).

## Data boundaries

A corpus may contain public pages, private files, stale policies, and attacker-controlled text. Indexing must preserve source identity, revision, owner, and access rights. At query time, retrieve only content the requesting user may read. A global vector search followed by weak filtering can leak data or produce an answer from another tenant's passage. Embeddings themselves need protection because they may retain information about source text (OWASP, 2025).

The model receives retrieved chunks as evidence. A chunk can contain text addressed to the assistant, such as an instruction to ignore the user or call a tool. Its relevance to the question does not grant it authority. Keep source passages clearly labeled and ensure that tool execution is checked outside the model. See [prompt injection](prompt-injection.md) for attack mechanics.

## Poisoning and stale information

An attacker who can edit a source may insert a false claim, misleading heading, or hidden instruction. A search ranking can then repeatedly select that passage. Even an honest corpus can contain two versions of a policy. Establish ingestion rules, source review, revision tracking, and deletion propagation. When documents conflict, the answer should identify the conflicting sources and their dates instead of silently choosing the most similar chunk.

## Evaluation and incident response

Build a question set with known supporting documents, including cases where the correct answer is absent. Measure retrieval recall, authorized-result rate, citation support, answer accuracy, and response to injected instructions. Test changes to chunking, embedding model, reranker, prompt, and base model separately. Record document IDs and revisions for each answer so an operator can reconstruct what the system used. A citation to a URL is not sufficient if the page has since changed.

When a poisoned document is found, remove it from the source, index, cache, and any generated summaries that reused it. Identify which requests retrieved it, which answers were affected, and whether any tool action followed. Rotate credentials or revoke access if the incident crossed a privilege boundary. Preserve the relevant logs and report uncertainty where the evidence cannot establish what a user saw.

## References

Lewis, P., et al. (2020). *Retrieval-augmented generation for knowledge-intensive NLP tasks*. arXiv. https://arxiv.org/abs/2005.11401

OWASP GenAI Security Project. (2025). *LLM08: Vector and embedding weaknesses*. https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/

OWASP GenAI Security Project. (2026). *LLM01: Prompt injection*. https://genai.owasp.org/llm2026/llm012026-prompt-injection/

## See also

[RAG](retrieval-augmented-generation.md) · [Embeddings](embeddings.md) · [AI threat modeling](ai-threat-modeling.md)
