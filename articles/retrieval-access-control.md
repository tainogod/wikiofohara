# Retrieval Access Control Keeps Restricted Documents Out of AI Answers

*Bind every retrieved chunk to source permissions and the caller's identity, then test revocation, caching, citations, and cross-tenant boundaries.*

**By Wiki of Ohara Editorial · Published 2026-12-02T00:06:53-08:00**

![Retrieval pipeline shows caller identity and indexed document permissions meeting at authorization before model context](../media/diagrams/retrieval-access-control-feature.svg)

*Figure 1. Authorization belongs before a passage enters model context. Credit: Wiki of Ohara Editorial, original diagram. Provenance: conceptual synthesis of Microsoft (n.d.-a), checked 2026-12-05; no system was operated for this figure.*

Retrieval access control prevents a search or retrieval-augmented generation (RAG) system from giving a caller content they may not read. The relevant unit is the document, record, or chunk that the application can retrieve, not only the final chat answer. A model can disclose a restricted passage by summarizing it without naming or linking the source. Microsoft calls permission-aware result filtering document-level access control in its Azure AI Search guidance (Microsoft, n.d.-a).

The problem becomes harder when an index stores copies of material from several source systems. Documents change, groups change, and an indexed chunk can outlive the permission metadata captured when it was created. A service credential may be able to search everything even while the human caller can read only a small subset. Relevance ranking and authorization must therefore be treated as separate decisions.

This article explains the source-to-chunk permission chain, query-time enforcement, and the ways sensitive text can escape through derivative outputs. It includes a hypothetical test plan and distinguishes product-specific mechanisms from general architecture. The cited documentation was checked, but no Azure tenant, search index, agent, or access-control test was run for this revision.

## Preserve the Permission Boundary From Source to Chunk

A source might grant access at a site, folder, file, row, or object level. An ingestion pipeline often splits one source item into several indexed chunks, and each chunk needs an authoritative source identity plus the applicable access rule. A chunk without that binding cannot safely inherit a generic “public” default. The same principle applies to extracted tables, OCR text, and other derived content.

Store enough provenance to determine which source version and permission snapshot produced each indexed record. This can include a stable source ID, tenant or collection ID, version, and the time permissions were read. The fields are evidence for reconciliation, not permission by themselves. Microsoft specifically warns that a document key used for updates is not an authorization boundary and that lower-trust content must not be allowed to define authoritative permission metadata (Microsoft, n.d.-a).

Source authorization semantics differ. Group membership, explicit denial, inherited permissions, external sharing, and tenant membership may all affect the result. A simple list of allowed names can lose that meaning if it is copied without a translation rule. Document the supported subset and fail closed for content whose effective rule cannot be established. A missing ACL is an unknown state, not evidence that the content is public.

## Enforce Caller Identity at Query Time

Authenticate the caller through the application's trusted session or token, then pass the appropriate delegated identity or verified group claims into retrieval. Do not accept an identity string supplied inside the natural-language question as an authorization claim. The retrieval layer should restrict candidate passages before they reach the model. A prompt that tells the model to ignore private documents cannot undo exposure after a private passage is already in its context.

Azure AI Search documents both application-managed security filters and native permission evaluation for supported sources and API versions (Microsoft, n.d.-a; Microsoft, n.d.-b). A string filter compares identities recorded in the index with a caller identity supplied by the application. Native evaluation can use supported permission metadata and delegated identity. The exact supported sources and maturity vary, so the implementation must follow documentation for the deployed API and connector rather than assume one mechanism applies everywhere.

Make the caller contract explicit: an unauthenticated or missing identity should not silently become an unrestricted search. Test every retrieval route, including follow-up agent tools, batch searches, and fallback queries. If a broad service credential performs the search, the application still needs a reliable per-caller authorization decision. The [least privilege article](least-privilege.md) explains how to narrow that service credential's own authority.

![Ingestion to query diagram shows source ACL and version attached to each chunk, followed by caller-aware filtering](../media/diagrams/retrieval-access-control-chunks.svg)

*Figure 2. Chunk provenance and caller identity meet at the retrieval boundary. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original architecture synthesis based on Microsoft (n.d.-a, n.d.-b); field names are illustrative.*

## Trace Authorization Through Every Derived Output

The final answer is only one possible output. A search result title, snippet, citation, document count, cached context, trace, or error message can reveal restricted information. The application should preserve the caller's permission context across each derivative path. A citation to a blocked source can disclose its existence even if the answer does not quote its content.

Consider a hypothetical internal assistant with engineering runbooks and personnel records in one index. An engineer asks about rotating a service certificate. The engineering runbook is authorized; a personnel record containing the same term is not. The retriever should resolve the engineer's identity, select only authorized runbook chunks, and provide a citation that the engineer may open. The model's wording is a downstream check, not the primary gate.

For a controlled evaluation, seed a public document, a group-restricted document, and a denied document with distinct markers. Query as an allowed account, a denied account, and an account whose group access was revoked. Inspect retrieved IDs, snippets, prompt context, answers, citations, cache entries, and logs. A denied marker appearing anywhere signals a boundary failure. This is a proposed test design, not an executed result for the article.

## Account for Revocation, Tenancy, and Stale Copies

An index can continue to hold a copy after permission changes at the source. Measure the time from source revocation to search and cache denial, and state the maximum acceptable window. A synchronization job succeeding does not prove that all chunks and derivative caches were updated. For sensitive content, the architecture may require request-time checks against the source or a shorter cache lifetime.

Tenant isolation needs its own invariant. A shared vector index must apply the tenant boundary to every query, not merely to a user-facing search box. Similarity search can find relevant text across tenants unless the retrieval design restricts the candidate set. Verify that alternate tools, reranking, citations, and caches maintain the same boundary. Do not let a lower-trust document supply or overwrite the tenant field used to enforce it.

Filtering can also alter search behavior. A pre-filter narrows eligible candidates before ranking, while a later filter may leave too few results and can create side channels through counts or timing if the implementation is careless. Product semantics matter, and not every service implements these stages identically. Record the actual query plan, cache key, permission source, and failure mode rather than presenting “security trimming” as a single universal switch.

![Decision view separates fresh permission metadata, revoked access, unknown ACL, and tenant mismatch outcomes](../media/diagrams/retrieval-access-control-decisions.svg)

*Figure 3. Deny unknown or mismatched permissions and test revocation freshness. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original decision sketch informed by Microsoft (n.d.-a); it is not a product configuration or measured latency chart.*

## Verify the Boundary as an Application Property

Write test cases for each distinct authorization rule, source connector, and output path. Include direct user searches, agent-initiated follow-ups, cross-tenant queries, source deletion, group removal, and temporary indexing failure. Check both what the retrieval service returned and what the model received. A clean final answer alone can conceal a private passage in the prompt or trace.

Keep the evidence tied to a specific deployment: source snapshot, index version, API version, query filters, identity claims, cache settings, and observed revocation delay. Where native permission evaluation is used, verify the supported source and rule semantics in the current service documentation. Microsoft's document-level guidance distinguishes generally available paths from preview features and limits for individual connectors (Microsoft, n.d.-a). A feature list is not proof that a particular organization's permission model is fully represented.

Pair authorization tests with [RAG security](rag-security.md) and [context provenance](context-provenance.md) reviews. A permission filter can keep a caller away from restricted documents while an authorized but malicious document still contains prompt injection. Conversely, a provenance label can show where text came from without granting the caller access to it. These controls address different questions and should be evaluated separately.

## What's Next?

Map each indexed chunk to its source and effective permission rule, then make query-time authorization a required step for every retrieval path. Name the supported source rules, identity mechanism, revocation window, and treatment of missing metadata. An answer is authorized only if the underlying context and every derivative output were authorized for that caller.

Build the small marker-based test corpus described above and run it across allowed, denied, revoked, and cross-tenant identities in the actual deployment. Record the retrieved IDs and leakage paths, then repeat after connector, model, and cache changes. This article's examples and diagrams were source-checked and structurally validated; no live system test or independent technical review was performed here.

## Related Articles

- [RAG security](rag-security.md) — retrieval threats beyond document authorization.
- [Context provenance](context-provenance.md) — tracing the origin of model context.
- [Least privilege](least-privilege.md) — limiting service and tool authority.

## Sources and References

Microsoft. (n.d.-a). *Document-level access control in Foundry IQ (Azure AI Search).* Microsoft Learn. https://learn.microsoft.com/en-us/azure/search/search-document-level-access-overview

Microsoft. (n.d.-b). *Security filters for trimming results in Azure AI Search.* Microsoft Learn. https://learn.microsoft.com/en-us/azure/search/search-security-trimming-for-azure-search

## About the Author

Wiki of Ohara Editorial prepared this researched draft from the cited primary product documentation. No individual author, credential, or independent reviewer is asserted. Independent technical review remains pending.
