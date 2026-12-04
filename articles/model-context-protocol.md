# Model Context Protocol Connects AI Hosts to External Capabilities

*Understand MCP hosts, clients, servers, tools, resources, and prompts before connecting an assistant to local processes or remote services.*

**By Wiki of Ohara Editorial · Published 2026-11-29T00:25:24-08:00**

![One AI host manages separate MCP clients connected to local and remote servers](../media/diagrams/model-context-protocol-feature.svg)

*Figure 1. A host coordinates one client per MCP server while retaining connection policy. Credit: Wiki of Ohara Editorial, original diagram. Provenance: MCP 2026-07-28 specification and architecture, checked 2026-12-04; no live connection is depicted.*

Model Context Protocol (MCP) is an open protocol for connecting an AI application to external data and capabilities. A host application manages clients that communicate with servers, which can expose tools, resources, and prompts (Model Context Protocol, 2026e). MCP standardizes messages and feature discovery across integrations. It does not certify a server, grant a user permission to act, or determine whether returned content is trustworthy.

For a practitioner, MCP is a boundary between a model-driven workflow and systems such as files, repositories, databases, and SaaS APIs. The model may select a tool based on its description, but the host and server still have to enforce user intent and backend access. A local server process can inherit machine privileges; a remote server can receive authorized requests over HTTP. Both configurations need deliberate credential and data-handling choices.

This article explains the current 2026-07-28 protocol structure, a fictional GitHub-centered workflow, and the failure modes that matter during integration. It gives enough context to choose among a resource, prompt, and tool without treating those primitives as interchangeable. No MCP server, host, model, or transport was operated for this revision. The diagrams are original interpretations of the versioned specification.

## Map the Host, Client, and Server Roles

The host is the AI application and coordinator. It creates client instances, controls connections, applies security policy and consent, and decides what context reaches the model (Model Context Protocol, 2026a). Each client communicates with one server, while the host can maintain several client instances. A server supplies a focused set of capabilities and may be a local process or remote service.

The server does not need to see the host's entire conversation or the internal state of other servers. The host can choose what request context it sends, so the actual privacy boundary depends on that choice. A repository server and an email server remain separate protocol endpoints even when one assistant uses both. If text returned by the repository server influences an email request, the host must independently evaluate the second action.

The 2026-07-28 protocol core is stateless: each request carries version and client capability information, and the host can discover server capabilities through the protocol (Model Context Protocol, 2026e, 2026a). Older implementations may follow the 2025-era initialization handshake. Record the host, server, SDK, and protocol versions in an integration review. Compatibility claims are meaningful only for the versions actually connected.

## Choose Tools, Resources, and Prompts by Purpose

A resource provides context or data and has a URI. An application can let a user select a resource, search available resources, or include them automatically under its own policy (Model Context Protocol, 2026d). A repository document or database schema can be a resource when the assistant needs evidence. The host should retain its source and revision so a later answer can be checked against what the model saw.

A tool is an operation the model can request, such as searching issues or creating a ticket. Its name and input schema describe how to call it; an optional output schema can describe structured results (Model Context Protocol, 2026f). A tool may have side effects, so a host should show consequential calls and allow a human to deny them where appropriate. Schema validation checks argument shape but cannot establish authorization for the requested object.

A prompt is a server-defined template that a client can discover and retrieve with arguments. The specification describes prompts as user-controlled in selection, even though the server authors their content (Model Context Protocol, 2026c). A prompt can organize a workflow but cannot grant permission to read a repository or send a message. The host should preserve the distinction between a user selecting a template and the server's text trying to assert authority.

![Three MCP primitives compare source data, model-invoked operations, and user-selected templates](../media/diagrams/model-context-protocol-primitives.svg)

*Figure 2. Resources, tools, and prompts serve distinct purposes. Credit: Wiki of Ohara Editorial, original diagram. Provenance: MCP 2026-07-28 resource, tool, and prompt specifications, checked 2026-12-04; examples are illustrative.*

## Follow a GitHub-Centered Request Through MCP

Suppose a fictional user asks an assistant for the current deployment procedure stored in a repository. A read-oriented server can expose the document as a resource or provide a search tool that returns its path and revision. The host passes the retrieved content to the model as evidence, and the model summarizes it for the user. The document text remains externally supplied data even if the retrieval succeeded.

The user then asks the assistant to open an issue proposing a change. That requires a separate state-changing tool. The host should show the exact repository, issue title, and body before approval, and the server should verify that the caller can create an issue there. A broad tool schema or a model's confidence cannot substitute for those checks. This is a fictional workflow, not a tested GitHub integration.

If the tool call times out, the host should not assume it failed. The issue might have been created before the response was lost. The workflow can query the target system or use an idempotency mechanism where available before retrying. This distributed-systems problem becomes more consequential when a model automatically proposes retries, so the host should surface the uncertain outcome to the user.

## Compare Local and Remote Transport Boundaries

The standard 2026-07-28 transports are STDIO and Streamable HTTP. STDIO carries newline-delimited messages over streams attached to a client-launched subprocess. Streamable HTTP sends each message as an HTTP POST to an MCP endpoint, with a JSON response or request-scoped event stream (Model Context Protocol, 2026g). The protocol meanings remain the same, while framing, metadata mirroring, and cancellation differ by transport.

A local STDIO server can inherit its process account's filesystem, environment, and network access. No network listener is required for the protocol channel, but that does not sandbox the subprocess. Limit its working directory and credentials according to what it actually needs. Review the package source and update path because an installed server is executable code in the host's environment.

A remote HTTP server adds endpoint identity, transport security, and token handling. If protected, it validates a token issued for its own resource and applies operation-level permissions; the client must not send a token intended for some other service (Model Context Protocol, 2026b). The authorization server, MCP server, and downstream API can be separate principals. Record those roles rather than describing the whole path as a single authenticated connection.

![Local subprocess and remote HTTP server show different credential and isolation boundaries](../media/diagrams/model-context-protocol-transports.svg)

*Figure 3. STDIO and HTTP preserve protocol meaning but expose different operational boundaries. Credit: Wiki of Ohara Editorial, original diagram. Provenance: MCP 2026-07-28 transport and authorization specifications, checked 2026-12-04; no host configuration was tested.*

## Verify an Integration Before Expanding Authority

Start with an inventory of the server's source, version, transport, tools, resource URIs, prompt templates, data categories, and credentials. Inspect the full tool definitions and test a low-privilege account before connecting sensitive systems. Confirm that the host displays the server and operation it is about to invoke. For any state-changing tool, verify the exact target and arguments that approval covers.

Test successful reads and expected denials. A denied write, wrong target object, expired or wrong-audience token, and malicious instruction embedded in retrieved data probe different controls. The server should enforce backend permissions even if the host makes a mistake; the host should not treat server output as a user command. Record whether a timeout might leave a side effect and how the integration resolves that uncertainty.

Keep an operational record of server and SDK versions, schema revisions, source paths, authorization decisions, request identifiers, and outcomes without retaining unnecessary secrets. Retest after a server upgrade or permission change. This revision checked the MCP specification and its architecture, primitive, transport, and authorization pages, then checked article structure, links, metadata, and SVG XML locally. No live MCP protocol exchange or independent technical review was performed.

## What's Next?

Choose one narrow, read-only use case and map the host, client, server, backend, and credential boundaries. Decide whether its information belongs in a resource, a tool result, or a prompt template. Test the actual host and server versions with known inputs and expected denials before granting a broader capability.

When adding actions, bind approval to exact arguments and verify backend authorization independently. Preserve source and revision information in returned evidence, and treat a timeout as an uncertain outcome until the target system confirms state. MCP gives integrations a shared protocol; the deployment remains responsible for trust, access, and recovery.

## Related Articles

- [MCP authorization](mcp-authorization.md)
- [MCP server trust model](mcp-server-trust-model.md)
- [MCP tool schema validation](mcp-tool-schema-validation.md)

## Sources and References

Model Context Protocol. (2026a). *Architecture* (Specification version 2026-07-28). https://modelcontextprotocol.io/specification/2026-07-28/architecture

Model Context Protocol. (2026b). *Authorization* (Specification version 2026-07-28). https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization

Model Context Protocol. (2026c). *Prompts* (Specification version 2026-07-28). https://modelcontextprotocol.io/specification/2026-07-28/server/prompts

Model Context Protocol. (2026d). *Resources* (Specification version 2026-07-28). https://modelcontextprotocol.io/specification/2026-07-28/server/resources

Model Context Protocol. (2026e). *Specification* (Version 2026-07-28). https://modelcontextprotocol.io/specification/2026-07-28

Model Context Protocol. (2026f). *Tools* (Specification version 2026-07-28). https://modelcontextprotocol.io/specification/2026-07-28/server/tools

Model Context Protocol. (2026g). *Transports: Overview* (Specification version 2026-07-28). https://modelcontextprotocol.io/specification/2026-07-28/basic/transports

## About the Author

Wiki of Ohara Editorial prepared this article. No individual author, credential, or independent technical reviewer is attributed to this revision.
