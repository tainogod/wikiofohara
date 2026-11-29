# AI security

> **Last updated:** 2026-11-29 11:08 UTC

This article surveys the security boundaries of deployed AI systems. For a focused analysis of one failure mode, see [Prompt injection](../articles/prompt-injection.md).

AI security covers both **using AI to support security work** and **protecting AI systems**. The latter includes ordinary application security plus risks introduced by models, training data, retrieval, and tools.

## Threats and defenses

| Risk | Example | Defensive direction |
| --- | --- | --- |
| [Prompt injection](../articles/prompt-injection.md) | Retrieved text tells an assistant to ignore its task | Treat untrusted content as data; constrain tools and permissions |
| Sensitive data exposure | A response includes private records | Enforce access before retrieval; redact and test outputs |
| Data poisoning | Tampered training or index content changes behavior | Track provenance; review ingestion and changes |
| Model or output misuse | Generated code or advice is unsafe | Validate outputs before execution or consequential use |
| Supply chain compromise | A dependency, model artifact, or dataset is altered | Pin, verify, and review artifacts and sources |
| Excessive agency | An agent can act beyond the user's intent | Scope tools, limit actions, require approval, audit effects |

Instructions in a document, webpage, or tool result do not gain authority because a model reads them. A text filter alone is not a complete boundary. Design the application so a model error cannot silently become an unauthorized action.

Use current [NIST and OWASP guidance](../reference/sources.md) when building a control program; threat lists and editions change.

## The AI system boundary

An AI application includes more than a model endpoint. A request can pass through authentication, a retrieval index, a prompt builder, the model, tool servers, logging, and a user interface. Each component holds different data and privileges. An attack may begin with ordinary application weaknesses, such as an exposed API, or with AI-specific behavior, such as a model following instructions embedded in a retrieved document. Security review should trace the path from attacker control to impact, not stop at a risk label (NIST, 2024; OWASP, 2025).

```mermaid
flowchart LR
  U[User] --> A[Authenticated application]
  D[External document] --> R[Retriever]
  R --> A
  A --> M[Model]
  M --> A
  A --> G[Policy gate]
  G --> T[Tool or external service]
```

*Figure 1. Retrieved content influences a model response, but the policy gate controls actions that use application privileges.*

## Protect data and model supply chains

Record where training data, evaluation cases, embeddings, prompts, model weights, and logs originate. Protect them with access controls and retention rules. A model artifact from an untrusted source may carry malicious serialization or an undocumented license. A poisoned document can change a retrieval system's answers without changing weights. A vector index can expose private passages if search is not permission-aware. The [RAG security](../articles/rag-security.md) and [embeddings](../articles/embeddings.md) articles cover these mechanisms.

Model output is untrusted input to downstream software. Parse and validate structured data, encode it for its destination, and apply ordinary authorization. If a model drafts a shell command or SQL query, running it under a privileged service identity can magnify a mistake. A code assistant's patch requires review and tests before deployment. A safety-oriented system prompt can improve behavior but cannot replace these checks.

## Evaluate attack paths

Test direct user prompts, hostile retrieved pages, altered tool responses, cross-tenant retrieval, malformed outputs, and high-cost requests. Each test should identify the attacker-controlled surface, intended deviation, available privilege, expected control, and actual outcome. An unsuccessful model-level injection is useful evidence but does not prove all variants fail. Conversely, if the model proposes an unauthorized action but the policy gate blocks it, record both observations. This distinction helps engineers improve the prompt and retain the hard boundary that protects the service.

## Governance and operations

Assign owners for model selection, data ingestion, tool permissions, incident response, and evaluation. Monitor changes in model version, retrieval corpus, prompt, and tool list. Preserve enough metadata to reconstruct a questionable answer or action while minimizing sensitive prompt retention. NIST's AI RMF and generative AI profile offer a framework for mapping and managing these risks; OWASP's LLM Top 10 provides attack categories. Neither is a substitute for a system-specific threat model.

## Distinguish failure types

A wrong answer, an unauthorized data read, and an unsafe tool execution are different events. The first may be an accuracy failure. The second is a confidentiality failure even if the model's final answer hides the data. The third is an integrity or availability failure if it changes state or consumes resources. Logging only the final model text can miss the latter two. Instrument retrieval decisions, tool proposals, policy decisions, and effects with request IDs and controlled retention.

A model may also be used by defenders for triage or code review. Its output should remain a lead until confirmed by logs, source code, or a reproducible test. A fabricated indicator or unsupported vulnerability claim can waste response time. The same source-grounding and evaluation discipline applies whether AI is the protected system or a tool used by the security team.

## Source and model updates

An AI security review should be repeated when the retrieval corpus changes, a new MCP server is connected, the model is replaced, or a tool receives broader permissions. A model upgrade can change how often a known injection works without changing the application code. A new document source can add an attacker-controlled surface. A new tool can turn an answer error into an external action. Version these components and preserve the tests that exposed prior failures. Treat model-card safety results as publisher evidence under specified conditions, then test the deployed combination independently.

## References

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://doi.org/10.6028/NIST.AI.600-1

OWASP GenAI Security Project. (2025). *Top 10 for LLM applications*. https://genai.owasp.org/initiatives/top-10-for-llm-and-genai/

[← Index](../README.md) · [Deployment checklist →](ai-deployment-checklist.md)
