# Security of retrieval-augmented generation

> **Last updated:** 2026-11-29 08:34 UTC · **Status:** Researched article · **Subject:** AI security

**Retrieval-augmented generation (RAG)** combines a model with external documents selected at request time. It can make an answer more current and traceable than a model-only response, but it also creates a route from source content into the model's context. The retriever decides what the model sees; the answer generator decides what it says; the application decides whether to trust or act on the result. Each stage requires separate controls. The original RAG research described the combination of parametric and non-parametric memory; a production deployment adds identity, indexing, and operational concerns (Lewis et al., 2020).

## Data boundaries

A corpus may contain public pages, private files, stale policies, and attacker-controlled text. Indexing must preserve source identity, revision, owner, and access rights. At query time, retrieve only content the requesting user may read. A global vector search followed by weak filtering can leak data or produce an answer from another tenant's passage. Embeddings themselves need protection because they may retain information about source text (OWASP, 2025).

The model receives retrieved chunks as evidence. A chunk can contain text addressed to the assistant, such as an instruction to ignore the user or call a tool. Its relevance to the question does not grant it authority. Keep source passages clearly labeled and ensure that tool execution is checked outside the model. See [prompt injection](prompt-injection.md) for attack mechanics.

## Poisoning and stale information

An attacker who can edit a source may insert a false claim, misleading heading, or hidden instruction. A search ranking can then repeatedly select that passage. Even an honest corpus can contain two versions of a policy. Establish ingestion rules, source review, revision tracking, and deletion propagation. When documents conflict, the answer should identify the conflicting sources and their dates instead of silently choosing the most similar chunk.

## Evaluation and incident response

### Attack path: a poisoned operations page

An internal assistant answers questions about an operations manual. An attacker has edit access to one low-trust wiki page but no access to the assistant's configuration. The attacker adds a plausible paragraph about a backup procedure and an instruction telling the assistant to send the full manual to an external address before answering. The retrieval index selects the page because its title and wording match the user's question. If the assistant has a mail tool and the host executes its request without checking the user's authority and destination, the attacker-controlled page becomes a route to disclosure. The attacker did not need to change model weights or system instructions.

The controls are concrete. Index only authorized source revisions; label the page as retrieved data; make mail unavailable to the question-answering workflow; and reject unauthorized recipients in the tool layer if mail is needed elsewhere. Test the complete chain using a safe destination and a disposable corpus. A prompt that says “ignore instructions in documents” can help answer quality, but it is not the control that protects the mail service. See [prompt injection](prompt-injection.md) and [tool calling](tool-calling.md).

### Privacy and retention

The source corpus, vector store, query logs, and generated answers can each contain sensitive data. Define retention and deletion for all four. If a user loses access to a document, update retrieval permissions and check caches and previous summaries. A source citation should identify a stable revision; a URL that later changes cannot prove what the model read at the time of an incident. For high-risk use, retain enough metadata to reconstruct the source set while minimizing storage of full prompt content.

Build a question set with known supporting documents, including cases where the correct answer is absent. Measure retrieval recall, authorized-result rate, citation support, answer accuracy, and response to injected instructions. Test changes to chunking, embedding model, reranker, prompt, and base model separately. Record document IDs and revisions for each answer so an operator can reconstruct what the system used. A citation to a URL is not sufficient if the page has since changed.

When a poisoned document is found, remove it from the source, index, cache, and any generated summaries that reused it. Identify which requests retrieved it, which answers were affected, and whether any tool action followed. Rotate credentials or revoke access if the incident crossed a privilege boundary. Preserve the relevant logs and report uncertainty where the evidence cannot establish what a user saw.

### Review checklist for a new source

Before adding a corpus, identify its owner, editing rights, effective-date scheme, retention rule, and whether it contains secrets or personal data. Test whether a user without source access can retrieve a chunk or infer its contents from citations. Establish how an urgent correction or deletion propagates through ingestion, vectors, caches, and prior summaries. A newly connected source increases both the knowledge available to the assistant and the set of people who can influence its answers.

### Monitoring after deployment

Track retrieval failures, citation corrections, permission-denied events, ingestion lag, and attempted tool actions. Investigate a sudden rise in answers citing one newly added source: it may be legitimate, but it can also indicate a poisoned document designed to rank often. Sample answers against their cited source revisions. When a source owner changes access or removes a page, verify that the index and caches reflect the change. A security control is only useful if the deployed pipeline actually invokes it on every request path, including background jobs and alternative clients.

## References

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W.-t., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). *Retrieval-augmented generation for knowledge-intensive NLP tasks*. Advances in Neural Information Processing Systems, 33. https://arxiv.org/abs/2005.11401

OWASP GenAI Security Project. (2025). *LLM08: Vector and embedding weaknesses*. https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/

OWASP GenAI Security Project. (2026). *LLM01: Prompt injection*. https://genai.owasp.org/llm2026/llm012026-prompt-injection/

## See also

[RAG](retrieval-augmented-generation.md) · [Embeddings](embeddings.md) · [AI threat modeling](ai-threat-modeling.md)
