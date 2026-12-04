# MCP Authorization Binds Remote Tool Access to Verified Identities

*Follow the HTTP authorization flow, distinguish token scopes from object permissions, and test the boundaries that keep one MCP server from impersonating another.*

**By Wiki of Ohara Editorial · Published 2026-11-29T05:36:16-08:00**

![MCP client requests a resource-bound token and presents it to a protected server](../media/diagrams/mcp-authorization-feature.svg)

*Figure 1. Three distinct roles in HTTP MCP authorization. Credit: Wiki of Ohara Editorial, original diagram. Provenance: interpretation of the MCP 2026-07-28 authorization specification, checked 2026-12-04; no live flow is depicted.*

Model Context Protocol (MCP) authorization governs access to protected remote MCP servers. The 2026-07-28 specification uses an OAuth-based flow for HTTP transports: an MCP client obtains an access token, an authorization server issues it, and the MCP server validates it as a protected resource (Model Context Protocol, 2026a). This mechanism answers who may reach a server under what token conditions. It does not decide every object-level permission inside a tool.

That distinction matters when an AI assistant can read a ticket, search a repository, or change a cloud resource. A model may select a tool and supply an object identifier, but neither selection nor fluent text proves that the user may access that object. The server must make its own authorization decision using a trusted identity and the requested operation. Otherwise, a valid token can become a path to data outside the user's entitlement.

This article follows the versioned HTTP flow and applies it to a fictional ticket tool. It separates the MCP server, authorization server, client, resource owner, and downstream API roles. The examples are architectural illustrations, not records of a deployed system. No OAuth endpoint, SDK, or token verifier was executed for this revision.

## Separate the Client, Issuer, and Protected Resource

The MCP client is the application connecting an assistant to a server. The protected MCP server is an OAuth resource server: it accepts requests bearing access tokens and validates those tokens before protected work. The authorization server authenticates the resource owner when needed and issues tokens for the intended resource (Model Context Protocol, 2026a). These roles may live in one organization, but combining their deployment does not erase their trust boundaries.

Authorization is optional for MCP implementations. When an HTTP implementation supports it, the specification says it should follow the HTTP authorization profile. A local STDIO server instead obtains credentials through its environment and should not imitate the HTTP OAuth flow (Model Context Protocol, 2026a). A desktop process launched with inherited secrets therefore needs separate process and secret controls, even when the remote HTTP path is well protected.

Tool discovery and tool execution also differ. A tool name, description, and input schema tell a client how to call an operation; they are not a grant of authority. An organization can expose a listing operation while requiring a stronger permission for mutation. The server should define its authorization policy per protected operation and, where necessary, per target object.

## Discover the Issuer and Bind the Token to the Server

For HTTP authorization, the protected server publishes OAuth Protected Resource Metadata. The client uses that metadata to discover the authorization server and its capabilities, then obtains a client ID through the supported registration path (Model Context Protocol, 2026a; Jones et al., 2025). In the 2026-07-28 version, Client ID Metadata Documents are preferred; Dynamic Client Registration is deprecated but retained for compatibility. Discovery data is security-sensitive because it tells a client where credentials and authorization codes may go.

The client includes a `resource` parameter in both the authorization and token requests. It identifies the canonical URI of the MCP server that should receive the token, using the resource-indicator approach in RFC 8707 (Campbell et al., 2020; Model Context Protocol, 2026a). The MCP server must validate that the presented token was issued for it as the intended audience. A signature or a familiar issuer alone cannot make a token meant for another service acceptable.

The client sends an access token in the HTTP `Authorization: Bearer` header on each protected request, never in the URI query string. The MCP server checks validity and audience before executing the request; invalid or expired tokens receive HTTP 401. A valid token with insufficient scope or permission receives HTTP 403 under the versioned profile (Model Context Protocol, 2026a). These responses tell the client whether it needs a new token, a scope upgrade, or a true denial.

![Authorization flow separates metadata discovery, token issuance, and per-request validation](../media/diagrams/mcp-authorization-flow.svg)

*Figure 2. A token is requested for the MCP server and checked before the tool runs. Credit: Wiki of Ohara Editorial, original diagram. Provenance: MCP 2026-07-28 authorization flow and RFC 8707, checked 2026-12-04; arrows simplify optional registration and consent paths.*

## Apply Both Scope and Object Policy to a Ticket Tool

Consider a fictional `read_ticket` tool exposed to an internal assistant. An employee asks for ticket 4821, and the MCP client obtains a token for the ticket server with a read scope. The server validates issuer, token validity, intended audience, and scope before reaching the ticket store. It then checks whether this employee may read ticket 4821 under the organization's access policy. Passing the first set of checks does not imply passing the last one.

Suppose the same employee requests a ticket restricted to a different incident team. The token may remain valid and correctly scoped, yet the object-level decision should deny access. A model's assertion that the ticket is relevant cannot override the server's policy. The example illustrates defense in depth; it does not claim any particular MCP SDK enforces object permissions automatically.

Now suppose the assistant tries to update a ticket. The server can challenge for a write scope using HTTP 403 and a `WWW-Authenticate` header that identifies the scope needed for that operation. The 2026-07-28 profile directs clients to combine newly requested scope with previously granted scope when attempting step-up authorization, and to limit repeated retries (Model Context Protocol, 2026a). Receiving a broader token still does not authorize a particular update if the user's object role forbids it.

## Defend Against Token Confusion and Discovery Abuse

Token passthrough is a dangerous shortcut. If an MCP server accepts a token intended for a downstream API and forwards it unchanged, it loses the audience boundary that separates the two services. The MCP security guidance calls this an anti-pattern and warns that it can bypass server controls and weaken auditability (Model Context Protocol, 2026b). A proxy should validate the token intended for itself and use a distinct, authorized downstream credential or exchange pattern.

OAuth discovery also creates outbound-request risk for server-side clients. A malicious server can advertise metadata or endpoint URLs aimed at private networks, local services, or cloud metadata addresses. The MCP guidance recommends validating discovery and redirect destinations, applying network egress controls, and accounting for DNS changes between checking and connecting (Model Context Protocol, 2026b). The precise network policy depends on whether the client runs on a workstation, in a container, or inside a trusted service network.

An MCP proxy that uses one static downstream client identity for many upstream MCP clients can become a confused deputy. The security guidance describes a failure mode in which a remembered downstream consent decision is mistaken for consent to a different upstream client. It calls for per-client consent and careful redirect and state validation in that architecture (Model Context Protocol, 2026b). These are design checks for affected proxy deployments, not evidence that every MCP server has this flaw.

![Decision matrix contrasts missing token, wrong audience, insufficient scope, and denied ticket access](../media/diagrams/mcp-authorization-decisions.svg)

*Figure 3. Distinct denials reveal different trust boundaries. Credit: Wiki of Ohara Editorial, original diagram. Provenance: MCP 2026-07-28 HTTP error rules and the article's fictional ticket policy, checked 2026-12-04; no endpoint results were measured.*

## Verify Denials Before Trusting a Deployment

A practical review starts with the protected resource metadata and the authorization server it names. Confirm that the resource identifier, issuer, client registration method, redirect URI, and requested scopes match the architecture. Check that the client validates a returned issuer before sending an authorization code to a token endpoint when the versioned rules require it (Model Context Protocol, 2026a). A diagram should show each issuer and audience explicitly, especially when a proxy reaches a second API.

Then exercise a matrix of allowed and denied requests in a nonproduction environment. Include no token, expired token, untrusted issuer, wrong audience, insufficient scope, valid scope but forbidden object, and a genuinely allowed request. Check tool listing and execution independently, because the two paths may expose different data. For every denial, verify that the sensitive operation was not invoked and that the response code and challenge match the intended policy.

Finally, inspect logs and SDK behavior for the actual versions deployed. Useful records identify principal, client, resource, tool, decision, and outcome without storing bearer tokens or secret-bearing arguments. Test token renewal, permission changes, and revocation behavior according to the chosen authorization server. The checks described here are a proposed test plan; this revision performed source, structure, link, metadata, and SVG checks only, with no live authorization test or independent technical review.

## What's Next?

Map every remote MCP server to its authorization server, canonical resource URI, accepted token audience, and required scopes. Add an object-level policy for each tool that reads or changes a protected resource. Treat an assistant's tool choice and arguments as requests for a decision, not as the decision itself.

Implement the denial matrix before connecting valuable data. Preserve evidence of issuer and audience validation, step-up behavior, object checks, and safe logs for the particular SDK and deployment. Revisit the controls when the protocol version, token issuer, proxy topology, or downstream API changes.

## Related Articles

- [Model Context Protocol](model-context-protocol.md)
- [MCP server trust model](mcp-server-trust-model.md)
- [AI threat modeling](ai-threat-modeling.md)

## Sources and References

Campbell, B., Bradley, J., & Tschofenig, H. (2020). *Resource indicators for OAuth 2.0* (RFC 8707). Internet Engineering Task Force. https://www.rfc-editor.org/rfc/rfc8707

Jones, M. B., Hunt, P., & Parecki, A. (2025). *OAuth 2.0 protected resource metadata* (RFC 9728). Internet Engineering Task Force. https://www.rfc-editor.org/rfc/rfc9728

Model Context Protocol. (2026a). *Authorization* (Specification version 2026-07-28). https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization

Model Context Protocol. (2026b). *Security best practices* (2026-07-28 documentation). https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices

## About the Author

Wiki of Ohara Editorial prepared this article. No individual author, credential, or independent technical reviewer is attributed to this revision.
