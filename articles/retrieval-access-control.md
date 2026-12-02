# Retrieval access control

> **Last updated:** 2026-12-02 08:00 UTC
>
> **Article status:** Researched draft · **Scope:** Enforcing document permissions when retrieval supplies context to an AI system · **Sources checked:** 2026-12-02 · **Technical review:** pending

**Retrieval access control** ensures that a search or retrieval-augmented generation (RAG) system returns only material the current caller is allowed to use. The central challenge is that an index contains copies, chunks, embeddings, and metadata derived from documents whose permissions may change independently. A chatbot that answers from a restricted document has disclosed its contents even if it never shows the document itself. This article focuses on authorization before content enters the model's context, rather than prompt filtering or model-level refusal as a substitute for access control (Microsoft, n.d.-a).

## Background and terminology

RAG retrieves relevant passages and gives them to a model as grounding context. Relevance and authorization are separate predicates. A document can be highly relevant to a question and still be forbidden for that user. **Security trimming** filters search results according to identity or group membership. **Document-level access control** uses permission metadata or a source system's access decision to restrict individual documents at query time. A service-level credential that can read an entire index must not be treated as the user's own permission (Microsoft, n.d.-a, n.d.-b).

The authorization unit must be explicit. A source repository may assign permissions to a folder, file, record, or row. An index might split one document into many chunks. Every chunk needs a stable link to the source and the effective permission policy. If a chunk loses that identity, the retrieval layer may return it under a broader default. Search snippets, citations, summaries, caches, and logs are also outputs that can carry restricted content. The model's response is only the last place a disclosure can appear.

## Mechanism

At ingestion, capture a source identifier, tenant, permission metadata, document version, and the time the permissions were read. Map each indexed chunk to that source. At query time, establish the caller's identity using the application's trusted authentication context. Apply an authorization predicate before candidate passages reach the model. Where a search platform supports native query-time ACL evaluation, pass a delegated identity or supported permission context. Otherwise, build and test an explicit filter, recognizing that string-based security trimming can be error-prone and harder to maintain (Microsoft, n.d.-a, n.d.-c).

```mermaid
flowchart TD
  A["Caller identity"] --> B["Authorize query"]
  C["Indexed chunks and ACLs"] --> B
  B --> D["Allowed passages"]
  D --> E["Model context"]
```

*Figure 1. Original editorial diagram of a permission-aware retrieval boundary. Alt text: caller identity and indexed chunks with ACL metadata feed an authorization step; only allowed passages enter model context. Provenance: created for this article from Microsoft's document-level access-control guidance; no external image is reused.*

An authorization check must account for group membership, explicit denials, sharing links, tenant boundaries, and policy changes where the source system uses them. The exact semantics differ by source and product. A copied ACL field is only as accurate as its synchronization. If a user loses access at the source, a stale index can preserve access until a refresh. Sensitive systems may require live source checks or a short revocation window. Designers should document that window rather than implying immediate revocation without evidence.

Fail closed when the permission state is missing or cannot be evaluated. An absent ACL is not proof that a document is public. Keep public content deliberately marked, and distinguish it from unknown permissions. A query that omits identity should not silently return all private content. Microsoft documentation notes a retrieval path where omitting a delegated identity can result in unfiltered results, illustrating why the application must enforce its own caller contract and test the behavior of the particular service version (Microsoft, n.d.-d).

## Applications and worked example

Imagine a **hypothetical** internal assistant that indexes engineering runbooks and personnel files. An engineer asks how to rotate a service certificate. The relevant runbook is available to the engineering group; a personnel document containing the same certificate term is not. The retriever should resolve the engineer's identity, apply the document permissions, and pass only the authorized runbook chunks to the model. A citation should point to the authorized source. A model instruction saying “do not reveal HR documents” cannot repair a retriever that already inserted HR text into the prompt.

For a controlled test, create three labeled documents: one public, one allowed to a test group, and one denied. Query as an allowed user, a denied user, and a user whose group membership was revoked. Inspect retrieved IDs, snippets, model context, final answer, cache entries, and logs. The expected result is that the denied document is absent from every output path for the denied user. This is a test design, not an executed result for this article. Repeat after changing source permissions to measure how long the index and cache take to reflect revocation.

An administrator should also test cross-tenant boundaries, not only within-tenant group rules. A shared vector index can be safe only if tenant isolation is applied to every query and every derivative path. Embedding similarity does not itself enforce tenancy. If the application supports agent tools that can run follow-up searches, those tools must use the same caller context or a narrowly delegated identity; a broad service credential can undo the initial filter.

## Failure modes, tradeoffs, and open questions

Permission-aware retrieval adds latency, metadata volume, and operational complexity. Pre-filtering can reduce the candidate set before ranking; post-filtering may return fewer results than requested and can leak information through counts or timing if poorly designed. The proper choice depends on the search service's semantics and the organization's threat model. A source system may also have dynamic policies that are difficult to encode in static index fields. In that case, a live authorization check may be necessary even if an index filter is used for efficiency.

Prompts and output filters are useful secondary controls, but they should not be the primary authorization boundary. Once a secret passage reaches the model, it may influence the answer, be repeated in a citation, or enter a trace. Likewise, a citation to an unauthorized source can leak its title or existence. Treat retrieval results as sensitive data; bind them to the requester's identity and avoid sharing caches across permission contexts without a sound key and expiry policy (Microsoft, n.d.-a, n.d.-b).

## Related articles

- [RAG security](rag-security.md)
- [Context provenance in AI systems](context-provenance.md)
- [Least privilege](least-privilege.md)

## References

Microsoft. (n.d.-a). *Document-level access control in Azure AI Search*. Microsoft Learn. https://learn.microsoft.com/en-us/azure/search/search-document-level-access-overview

Microsoft. (n.d.-b). *Best practices for security in Azure AI Search*. Microsoft Learn. https://learn.microsoft.com/en-us/azure/search/search-security-best-practices

Microsoft. (n.d.-c). *Security filters for trimming results in Azure AI Search*. Microsoft Learn. https://learn.microsoft.com/en-us/azure/search/search-security-trimming-for-azure-search

Microsoft. (n.d.-d). *Query a knowledge base via API or MCP*. Microsoft Learn. https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-how-to-retrieve

## Editorial and verification record

Microsoft's primary product documentation was checked on 2026-12-02. The article describes a general design pattern and explicitly flags product-specific permission behavior and revocation delay. No search index or tenant was configured for this article; the worked example and test plan are hypothetical. The figure is original. Independent technical review is pending.
