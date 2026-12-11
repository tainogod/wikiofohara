# Agent Identity and Delegation Make Automated Actions Traceable to Authority

*An agent needs a distinct execution identity, bounded user delegation, resource-specific tokens, and audit evidence for every consequential tool call.*

**By Wiki of Ohara Editorial · Published 2026-12-11T12:07:40-08:00**

![A user authorizes an agent service which obtains a scoped token for one resource](../media/diagrams/agent-identity-delegation-feature.svg)

*Figure 1. A delegated action identifies the user, executing agent, and receiving resource separately. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Conceptual design based on RFC 8693 and RFC 8707; no identity deployment is depicted.*

An AI agent may read a repository, open a ticket, or send a message through a tool. Each action raises two identity questions: which software instance made the call, and on whose authority did it act? A service account alone answers the first question poorly if many agents share it, and a user token alone can conceal which automated process used it (Jones et al., 2020).

Delegation is a bounded grant that lets an actor perform specified actions for a subject. It differs from impersonation, in which the downstream service sees the subject without a separately represented actor. OAuth token exchange defines ways to request a token and represent actor information, but the authorization server and resource service still need policy for what a particular actor may do (Jones et al., 2020).

This article covers identity attribution, token exchange, resource and scope restriction, revocation, audit, and test cases for tool-using agents. The fictional examples describe architecture rather than an observed incident. RFC 8693, RFC 8707, RFC 9449, and current MCP authorization guidance were checked on December 11, 2026; no identity provider or agent tool was deployed for this entry.

## Separate User, Agent, Client, and Resource Identities

The user is the person or organization requesting an outcome. The agent is the executing workflow that selects and invokes tools; the OAuth client is the registered software component requesting tokens; the resource server is the API receiving a token. These roles can be implemented by fewer processes, but their policy meanings should remain distinct. A log that says only “service-account-1 changed a file” loses the requester's identity and the agent run that made the decision.

An agent may also act without a user, such as a scheduled inventory job. In that case, its authority comes from an organization-approved workload identity, not a fictional human principal. Record the owner, purpose, environment, and expiry of that grant. Do not label an unattended service action as user delegated merely because a person originally installed the software.

For an interactive task, bind a run to the user's authenticated session and the exact approved operation. A stable agent instance ID and a per-run ID help distinguish concurrent work. The receiving API should learn enough to evaluate policy without receiving a full conversation or unnecessary personal data. Identity information is an input to authorization, not a permission in itself.

## Exchange Tokens Across Explicit Trust Boundaries

OAuth 2.0 Token Exchange defines a request in which a client can present a subject token and, for delegation, an actor token. The resulting token can represent both the subject and the current actor through the `act` claim for JWT profiles (Jones et al., 2020). That representation supports attribution, but the presence of a claim does not itself establish that delegation was authorized. The issuing server must validate the presented tokens and decide whether the requested delegation is allowed.

Consider a fictional agent asked to read one project repository and create a draft issue. The agent first receives a narrowly scoped grant for that project, then exchanges it for a token intended for the issue API if the architecture requires a new resource boundary. It should not send the repository token directly to an unrelated issue service. RFC 8707 explains how a client can identify the target resource so the authorization server can restrict the token audience (Campbell et al., 2020).

The token should carry only the permissions and lifetime needed for the next operation. A short expiry limits persistence, while a resource-specific audience reduces the chance that one API's token works at another. Scope describes permitted access; audience describes the intended recipient. Both checks belong at the receiving resource, along with issuer, signature, expiry, and any relevant policy state.

![Subject token and actor evidence enter an authorization server that issues a resource-specific token](../media/diagrams/agent-identity-delegation-exchange.svg)

*Figure 2. A fresh resource token preserves the authority chain instead of forwarding the first token. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Interpretation of RFC 8693 token exchange and RFC 8707 resource indicators; not a transcript of a live exchange.*

## Bind Every Tool Call to a Decision Record

A tool gateway should evaluate the user, agent, requested action, target resource, and current policy before invoking a sensitive operation. Some actions can be allowed under a standing grant; others need explicit confirmation. An approval should identify the intended effect, target, and expiry, then be consumed by the authorized call. An approval for reading one repository cannot silently authorize publishing to another.

For each consequential call, record a correlation ID, authenticated actor, requesting subject, tool name, resource, policy version, decision, and outcome. Protect that log from alteration and unnecessary exposure of secrets or document contents. The result may differ from the decision: an authorized call can fail at the API, and a successful API response may still require verification of the resulting state. This distinction matters for incident investigation and retry handling.

MCP's authorization guidance treats an HTTP-based MCP server as a protected resource that validates access tokens for its own audience (Model Context Protocol, 2026). A host may connect to several servers, each with different scopes and trust. Passing a token meant for one server to another erases that boundary. A tool name or model-generated plan cannot substitute for the receiving service's authorization check.

## Limit Credential Exposure and Revocation Delay

Bearer tokens can be used by whoever possesses them until they expire or are revoked. Keep them out of prompts, model-visible tool results, and routine logs. Store refresh credentials in a dedicated secret store controlled by the client or gateway. Do not let an agent copy a broad token into a shell environment merely because it is the easiest way to invoke a tool.

Sender-constrained tokens can narrow the damage from a stolen token. DPoP binds an access token to a key whose possession must be proven at use time, though it does not prevent an attacker who controls the client from initiating new authorized requests (Fett et al., 2023). Key storage, clock tolerance, replay handling, and resource support all affect the real protection. This entry does not claim that a particular agent platform implements DPoP.

Revocation must be tested at the boundary where a call is accepted. A user may withdraw an agent's grant while a task is queued, or an administrator may disable an agent identity during an investigation. Cached authorization, long-lived tokens, and retries can delay that change. Define acceptable revocation latency, reject stale grants at high-risk actions, and record when a retry used an earlier authorization decision.

![A review matrix checks valid delegation wrong audience expired grant and revoked approval](../media/diagrams/agent-identity-delegation-tests.svg)

*Figure 3. Negative cases test authority and identity, not merely whether the agent can finish a task. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Original proposed validation matrix grounded in OAuth standards; no test environment was run.*

## Test the Full Authority Chain

Begin with an inventory of every agent, client registration, token issuer, downstream resource, and credential store. For a representative action, draw the authorization path from the initial user request through approval, token issuance, tool call, and resulting state. Check where the actor and subject identities are preserved and where they disappear. A gap in attribution is a design defect even if the action itself was allowed.

Create controlled negative tests: a token for the wrong audience, a scope that permits reading but not writing, an expired grant, a revoked user, and a concurrent run using a different principal. Inspect both API decisions and audit records. Include a retry after revocation to determine whether queued work rechecks authority. These are proposed tests; none was executed for this article.

Agent permission boundaries and approval gates cover adjacent decisions, but identity delegation asks a distinct question: whose rights does the agent exercise at each step, and can that chain be verified afterward? A design should state whether each call uses direct user authorization, a service-owned workload grant, or a delegated token. Ambiguous “on behalf of” labels should be replaced with explicit issuer, subject, actor, audience, scope, and expiry evidence.

## What's Next?

Choose one tool action that changes external state and map its full identity chain. Identify the user or workload that authorizes it, the agent instance that executes it, and the API that receives the call. Limit the token to that API and action, then verify that a wrong audience or revoked grant fails at the receiving service.

Preserve enough nonsecret evidence to explain a successful action and a denied one. This article is a researched draft based on checked standards and documentation; it has no deployed identity test or independent technical review. Revisit the design as agent protocols, OAuth profiles, and organizational policy change.

## Related Articles

- [Agent permission boundaries](agent-permission-boundaries.md)
- [Agent approval gates](agent-approval-gates.md)
- [MCP authorization](mcp-authorization.md)

## Sources and References

Campbell, B., Bradley, J., & Tschofenig, H. (2020). *Resource indicators for OAuth 2.0* (RFC 8707). RFC Editor. https://www.rfc-editor.org/rfc/rfc8707.html

Fett, D., Campbell, B., Bradley, J., Lodderstedt, T., Jones, M., & Waite, D. (2023). *OAuth 2.0 demonstrating proof of possession (DPoP)* (RFC 9449). RFC Editor. https://www.rfc-editor.org/rfc/rfc9449.html

Jones, M., Nadalin, A., Campbell, B., Bradley, J., & Mortimore, C. (2020). *OAuth 2.0 token exchange* (RFC 8693). RFC Editor. https://www.rfc-editor.org/rfc/rfc8693.html

Model Context Protocol. (2026). *Authorization*. MCP specification, revision 2026-07-28. https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
