# MCP authorization

> **Last updated:** 2026-11-29 13:34 UTC

> **Article status:** Researched draft · **Scope:** authorization for HTTP-based Model Context Protocol servers · **Sources checked:** 2026-11-29 · **Technical review:** pending

**Model Context Protocol (MCP) authorization** controls whether a client may access a protected remote MCP server on behalf of a resource owner. The 2026-07-28 specification defines an OAuth-based flow for HTTP transports. A protected MCP server acts as a resource server; an authorization server issues access tokens; and a client obtains and presents a token. This transport-level mechanism does not replace the application's per-user decision about which tool may act on which object (Model Context Protocol, 2026).

## Background and terminology

MCP can expose tools, resources, and prompts to an AI application. A tool name or JSON schema tells a client how to make a request, not whether the caller is entitled to execute it. Authorization is optional for MCP implementations, but HTTP implementations that support it should follow the specification. The specification explicitly treats STDIO differently: a local subprocess receives credentials through its environment and should not imitate the HTTP OAuth flow (Model Context Protocol, 2026).

**Scopes** express requested permissions, while **audience** or resource binding limits where a token may be used. A token issued for one service must not be accepted by an unrelated MCP server merely because its signature is valid. The resource server must verify token validity and enforce the permissions needed for the requested operation. The authorization server and resource server can be separate systems; their roles should be recorded separately in an architecture diagram (Model Context Protocol, 2026).

## Mechanism

For an HTTP server, the MCP client discovers protected-resource metadata, finds the associated authorization server, obtains a client identity, and requests a token for the protected resource. The authorization server authenticates or obtains consent as needed and issues the token. The client presents it in an HTTP authorization header on subsequent protected requests. The MCP server checks the token and scopes before handling the request. The 2026-07-28 specification calls for protected-resource metadata and describes client registration options, with Client ID Metadata Documents preferred over deprecated Dynamic Client Registration (Model Context Protocol, 2026).

```mermaid
sequenceDiagram
  participant C as MCP client
  participant R as MCP server
  participant A as Authorization server
  C->>R: Discover protected resource
  C->>A: Request token for resource
  A-->>C: Access token
  C->>R: Tool request with token
  R-->>C: Authorized result or denial
```

*Figure 1. Original role diagram for HTTP MCP authorization. Alt text: the client discovers the protected server, obtains a token from an authorization server, and presents it to the MCP server. Provenance: original diagram based on the MCP 2026-07-28 authorization specification; it omits protocol error detail.*

## Applications and worked example

Suppose a team exposes a ticket-reading MCP tool to a company assistant. An employee asks for a ticket summary. The client authenticates through the organization's authorization server and receives a token intended for the ticket MCP server with a read scope. The server verifies the token and checks whether the employee can read that particular ticket before returning its content. A valid token with a broad read scope is not sufficient if the ticket is restricted to another team. This is an illustrative policy design, not a tested deployment.

The server should record the principal, client, requested tool, required scope, resource identifier, decision, and outcome while avoiding secret-bearing arguments. A denied request should remain denied even if the model reformulates its text. The model's confidence, the prompt, and tool-discovery metadata are not independent authorization decisions.

## Failure modes, tradeoffs, and open questions

Accepting a token meant for another server, passing an upstream token through without verifying its audience, or trusting a model-selected resource identifier can cross an authorization boundary. A server may also expose a low-risk listing operation and a high-risk mutation through one connection; each operation needs an appropriate policy. Token expiration and revocation require a practical handling path so a stolen or withdrawn credential does not remain useful longer than intended (Model Context Protocol, 2026).

The protocol defines interoperable authorization plumbing; organizations still decide which identities, resources, and actions belong together. An administrator should test both allowed and denied cases, including a token for the wrong audience, before treating a deployment as protected.

## Operational verification

A focused test matrix should include an unauthenticated request, an expired token, a token issued by an untrusted issuer, a token with the wrong audience, a valid token missing a required scope, and a valid token for a user who lacks access to the specific object. Each case should produce an expected denial before the sensitive operation runs. Add a successful case to ensure the server is not merely rejecting every request. Test tool listing and tool execution separately, because discovering a tool and invoking it can have different policies. Review logs to confirm that they capture the decision without storing bearer tokens. These tests are design recommendations; none was run for this article. A deployment should also verify the particular SDK version's behavior, since an SDK abstraction may add or omit checks that the protocol text requires.

## Related articles

- [Model Context Protocol](model-context-protocol.md)
- [Tool calling](tool-calling.md)
- [AI threat modeling](ai-threat-modeling.md)

## References

Model Context Protocol. (2026). *Authorization* (Specification version 2026-07-28). https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization

## Editorial and verification record

The versioned MCP specification was checked on 2026-11-29. The ticket example and diagram are original illustrations. No OAuth deployment or SDK was tested; version-specific behavior should be checked against the implementation in use. Markdown structure and internal links were checked automatically. Independent technical review is pending.
