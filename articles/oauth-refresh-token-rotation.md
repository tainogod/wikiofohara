# Rotate OAuth Refresh Tokens to Detect Replay and Limit Persistent Access

*A refresh token can outlive an access token; rotation links each renewal to one token generation and exposes suspicious reuse.*

**By Wiki of Ohara Editorial · Published 2026-12-07T00:08:00-08:00**

![A token family advances from one refresh token to the next while reuse of an old generation triggers a replay decision](../media/diagrams/oauth-refresh-rotation-feature.svg)

*Figure 1. Rotation replaces a token during renewal and treats old-token reuse as suspicious. Credit: Wiki of Ohara Editorial, original diagram. Provenance: schematic of RFC 9700 refresh-token guidance; it does not represent a tested provider.*

An OAuth refresh token lets a client ask an authorization server for a new access token without sending the resource owner through the browser authorization flow again. Its lifetime can make it a more valuable target than a short-lived access token. Refresh-token rotation replaces the presented refresh token with a new one at renewal, making the prior value unusable. Reuse of an invalidated token can reveal that more than one party obtained a member of the token family (Hardt, 2012; Lodderstedt et al., 2025).

Rotation is not a synonym for revocation or expiration. A token may be revoked by the user or client, expire under policy, or be replaced by a new generation after a legitimate renewal. These events have different signals and recovery paths. A system that simply issues a new token but leaves all earlier tokens valid has not provided the replay-detection property of rotation.

This article concentrates on the renewal lifecycle and how to evaluate it for browser, mobile, and server-side clients. It complements the initial authorization-code flow but does not duplicate that exchange. The examples are conceptual; no provider was tested or token minted for this entry. RFC 9700 and the related OAuth specifications were checked on 2026-12-07.

## Follow the Token Family Across Renewals

After a client obtains a grant, the authorization server may issue a refresh token along with an access token. The client presents the refresh token at the token endpoint using the refresh-token grant, and the server may issue a new access token (Hardt, 2012). Under rotation, it also issues a new refresh token and invalidates the old one. The client must persist the replacement safely before its next renewal.

The server needs a way to recognize related token generations. If an old value reappears after replacement, it may indicate that a stolen copy and the legitimate client are both using the grant. RFC 9700 describes replay detection for public clients through sender-constrained refresh tokens or rotation, and discusses invalidating the active token family when reuse is detected (Lodderstedt et al., 2025). The exact response depends on the server's policy and should be documented.

The family model also explains why storage and concurrency matter. Two legitimate requests that use the same token almost simultaneously can create a reuse signal if the client fails to coordinate renewal. A robust client serializes refresh attempts or uses an atomic update so only one request consumes the current value. Treat a reuse alert as a security signal requiring investigation, while checking for duplicate requests and retry behavior before attributing it to theft.

## Protect the Exchange and the Client Copy

The refresh token travels to the authorization server's token endpoint over TLS. It should not be placed in a browser URL, analytics event, client-visible log, or model prompt. A confidential client can protect a server-side store and authenticate at the endpoint; a public client cannot rely on a bundled static secret. Both must handle local compromise and backup copies. Rotation limits replay but does not prevent an attacker with ongoing access to the client from stealing each replacement.

An illustrative mobile application receives token generation R1 after authorization. It later exchanges R1 and receives R2, then stores R2 atomically and deletes R1 from its active store. If a delayed second request presents R1, the server treats the reuse according to its policy. A network timeout creates ambiguity: the first exchange may have succeeded even if the client did not receive the response. The client should follow provider guidance rather than blindly retrying a non-idempotent refresh.

Bind the renewal to the original grant's scope and resource audience. Refreshing must not silently elevate access beyond what the owner authorized. RFC 9700 advises limiting refresh-token scope and binding it to the consented resources (Lodderstedt et al., 2025). A resource server still evaluates each new access token. The existence of a refresh token is not proof the user retains every former permission.

![A sequence diagram shows the client exchanging R1 for R2 and a later R1 presentation entering a reuse branch](../media/diagrams/oauth-refresh-rotation-sequence.svg)

*Figure 2. A previous generation should not renew access after replacement. Credit: Wiki of Ohara Editorial, original diagram. Provenance: RFC 6749 and RFC 9700; timeout and concurrency handling are implementation concerns.*

## Distinguish Revocation, Expiry, and Reuse

OAuth token revocation defines an endpoint through which a client can ask the server to invalidate a token (Lodderstedt et al., 2013). Logout, account disconnect, suspected compromise, and administrator action may trigger revocation. Expiration is a separate server policy, and rotation occurs during renewal. A response playbook should name which event happened, which token generation was affected, and whether the entire grant remains valid.

When reuse is detected, a server may invalidate the active family because it cannot reliably tell which party holds the legitimate copy. The user may need a new authorization flow. The client should present a clear reauthentication path and avoid looping through repeated refresh attempts. The security log should include a safe token-family identifier and event time, not the raw token value. This lets responders correlate activity without turning logs into a second credential store.

An expired or revoked token can also produce a renewal error without theft. Check issuer status, recent password or consent changes, device state, clock assumptions, and client retry logs. A single `invalid_grant` response is not a confirmed compromise. Conversely, repeated successful renewals from unusual contexts can matter even without a reuse event, especially if the server lacks sender constraints. Use multiple evidence sources before concluding impact.

## Examine Failure Modes and Operational Limits

Rotation does not solve token theft when an attacker controls the live client process. That attacker can observe the new value as it arrives or issue requests before the legitimate client. Sender-constrained tokens, device integrity, short lifetime, scope reduction, and anomaly monitoring address different parts of the threat. No one layer guarantees that a compromised endpoint cannot act as the client (Lodderstedt et al., 2025).

Server-side race handling must be deliberate. If the server accepts both R1 and R2 for an unlimited grace period, the reuse signal weakens. If it rejects all near-simultaneous traffic, legitimate multi-tab or multi-instance clients may experience forced reauthentication. The policy should define any grace window, its threat tradeoff, and how the client coordinates refresh. A product's advertised “rotation” feature does not reveal these details.

Refresh-token retention also matters for backups, crash dumps, browser storage, and support tooling. A backup may restore an obsolete token generation, producing an apparent replay. Storing raw tokens in helpdesk tickets can bypass every runtime control. Inventory all copies and deletion paths, then test how the application behaves after restore or revocation. This article does not assert a particular provider's storage guarantees.

![A decision map separates ordinary expiry, explicit revocation, concurrent retry, and suspected replay with different next actions](../media/diagrams/oauth-refresh-rotation-decisions.svg)

*Figure 3. Similar renewal errors can have different causes and responses. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of RFC 7009 and RFC 9700; no incident or provider behavior is claimed.*

## Validate the Client and Server Contract

In a test environment, record the provider's documented refresh policy, client type, token expiry, rotation rule, and revocation endpoint. Exercise one successful renewal and confirm the returned replacement is stored and the old value is no longer used. Then test a controlled old-token presentation and record the documented server response. Use synthetic accounts and redact every credential from traces.

Test a timeout and two concurrent renewal attempts. The important observation is whether the client recovers without an infinite retry loop, lost grant, or unnoticed multiple active generations. Confirm that logout or disconnect invokes revocation where supported and clears local copies. The test should also verify that refreshed access remains within the original grant's scope. No such test was run for this article.

Record server version, client build, test cases, and reviewer. A hosted provider can change policy without an application update, so revisit the contract after product changes. Preserve the distinction between an automated protocol check and an independent security assessment. This entry is a researched draft with no attributed reviewer.

## What's Next?

Map the refresh-token family for one integration, including issuance, storage, renewal, error handling, revocation, and logs. Ask the provider whether it uses rotation or sender constraint for public clients. Test old-token rejection and concurrent renewal under a synthetic account.

Use the evidence to fix unsafe retries and token storage before extending session lifetime. Keep raw token values out of the report. Independent technical review and a live provider check remain pending for this entry.

## Related Articles

- [OAuth authorization code flow](oauth-2-0-authorization-code-flow.md) — trace initial grant and PKCE.
- [Secrets management](secrets-management.md) — govern token storage and rotation.
- [OpenID Connect ID tokens](openid-connect-id-tokens.md) — distinguish identity from API delegation.

## Sources and References

Hardt, D. (2012). *The OAuth 2.0 authorization framework* (RFC 6749). RFC Editor. https://www.rfc-editor.org/rfc/rfc6749

Lodderstedt, T., Bradley, J., Labunets, A., & Fett, D. (2025). *Best current practice for OAuth 2.0 security* (RFC 9700). RFC Editor. https://www.rfc-editor.org/rfc/rfc9700

Lodderstedt, T., Dronia, S., & Scurtescu, M. (2013). *OAuth 2.0 token revocation* (RFC 7009). RFC Editor. https://www.rfc-editor.org/rfc/rfc7009

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
