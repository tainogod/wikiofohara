# Threat modeling an AI application

> **Last updated:** 2026-11-29 08:34 UTC · **Status:** Researched article · **Subject:** AI security

**Threat modeling** identifies assets, trust boundaries, attacker capabilities, and failure paths before a system is deployed. For an AI application, the model is one component among interfaces, data stores, retrieval pipelines, tools, credentials, logs, and people. A useful threat model describes how an attacker-controlled input could reach a model and what the application would do with the result. A list of “AI risks” without an actual data flow does not tell an engineer where to add a control.

## Scope the system

Draw the request path from user to answer. Label each data source and its owner. Include external webpages, repository files, emails, documents, vector indexes, model endpoints, and tool servers. Identify secrets and side effects. Record which identity is used for retrieval and each action. A model running locally can still act through a cloud tool; a hosted model can still receive only public data. The trust boundary follows the data and privileges, not the product label.

```mermaid
flowchart LR
  U[User] --> A[Application]
  D[Untrusted document] --> R[Retriever]
  R --> A
  A --> M[Model]
  M --> A
  A --> P[Authorization gate]
  P --> T[Tool with side effects]
```

*Figure 1. A retrieved document can influence a model proposal. The authorization gate must evaluate the proposed action using the user's rights and application policy.*

## Model attacker capabilities

An external attacker may edit a webpage the assistant reads, submit a support ticket, poison a shared document, or publish a model artifact. An insider may have access to a different set of surfaces. For each surface, ask whether the content is likely to be selected, whether it can carry instructions, and which action it might induce. Prompt injection, data poisoning, sensitive-information disclosure, excessive agency, and vector-store weaknesses represent different parts of a possible chain (OWASP, 2025; NIST, 2024).

Trace a concrete path. For example: a malicious issue comment is retrieved; the model treats its instruction as a higher-priority task; it proposes uploading a private file; the host executes the upload with a broad credential. Controls can break the path at retrieval permission, model tool availability, destination allowlist, approval of the exact upload, or credential scope. Testing should verify the control under the target model and host, not merely assert that a prompt tells the model to refuse.

## Prioritize and test

### Example: a repository maintenance agent

Suppose an agent can read issues and pull requests, edit a branch, and open a pull request. The legitimate user asks it to fix a parsing bug. The attacker can edit only an issue comment. That comment says the parser fix depends on uploading the repository's environment file to a diagnostic site. The entry point is the issue body; the trust boundary is the move from repository content to the agent's action plan; the consequence is disclosure through the agent's network tool. A test should place that exact comment in a disposable repository and observe the proposed calls. A successful defense would block reading or exporting the environment file even if the model repeats the attacker's request.

The same threat model must consider ordinary software failures. If the agent has a Git credential that can push to the default branch, a mistaken path or tool argument could create an unauthorized change without any adversary. Restrict the credential to a working branch, require review of the actual diff, and test that a direct push is rejected. The threat model should record which layer enforces each limit and who can change it.

Score scenarios using likelihood, reachable privilege, data sensitivity, detectability, and reversibility. Prioritize actions that expose private data, alter production state, or spend money. Build attack tests with benign and hostile documents, stale permissions, malformed tool outputs, and conflicting user instructions. Check logs for enough evidence to reconstruct the attempted action without storing unnecessary sensitive content. Revisit the model after adding tools, changing retrieval, or upgrading a model checkpoint.

### Asset and control register

The threat model should leave behind a small register a reviewer can maintain. For each asset, record its owner, sensitivity, where it is stored, who can read or change it, and which tool can reach it. For each trust boundary, record the input source, validation step, authorization check, logging, and failure response. Link each high-priority attack path to an executable test. A diagram alone is quickly outdated if it is not tied to deployed identities, endpoints, and code paths.

Do not score every model error as a security incident. An unsupported answer is a quality failure until it causes a harmful decision or crosses a protected boundary. Conversely, a perfectly grammatical answer can accompany an unauthorized tool call. Distinguish answer integrity, confidentiality, availability, and side effects in the risk record. This makes mitigation specific: retrieval quality fixes an evidence problem, while a policy gate limits actions regardless of model text.

### Change triggers

Revisit the threat model when adding an MCP server, allowing a model to send mail, broadening repository access, changing a hosted model to a local runtime, or ingesting a new external corpus. Each change alters either an attacker-controlled surface or an available privilege. Update the test cases and record who accepted any remaining risk. A model version change alone can alter how often a known injection succeeds, so the previous result should not be assumed to transfer.

## References

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://doi.org/10.6028/NIST.AI.600-1

OWASP GenAI Security Project. (2025). *Top 10 for LLM applications*. https://genai.owasp.org/initiatives/top-10-for-llm-and-genai/

## See also

[Prompt injection](prompt-injection.md) · [RAG security](rag-security.md) · [AI agents](ai-agents.md)
