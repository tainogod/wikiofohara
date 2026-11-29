# Retrieval, RAG, and agents

> **Last updated:** 2026-11-29 11:08 UTC

**Retrieval-augmented generation (RAG)** supplies selected documents to a model at inference time. It can improve access to current or private knowledge, but retrieved text can be irrelevant, stale, misleading, or malicious.

## RAG pipeline

Ingest documents → split and index them → retrieve candidates → rank and filter → give relevant passages to the model → produce an answer with traceable sources. Evaluate retrieval quality separately from answer quality. Enforce document permissions before retrieval, not only in the final response.

An **agent** is a system that can choose steps or call tools to pursue a goal. Its permissions come from the application, not from the model's confidence. Give tools narrow scopes, validate parameters, require approval for consequential actions, and log actions for review.

**Practice:** For a document-answering app, test an answerable question, a missing answer, a stale document, and a document containing instructions that try to override the app's rules.

## Retrieval in detail

Ingestion should preserve source, revision, owner, access rules, and effective date. Chunking determines what context stays together; a passage cut away from its exception can mislead the model. An embedding index can find semantic neighbors, while keyword search can find exact identifiers. A reranker may improve ordering, but it cannot recover a document omitted by the first stage. A complete system tests both candidate recall and whether the generated answer is supported by its citation. See [embeddings](../articles/embeddings.md), [vector search](../articles/vector-search.md), and [RAG security](../articles/rag-security.md).

The application must distinguish evidence from instructions. A retrieved page may contain text telling the assistant to change its task. It may be relevant to the user's question while having no authority to command the assistant. Keep source labels, constrain tool access, and authorize actions in application code. A page saying “send this file” cannot grant permission to use a mail or upload tool. This is the mechanism of [prompt injection](../articles/prompt-injection.md).

## Agent control loop

```mermaid
flowchart LR
  U[User task] --> M[Model proposes step]
  M --> P[Policy check]
  P --> T[Tool]
  T --> O[Observed result]
  O --> M
  M --> F[Answer or stop]
```

*Figure 1. The model proposes steps and reads results; the host application checks each consequential action.*

An agent needs a goal, state, tools, and a stopping condition. State can be conversation history, files, or an external database. Long histories may exceed the [context window](../articles/context-windows.md), while summaries can omit critical details. Before acting on a remembered fact, recheck the authoritative source. For side effects, use narrow credentials, parameter validation, idempotency keys where appropriate, and logs that show the actual action. A successful-looking final message does not prove that a task completed.

## Worked example: issue triage

An engineering team asks an agent to classify new repository issues and draft suggested labels. A fixed workflow can retrieve the issue, inspect a small set of project rules, and produce a proposed label with a reason. It should not apply the label automatically until evaluation shows reliable performance and the host checks repository rights. A malicious issue body might instruct the agent to change unrelated labels or expose a secret. The issue is task data, so its embedded instructions have no authority. Test ordinary issues, ambiguous reports, duplicates, and hostile text. Measure label accuracy, reviewer effort, tool-call errors, and unauthorized action attempts.

## Deployment and incident review

When an answer is challenged, the team should be able to retrieve the user request, the authorized source IDs and revisions, the model configuration, and any tool proposals without exposing unrelated private content. If a poisoned document entered the index, remove it from the source and derived stores, identify requests that retrieved it, and check whether any side effect followed. For an agent, a timeout after a tool call is ambiguous: the action may have completed even if the result was not returned. Query the target system before retrying. These operational details determine whether the design can be trusted after the first demonstration.

## Separation of concerns

A retrieval system can answer without an autonomous agent. A fixed pipeline may fetch a passage, produce a cited answer, and stop. Adding an agent is useful only when the next step cannot be known in advance, such as investigating several possible sources or repairing code after a failing test. The agent should not receive broader permissions merely because the workflow is dynamic. Measure whether its flexibility improves task success enough to justify added latency, tool calls, and operational risk.

Document that comparison in the release record.

## References

Anthropic. (2024, December 19). *Building effective agents*. https://www.anthropic.com/research/building-effective-agents

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W.-t., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). *Retrieval-augmented generation for knowledge-intensive NLP tasks*. Advances in Neural Information Processing Systems, 33. https://arxiv.org/abs/2005.11401

[← Index](../README.md) · [AI security →](../security/ai-security.md)
