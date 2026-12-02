# MCP tool schema validation

> **Last updated:** 2026-12-02 08:00 UTC
>
> **Article status:** Researched draft · **Scope:** Checking Model Context Protocol tool arguments and structured results against declared schemas · **Sources checked:** 2026-12-02 · **Technical review:** pending

**MCP tool schema validation** checks that arguments supplied to a Model Context Protocol (MCP) tool match the tool's declared `inputSchema`, and that structured results match an optional `outputSchema`. A schema can require fields, constrain types, and limit values. It helps prevent malformed calls and makes tool contracts explicit. It does not decide whether the caller is authorized, whether a valid argument is safe in context, or whether text inside a tool result is trustworthy. Those questions require separate policy and trust-boundary checks (Model Context Protocol, 2025; Model Context Protocol, 2026).

## Background and terminology

An MCP server advertises tools with names, descriptions, and an input schema. A client or host presents the available tool contract to a model, which may propose a call. The call's argument object is then delivered to the server. The server is the last reliable enforcement point for its own operations: it should validate arguments before invoking the handler, even if the host already checked them. The official Java SDK documents this default behavior for registered tools. A model's apparent understanding of a schema is not a security control (Model Context Protocol, n.d.-a).

The protocol revision matters. The 2025-11-25 tool schema contract used a restricted root object shape, while the 2026-07-28 release candidate broadened `inputSchema` and `outputSchema` to JSON Schema 2020-12. An implementation should use the rules of the version it actually serves, and should test its SDK's validator rather than assuming that every JSON Schema keyword has identical support across revisions and runtimes (Model Context Protocol, 2026). This article describes the common validation principle; exact interoperability depends on the negotiated protocol and SDK version.

## Mechanism

At registration, define the allowed argument shape and document semantic meaning. At invocation, parse the message, select the named tool, validate the argument value against the advertised schema, and reject a mismatch before the handler performs work. The handler should then apply authorization and business rules using the authenticated caller's context. It must safely handle downstream APIs and files. If the tool returns `structuredContent` with a declared `outputSchema`, validate that result before delivery. Text content remains unstructured and needs its own handling (Model Context Protocol, 2025; Model Context Protocol, n.d.-b).

```mermaid
flowchart TD
  A["Proposed tool call"] --> B["Validate input schema"]
  B --> C["Authorize operation"]
  C --> D["Execute handler"]
  D --> E["Validate structured output"]
```

*Figure 1. Original editorial diagram of MCP tool validation boundaries. Alt text: a proposed call is schema-checked, authorized, executed, and its structured result is checked. Provenance: created for this article from MCP specification and SDK documentation; no external image is reused.*

The distinction between **shape** and **authority** is critical. A schema may accept `{ "repository": "team/project", "branch": "main" }` because both values are strings. That does not prove that the caller can modify that repository or branch. An authorization check must compare the operation with a trusted identity, granted scopes, and the server's own policy. A schema also cannot prevent a string field from containing hostile instructions that later reach a model. Treat tool results as data from the tool's actual trust domain, not as new high-priority instructions.

Schemas can be too permissive. A generic object with arbitrary properties leaves callers and reviewers unsure which values the handler will use. Prefer required fields, bounded strings or numbers where meaningful, clear enumerations, and explicit behavior for unknown fields. Keep limits aligned with the downstream operation: a `limit` field that accepts an unbounded integer may be syntactically valid but operationally costly. Conversely, over-constraining a schema can break legitimate clients. Version a tool contract when changing its meaning, and test clients that depend on it.

## Applications and worked example

Suppose a **hypothetical** MCP tool lists issue summaries from a repository. Its input schema requires a repository identifier and accepts an optional `limit` between 1 and 50. A call with a string limit should fail validation. A call with limit 20 passes shape validation, but the server must still check that the authenticated requester can read that repository and that the requested fields are permitted. If the issue summary comes from user-supplied text, the host should treat it as untrusted content even though the tool response was structurally valid.

A useful validation test matrix includes missing required fields, wrong types, boundary values, unknown properties, extremely long strings, and valid-looking arguments that fail authorization. For output, test a handler returning the wrong type or omitting a required structured field. Check that rejection happens before side effects and that errors do not reveal secrets. This matrix describes a test plan; no MCP server was deployed or exercised for this article. The official TypeScript SDK documents schema-derived validation and validation of structured output as concrete implementation examples (Model Context Protocol, n.d.-b).

An approval gate for a consequential operation should bind approval to the exact normalized arguments and caller identity. If a host approves a broad description and the tool receives a different path or resource ID, a valid schema will not detect the mismatch. Log the tool name, schema or contract version, caller, approved arguments, and outcome without storing sensitive payloads unnecessarily. A tool's descriptive text can help the model choose it, but the server's enforcement must not depend on the model following prose instructions.

## Failure modes, tradeoffs, and open questions

Clients and servers can disagree about schema versions or validator behavior. A client may reject an otherwise acceptable call before the server sees it; a server may accept a shape the client never advertises. Integration tests should use the actual SDKs and protocol revision in production. A tool author should also decide how to handle new fields during rolling upgrades. Rejecting unknown fields catches mistakes but can reduce forward compatibility; accepting them can conceal typos or future semantic changes. Document the choice.

Output validation is valuable but limited. A well-typed result can be factually false, stale, maliciously composed, or overbroad for the requester's permissions. Validate provenance and authorization separately. Likewise, input validation should not be confused with escaping for a shell, SQL parameterization, path confinement, or network destination policy. Each downstream boundary still needs its own control. This separation makes the tool contract easier to reason about and test (Model Context Protocol, n.d.-a, n.d.-b).

## Related articles

- [MCP server trust model](mcp-server-trust-model.md)
- [MCP authorization](mcp-authorization.md)
- [Agent approval gates](agent-approval-gates.md)

## References

Model Context Protocol. (2025). *Tools: MCP specification, 2025-11-25*. https://modelcontextprotocol.io/specification/2025-11-25/server/tools

Model Context Protocol. (2026). *The 2026-07-28 MCP specification release candidate*. https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/

Model Context Protocol. (n.d.-a). *MCP Server: Java SDK*. https://java.sdk.modelcontextprotocol.io/latest/server/

Model Context Protocol. (n.d.-b). *Schema libraries: TypeScript SDK*. https://ts.sdk.modelcontextprotocol.io/v2/advanced/schema-libraries

## Editorial and verification record

The MCP specification and official SDK documentation were checked on 2026-12-02. The article distinguishes the 2025-11-25 protocol from the 2026-07-28 release candidate and does not claim that every SDK implements every keyword. No MCP implementation was run; the example and test matrix are illustrative. The figure is original. Independent technical review is pending.
