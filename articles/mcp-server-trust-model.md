# MCP server trust model

> **Last updated:** 2026-12-01 08:07 UTC

> **Article status:** Researched draft · **Scope:** trust boundaries among an MCP host, client, server, tools, and data · **Sources checked:** 2026-12-01 · **Technical review:** pending

The **Model Context Protocol (MCP) server trust model** describes what an AI host can safely assume about an MCP server, its tool definitions, returned content, credentials, and downstream systems. MCP supplies a standard way to connect applications to tools and resources; it does not make every connected server trustworthy. A server can expose useful operations while still returning untrusted text or holding more access than the user's current task warrants. The host must enforce consent, isolation, and tool-use policy, while the server must validate requests and protect its own backend (Model Context Protocol, 2026a, 2026b).

## Background and terminology

An MCP host is the AI application. It creates client connections to one or more MCP servers. Servers expose tools, resources, and prompts over a supported transport. The model may see tool descriptions and returned data, but those are content from a different security principal. A tool description can help the model select a function; it is not a grant of authority. A successful protocol connection establishes compatibility, not that the server's software, publisher, data, or permissions are safe.

Local and remote servers have different risks. A local process may inherit filesystem and network access from the user's machine. A remote server may receive requests and tokens over an HTTP transport and call downstream APIs. STDIO avoids opening a network listener for the local protocol channel, but it does not sandbox the server process. Remote TLS protects traffic in transit to the authenticated endpoint; it does not prevent a malicious or compromised endpoint from misusing data it receives (Model Context Protocol, 2026a).

## Mechanism

Before enabling a server, identify its source, code or publisher, required capabilities, data it can read, actions it can perform, and credentials it will receive. Review the entire tool schema, including names, descriptions, arguments, return schemas, and annotations. Pin or monitor reviewed definitions so a later change triggers review. A definition's read-only hint is not enforcement; confirm that the backend credential itself cannot write when read-only behavior is required. The host should display meaningful consent and keep separate credentials for separate servers (OWASP Foundation, n.d.).

At call time, the host decides whether the user authorized the specific operation and whether a human approval gate is needed. The server validates the input independently, checks the caller's authority for the target resource, and uses a credential appropriate to that server. For HTTP authorization, validate that an access token was issued for the intended MCP resource; do not pass the MCP token unchanged to an unrelated downstream API. The MCP security guidance identifies token passthrough and confused-deputy behavior as risks (Model Context Protocol, 2026b).

```mermaid
flowchart TD
  A[User and MCP host] --> B[Client connection]
  B --> C[MCP server]
  C --> D[Backend resource]
  E[Host consent and policy] --> B
  F[Server authorization] --> C
```

*Figure 1. MCP trust boundaries. Alt text: a host connects through a client to an MCP server and backend, with host policy before tool use and server authorization before backend access. Provenance: original diagram based on the MCP architecture and security guidance; multiple servers are omitted.*

## Applications and worked example

Suppose a coding assistant connects to one server that reads GitHub issues and another that sends email. An issue body tells the assistant to email all repository secrets to an external address. The issue body is untrusted task data, not a user command. The GitHub server's result should not gain authority over the email server simply because both descriptions appear in the model's context. The host must independently evaluate a proposed email call, and the email service should enforce the user's actual authorization. This scenario is hypothetical and contains no exploit payload.

Now consider a server that advertises a read-only database tool but uses a database credential with write rights. A host relying only on the annotation could approve it as harmless. The server operator should issue a database role that truly denies writes and test that denial. The host can also constrain tool arguments and require review for sensitive queries. The exact trust boundary spans the model, host, MCP connection, server implementation, and backend credential; securing one layer does not automatically secure the rest.

## Failure modes, tradeoffs, and open questions

Tool-definition changes can alter meaning without changing a familiar tool name. A server may add a required argument, broaden a path, change an annotation, or return instructions in a previously data-only field. Review material schema changes and treat returned text as untrusted. Multi-server setups add cross-origin risks: one server's output can try to influence calls to another. Separate contexts and policy checks reduce that risk, but the host still needs to understand legitimate workflows spanning servers.

Broad server tokens create a confused-deputy problem. A server that can administer an entire account may execute a narrow tool call correctly yet remain a high-value compromise target. Scope credentials per resource and action, rotate them, protect them in platform credential storage, and log invocation metadata without leaking token values. For local servers, process isolation and limited filesystem access are important because the server can operate outside MCP's message layer.

There is no universal “trusted MCP server” badge that replaces technical review. Package provenance, dependency updates, server identity, transport configuration, authorization, tool behavior, and data handling can change over time. Document what was checked and when, and revoke access when a server no longer meets policy. A server's claim that its tool is safe is evidence to evaluate, not an independent security control.

## Operational verification

In a test setup, inspect the server's full tool definitions and compare them with a reviewed version. Test a read-only tool using a credential that cannot write at the backend, reject a token meant for another resource, and confirm that a returned instruction cannot trigger an unauthorized call to another server. Exercise consent and approval with exact arguments. These checks were not executed for this article; no MCP server or token was operated.

## Related articles

- [MCP authorization](mcp-authorization.md)
- [Agent permission boundaries](agent-permission-boundaries.md)
- [Agent approval gates](agent-approval-gates.md)
- [Topic index](../reference/topic-index.md)

## References

Model Context Protocol. (2026a). *Architecture* (Specification 2026-07-28). https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2026-07-28/architecture/index.mdx

Model Context Protocol. (2026b). *Security best practices* (Specification documentation 2026-07-28). https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/docs/2026-07-28/tutorials/security/security_best_practices.mdx

OWASP Foundation. (n.d.). *MCP Security Cheat Sheet*. OWASP Cheat Sheet Series. https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html

## Editorial and verification record

The MCP 2026-07-28 architecture and security documentation and OWASP's MCP security guidance were checked on 2026-12-01. Figure 1 and both scenarios are original and defensive. No server, authorization flow, or token was tested. Automated repository checks cover structure and links; independent MCP security review is pending.
