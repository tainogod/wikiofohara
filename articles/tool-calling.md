# Tool calling in AI applications

> **Last updated:** 2026-11-29 08:23 UTC · **Status:** Researched article · **Subject:** Agent architecture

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

A model may retry after a timeout even when the first action succeeded. For side effects, use an idempotency key or inspect current state before retrying. Return explicit tool errors rather than hiding them or fabricating a successful result. Limit loop length and total cost. For a multi-step action, log the exact plan and each committed change so that an operator can diagnose partial completion. An “undo” message from the model is not a transaction rollback.

## Security example

Suppose a document-answering assistant has a mail tool. A retrieved page contains a sentence telling the assistant to email private records to an outside address. The model may output a syntactically valid call. The host should reject it because the user's task was to answer a question, the recipient is outside policy, and the document has no authority to expand the task. Removing the mail tool from that workflow is stronger than relying on a prompt to persuade the model not to call it (OWASP, 2025).

## Evaluation

Test tool selection, argument accuracy, permission enforcement, error recovery, and repeat calls. Include adversarial tool outputs and retrieved content. Inspect actual side effects on a disposable environment. A model score for “function calling” does not measure whether the application checks the user's rights. Record the tool schema and version alongside the model and prompt because a changed tool description can change behavior.

## References

Anthropic. (2024, December 19). *Building effective agents*. https://www.anthropic.com/research/building-effective-agents

OWASP GenAI Security Project. (2025). *LLM06: Excessive agency*. https://genai.owasp.org/llmrisk/llm062025-excessive-agency/

## See also

[AI agents](ai-agents.md) · [MCP](model-context-protocol.md) · [Prompt injection](prompt-injection.md)
