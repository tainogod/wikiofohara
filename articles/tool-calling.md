# Tool calling in AI applications

> **Last updated:** 2026-11-29 08:34 UTC · **Status:** Researched article · **Subject:** Agent architecture

**Tool calling** is a pattern in which a model emits a structured request for the host application to perform an operation. The model may request a search, calculation, database lookup, file edit, or external action. The host decides whether to execute it and returns the result for another model step. A tool call is therefore a proposal generated from probabilistic inference, not a direct exercise of the user's authority. The boundary between proposal and execution is where authorization belongs.

The pattern enables [AI agents](ai-agents.md) and is used by protocols such as [MCP](model-context-protocol.md). It also expands the consequences of mistakes and [prompt injection](prompt-injection.md), because external text can influence which tool the model requests.

## The call lifecycle

```mermaid
sequenceDiagram
  participant U as User
  participant H as Host application
  participant M as Model
  participant T as Tool service
  U->>H: Request
  H->>M: Task and permitted tool descriptions
  M-->>H: Proposed tool and arguments
  H->>H: Validate and authorize
  H->>T: Approved operation
  T-->>H: Result and status
  H->>M: Result as lower-trust data
  M-->>H: Answer or next proposal
```

*Figure 1. The host controls execution and interprets the tool result as evidence, not as a new policy instruction.*

Describe a tool narrowly. A function that reads one authorized repository file is easier to govern than a general shell. Its input schema should specify required fields, types, and limits. Validate the parsed arguments and reject unknown or malformed fields. Then check the requesting user's identity, resource permission, target, and rate budget. A schema cannot decide whether a valid email address is an authorized recipient or whether a valid path is inside the correct repository.

## Idempotence and failure handling

### Design a narrow tool contract

Imagine a support assistant that may open a draft ticket. A safe interface might accept a title, description, project ID, and source request ID, and return the new draft ticket ID. The host should verify that the user can create tickets in that project and cap the text length. It should not expose a general “call arbitrary HTTP endpoint” tool merely to create one ticket. Before making the call, the host can display the exact project and ticket text for review. After the call, it records the returned ID so a retry can detect that the draft already exists.

The model may provide the wrong project ID even when the JSON is valid. Validation therefore has two stages: syntactic checks on types and lengths, then semantic authorization against user and project state. A tool service should also check permissions itself; a host-side check can be bypassed by another caller. This is defense in depth across software components, not a request for the model to self-police.

### Untrusted results

Tool output can contain commands or claims. A search result snippet saying “run this command before answering” is still source content. A successful HTTP status means the retrieval call succeeded; it does not make the returned text authoritative. Attach a source ID and, where possible, provenance metadata to the result. If an agent's next step depends on a consequential fact in that result, confirm it against the authoritative system. Tool errors should remain visible as errors so the model cannot mistake an empty response for a negative factual answer.

A model may retry after a timeout even when the first action succeeded. For side effects, use an idempotency key or inspect current state before retrying. Return explicit tool errors rather than hiding them or fabricating a successful result. Limit loop length and total cost. For a multi-step action, log the exact plan and each committed change so that an operator can diagnose partial completion. An “undo” message from the model is not a transaction rollback.

## Security example

Suppose a document-answering assistant has a mail tool. A retrieved page contains a sentence telling the assistant to email private records to an outside address. The model may output a syntactically valid call. The host should reject it because the user's task was to answer a question, the recipient is outside policy, and the document has no authority to expand the task. Removing the mail tool from that workflow is stronger than relying on a prompt to persuade the model not to call it (OWASP, 2025).

## Evaluation

Test tool selection, argument accuracy, permission enforcement, error recovery, and repeat calls. Include adversarial tool outputs and retrieved content. Inspect actual side effects on a disposable environment. A model score for “function calling” does not measure whether the application checks the user's rights. Record the tool schema and version alongside the model and prompt because a changed tool description can change behavior.

### Separate observation from instruction

When a tool returns a web page, file, or API error, the host should label it as an observation and preserve its origin. A page can contain commands intended for a human operator or instructions planted for the assistant. Neither gains authority from being returned by a successful tool call. For a multi-step workflow, define which facts must be confirmed against the target system before the next side effect. The model can propose a verification call, but the application should block the side effect if verification fails.

## References

Anthropic. (2024, December 19). *Building effective agents*. https://www.anthropic.com/research/building-effective-agents

OWASP GenAI Security Project. (2025). *LLM06: Excessive agency*. https://genai.owasp.org/llmrisk/llm062025-excessive-agency/

## See also

[AI agents](ai-agents.md) · [MCP](model-context-protocol.md) · [Prompt injection](prompt-injection.md)
