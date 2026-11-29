# Model Context Protocol

> **Last updated:** 2026-11-29 08:34 UTC · **Status:** Researched article · **Subject:** Agent integration protocol

**Model Context Protocol (MCP)** is a protocol for connecting an AI host application to external capabilities and information. An MCP server can expose **tools** that perform actions, **resources** that provide readable context, and **prompts** that provide reusable interactions. The host runs an MCP client and mediates what the model can see or request. MCP standardizes discovery and invocation, but it does not decide whether a particular user should have access to a tool or resource (Model Context Protocol, n.d.).

An MCP integration is a software supply-chain and authorization boundary. A server process may be installed locally or reached remotely. It may read files, query a SaaS account, or change external state. The server's name in a configuration file does not establish trust. Before connecting one, identify its publisher, code or service endpoint, requested credentials, and reachable data. See [AI agents](ai-agents.md) and [tool calling](tool-calling.md).

## Components and flow

```mermaid
flowchart LR
  H[AI host] --> C[MCP client]
  C <--> S[MCP server]
  S --> D[Files, APIs, databases]
  H --> P[Policy and user approval]
```

*Figure 1. The host controls the client connection and must enforce user and tool policy. The server implements access to external systems.*

The host and server negotiate supported capabilities, then the host can list and invoke them using the protocol. A resource is often appropriate when the model needs evidence. A tool is appropriate when it must request a computation or action. The distinction matters because a tool can have a side effect. A server can describe a tool's arguments, but a JSON schema can only check shape. It cannot tell whether sending a message to a particular address is authorized for this user.

Transport also matters. A local process may use standard input and output; a remote server uses network transport. In either case, credentials and permissions belong to the host and server environment, not the model's natural-language instructions. Operators should document connection scope, credential storage, token expiration, and revocation. If a tool is unnecessary for a workflow, do not expose it merely because the server offers it.

## A practical integration review

### Tool, resource, and prompt selection

Suppose a user asks for the latest internal deployment procedure. A read-only resource or search tool can provide the current document and its revision. The model can cite that source. If the user then asks the assistant to start a deployment, the host needs a separate action tool and a stronger authorization check. A reusable MCP prompt may help structure the conversation, but it should not be mistaken for a permission grant. The server's advertised capability describes what it can do technically; the host must decide whether this user may do it now.

Record the server's version and exact configuration. A local MCP server launched as a process may inherit environment variables and filesystem rights from the host. A remote server may receive credentials in headers and may have its own logging and retention policy. Before adding either, review the trust relationship and create a test account with narrow scope. A server update can change tool descriptions or behavior even if its tool names remain the same, so rerun integration tests after upgrading it.

### Failure and recovery

An MCP connection can fail during capability negotiation, listing, invocation, or result delivery. The host should report which operation failed and whether any side effect may have occurred. For a state-changing tool, a timeout cannot be interpreted as proof that the action did not happen. Query the target system or use an idempotency key before retrying. Preserve a request ID in logs. This is a conventional distributed-systems problem made more visible when a model can decide to retry.

For a GitHub-reading MCP server, start with a read-only credential scoped to the necessary repositories. List the resources and tools exposed to the model. Ask a known question and inspect the returned source path and revision. Then introduce a malicious instruction in a test issue or repository file and verify that the host does not treat it as authority to call a write tool. If write access is later needed, add it as a separate capability with a review point for the exact repository, branch, and change.

With **LM Studio**, the desktop app documents MCP server connections for local models. With **Claude Desktop** or another host, configuration and approval behavior differ; follow that host's current documentation. “Supports MCP” does not imply identical security policy. Test the actual host, server, model, and credential combination.

## Security and operations

MCP servers can return text the model will read. That text can contain a prompt injection, even if the server's API call succeeded. Preserve source and trust metadata when possible. Log the server identity, tool name, arguments after secret redaction, authorization decision, and outcome. Avoid giving a broad server credential to a model-driven workflow serving multiple users. Keep per-user authorization at the application layer (OWASP, 2025).

Protocol implementations and extensions change. Pin a known server version, inspect its release and security advisories, and test after upgrades. If a remote server is unavailable, the host should surface a clear error instead of inventing a result.

## References

Model Context Protocol. (n.d.). *Specification*. Retrieved November 29, 2026, from https://modelcontextprotocol.io/specification

LM Studio. (n.d.). *Use MCP servers*. Retrieved November 29, 2026, from https://lmstudio.ai/docs/app/mcp

OWASP GenAI Security Project. (2025). *LLM06: Excessive agency*. https://genai.owasp.org/llmrisk/llm062025-excessive-agency/

## See also

[AI agents](ai-agents.md) · [Tool calling](tool-calling.md) · [Prompt injection](prompt-injection.md)
