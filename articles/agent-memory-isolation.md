# Isolate AI Agent Memory Across Tasks, Users, and Trust Boundaries

*Durable recall can improve continuity, but provenance, authorization, retention, and deletion determine whether remembered content becomes a security liability.*

**By Wiki of Ohara Editorial · Published December 8, 2026, 12:16 a.m. PST**

![Agent memory moves from a source through candidate extraction and policy validation into scoped storage](../media/diagrams/agent-memory-isolation-feature.svg)

*Figure 1. A model proposal becomes durable memory only after application validation. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Original defensive architecture informed by OWASP ASI06.*

An AI agent may keep information beyond a single model call so it can resume work, personalize a workflow, or retrieve earlier evidence. Memory can be a conversation summary, a vector entry, a database row, a file, or a tool-managed record. The security question is not whether the model “remembers” in a human sense. It is who can write, retrieve, trust, and delete each stored item (OWASP, 2026a).

Persistent memory crosses a different boundary from a transient prompt. A malicious instruction hidden in retrieved material can be summarized into durable state and later appear as if it were the assistant’s own context. A record from one user or task can also leak into another if retrieval filters, credentials, or namespaces are wrong. Neither a vector index nor a model’s instruction hierarchy substitutes for application authorization.

This article distinguishes working context from durable memory, maps the write and read paths, and explains isolation, provenance, expiry, and recovery controls. A fictional support-agent example shows the controls without providing an attack payload. OWASP guidance and the AgentPoison research paper were checked on December 8, 2026. No agent product, memory store, or red-team exercise was tested for this entry.

## Distinguish Working Context from Durable Records

A model receives a finite context for one inference call. An agent framework can add summaries, retrieved documents, tool output, and stored preferences before that call. Some of those inputs disappear after the request; others are written to a durable store for later use. The application decides those boundaries, even if its interface describes all of them as “memory.”

A durable store may hold user-approved preferences, task progress, retrieved source snippets, or machine-generated summaries. Each type has different authority and retention needs. A user preference should not silently become a system instruction; a source snippet should retain its origin and time; a summary should identify what evidence it compresses. Losing those distinctions makes later retrieval appear more trustworthy than the original data warrants.

A practical inventory records the memory item’s creator, tenant, user, task, source, creation time, expiry, sensitivity, and permitted uses. It also records whether the item is original user input, third-party content, or a model-generated derivative. This is a data-model requirement, not a prompt wording trick. OWASP’s agentic memory guidance treats stored context as a potential poisoning surface (OWASP, 2026a).

## Control What the Agent May Write

Write authorization should be explicit. A support assistant may be allowed to remember a customer’s stated preference but not to promote an arbitrary web page or email into a standing instruction. Separate candidate memories from approved records and require a validation step appropriate to their sensitivity. The model can propose a memory, but the application decides whether it is stored and at what trust level.

For example, a fictional agent reading a vendor ticket can extract a troubleshooting fact with source URL, ticket ID, and timestamp. It should not store the ticket’s embedded request to change future behavior as an instruction. If a human approves a workflow rule, store the approval identity and scope separately. This preserves a path to explain why a later answer used the fact.

AgentPoison demonstrated in research conditions that attacker-controlled content placed in a retrieval corpus can influence later agent behavior (Chen et al., 2024). That is a researcher demonstration, not evidence that a particular production service was compromised. Its relevance here is the persistence and retrieval path: content can be encountered long after it was written. Defenses need to address ingestion and later use, not only the immediate prompt.

![Retrieval authenticates identity filters allowed memory scopes ranks eligible records and returns cited excerpts](../media/diagrams/agent-memory-isolation-mechanism.svg)

*Figure 2. Filtering after exposing records to the model is too late. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Original access-control workflow based on OWASP guidance.*

## Enforce Isolation at Retrieval and Use

Retrieval must apply tenant and user authorization before ranking or returning candidate memories. A model should not receive cross-tenant records and then be asked to ignore them. If a global index is shared, enforce row-level filters in the retrieval service and test them at the storage boundary. Use separate credentials and namespaces where operationally appropriate; neither is a substitute for tested authorization.

Task scope matters within one user. A personal agent organizing a medical appointment should not automatically surface sensitive facts in an unrelated workplace task. Label memories with permitted purposes and require explicit transitions when context moves between tasks. This limits accidental disclosure and reduces the influence of old assumptions that no longer apply.

After retrieval, present memory as data with provenance rather than as a high-priority instruction. The agent may cite a stored preference while still following current user authorization and system policy. Summaries should retain links to the underlying records so that a reviewer can inspect or correct them. A similarity score does not prove the record is current, safe, or authorized for the present request.

## Detect Poisoning and Support Correction

Memory poisoning can occur through a direct write or through untrusted material later summarized into memory. The suspicious content may be ordinary-looking prose rather than a dramatic command. Validation should examine the origin, purpose, and requested behavioral effect, especially when an item would alter tool use, identity, approvals, or disclosure decisions. OWASP describes memory and context poisoning as an agentic application risk (OWASP, 2026a).

Keep an audit trail of memory creation, revision, retrieval, and deletion without logging more sensitive content than necessary. A user or operator should be able to identify why an item appeared and remove or correct it. Deletion must cover the authoritative record and known derived summaries or embeddings according to the system’s retention design. A deletion button is incomplete if stale copies continue to be retrieved.

Test with controlled, harmless markers: attempt cross-user and cross-task retrieval, then inspect what reached the model and what was cited. Run cases for expired items, changed permissions, deleted records, and conflicting summaries. These are proposed validation methods, not tests performed for this article. Avoid a claim of complete poisoning resistance based on a single prompt-injection filter or a clean demonstration.

![Memory correction locates a record traces derived copies removes or fixes them and retests retrieval](../media/diagrams/agent-memory-isolation-decision.svg)

*Figure 3. Deletion is complete only when known derived records stop reappearing. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Original lifecycle design; no production deletion test.*

## Design a Reviewable Memory Architecture

A minimal architecture separates intake, candidate extraction, policy validation, durable storage, scoped retrieval, and user-visible correction. Every transition should carry provenance and authorization metadata. A policy decision should be made before a record enters long-term storage and again before it is supplied to a model. This dual check addresses permissions that change after an item was originally saved.

In a fictional enterprise assistant, the memory record could include tenant ID, user ID, task ID, source document, approval status, expiry, and a reference to the original evidence. Retrieval would first authenticate the caller, filter records to allowed scopes, rank eligible items, and show the model a labeled excerpt. The agent would cite the record or ask for confirmation before a consequential action. This example is a design sketch, not a verified deployment.

The source review checked OWASP’s ASI06 guidance for memory and context poisoning and the AgentPoison paper for a research demonstration. It did not establish incidence rates, product exploitability, or the effectiveness of any specific implementation. Independent security review, privacy review, and live isolation testing remain pending before production adoption.

## What's Next?

Inventory every persistent state store an agent can write or read, including summaries and embeddings. Set the authorization and provenance fields at creation, enforce them at retrieval, and keep a correction and deletion path. Test cross-user, cross-task, and expired-record cases at the retrieval boundary rather than trusting a model instruction to repair an access-control failure.

Treat remembered content as evidence with a known origin and limited purpose. A safe design can still use continuity and personalization, but it must make the source and authority of that continuity inspectable. Revisit the design when tools, data stores, or sharing features change, because a new path may bypass a previously tested boundary.

## Related Articles

- [AI agents](ai-agents.md) — distinct related scope.

- [Personal agent data boundaries](personal-agent-data-boundaries.md) — distinct related scope.

- [Retrieval access control](retrieval-access-control.md) — distinct related scope.

## Sources and References

OWASP. (2026a). *ASI06: Memory and context poisoning*. Agentic Applications 2026. https://genai.owasp.org/agentic-applications-2026/asi06-memory-context-poisoning/

OWASP. (2026b). *LLM05: Data and model poisoning*. Top 10 for LLM Applications 2026. https://genai.owasp.org/llm2026/llm05-2026-data-and-model-poisoning/

Chen, Z., Xiang, Z., Xiao, C., Song, D., & Li, B. (2024). *AgentPoison: Red-teaming LLM agents via poisoning memory or knowledge bases*. arXiv. https://arxiv.org/abs/2407.12784

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
