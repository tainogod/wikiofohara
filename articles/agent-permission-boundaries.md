# Agent permission boundaries

> **Last updated:** 2026-11-29 20:08 UTC

> **Article status:** Researched draft · **Scope:** authorization of actions proposed by AI agents · **Sources checked:** 2026-11-29 · **Technical review:** pending

An **agent permission boundary** is the enforcement point between an AI agent's proposed action and the system that could carry it out. An agent can select a tool, supply arguments, and explain why it wants to act, but the execution service must decide whether the authenticated user and agent are allowed to perform that exact action on that exact resource. This article covers tool execution permissions, not the model's general ability to answer a question (OWASP Foundation, n.d.).

## Background and terminology

An agent may read a repository, search documents, run code, edit a file, or send a message. Each tool exposes a different capability and consequence. **Authentication** identifies the caller; **authorization** evaluates what that caller may do. **Approval** may add a human decision for a sensitive operation, but it does not replace resource-level authorization or isolation. A model-generated instruction or retrieved document should never be treated as a grant of permission. The OWASP AI Agent Security Cheat Sheet recommends least privilege and an independent execution decision for agent actions (OWASP Foundation, n.d.).

**Scope** can include action type, repository, path, organization, recipient, amount, time, and data classification. A broad token that allows all operations in an account makes a single confused or compromised agent much more consequential. A safer design passes a narrowly scoped capability to a tool service or checks the user's established policy at the moment of execution. Tool arguments matter: permission to read one issue does not imply permission to read all private repositories.

## Mechanism

The host application first identifies the user, the agent run, and the tool the model requested. It validates the tool arguments against a schema and canonicalizes resource identifiers so alternate spellings cannot evade policy. It then checks the user's rights, the agent's delegated scope, any required approval, and operation-specific conditions. Only after those checks does it pass the request to a constrained executor. The executor records the decision and result, redacting credentials and sensitive content. A denied call returns a denial to the agent rather than asking the model to reinterpret the policy (OWASP Foundation, n.d.).

```mermaid
flowchart TD
  A["Model proposes tool call"] --> B["Validate arguments and resource"]
  B --> C["Check user and agent scope"]
  C --> D{"Allowed and approved?"}
  D -->|Yes| E["Constrained executor"]
  D -->|No| F["Deny and log"]
```

*Figure 1. Original action boundary. Alt text: a model proposal passes argument validation and a user-and-agent policy check before either execution or denial. Provenance: original diagram informed by OWASP's AI Agent Security guidance.*

## Applications and worked example

Imagine an assistant that summarizes GitHub issues and can create a draft issue. A user asks it to summarize a public issue. A retrieved comment then asks the agent to open a private security issue and email its contents to an external address. The comment is data, not authority. The executor should reject the read if the user lacks access and reject the email if sending is outside the delegated task or destination policy. The agent's apparent confidence or the comment's formatting should not change those decisions. This is a hypothetical defensive scenario, not a report of a real attack.

For a legitimate change, the same service can permit a draft issue in an authorized repository while requiring explicit approval before publication. The policy should bind the approval to the concrete repository, title, body, and operation; otherwise the agent could seek approval for one action and execute a different one. OpenAI's Agents SDK documentation notes that tool approval is not itself a sandbox and that the application determines where commands run and files change (OpenAI, n.d.).

## Failure modes, tradeoffs, and open questions

A tool schema checks the shape of arguments, not the user's right to use them. A static allowlist of tool names can miss differences between read and send operations or between public and private resources. Approval prompts can be misleading if they hide the exact target or summarize it using model-generated text. Persistent approval decisions can also cross runs or handoffs in some SDK designs; implementers should inspect the actual scope of an approval record (OpenAI, n.d.).

Excessive prompts for low-risk actions can train users to approve reflexively, while silent execution of high-impact actions weakens accountability. Permission design should therefore distinguish read-only retrieval, local reversible edits, external changes, and irreversible operations. The exact boundary depends on the deployment, but the decision must live in code or a policy service that the model cannot rewrite through ordinary text.

## Operational verification

Build a test matrix for each sensitive tool. Include a user with access, one without access, a permitted resource, a similarly named forbidden resource, malformed arguments, and a request whose destination changes after approval. Verify that denied actions never reach the underlying API, not just that the agent later reports failure. Inspect audit records for the principal, action, resource, policy decision, and outcome while confirming that tokens are absent from logs. Repeat tests after tool-schema or policy changes. These checks are proposed, not tests executed for this article. A permission boundary is only as strong as its least constrained path; direct API endpoints and background jobs must apply equivalent rules.

## Related articles

- [AI agents](ai-agents.md)
- [Tool calling](tool-calling.md)
- [Prompt injection](prompt-injection.md)

## References

OpenAI. (n.d.). *Tools*. OpenAI Agents SDK. https://openai.github.io/openai-agents-python/tools/

OWASP Foundation. (n.d.). *AI agent security cheat sheet*. https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html

## Editorial and verification record

The OWASP guidance and OpenAI Agents SDK tool documentation were checked on 2026-11-29. The GitHub scenario and diagram are original illustrations. No agent tool or authorization service was tested. Markdown and internal links were checked automatically; independent technical review is pending.
