# OpenID Connect ID Tokens: Validate Identity Without Confusing API Access

*Learn what an ID token proves, how an application validates it, and where authentication ends before local authorization and API access begin.*

**By Wiki of Ohara Editorial · Published 2026-11-30T00:10:36-08:00**

![OpenID Provider sends an ID token to the relying party for login while a distinct access token is intended for an API](../media/diagrams/openid-connect-id-tokens-feature.svg)

*Figure 1. ID tokens and access tokens have different recipients and purposes. Credit: Wiki of Ohara Editorial, original diagram. Provenance: conceptual synthesis of OpenID Connect Core and OAuth 2.0 Security Best Current Practice checked 2026-12-04; no live identity deployment is depicted.*

An OpenID Connect (OIDC) ID token conveys assertions about a user's authentication to a client application, called the relying party. It is normally a JSON Web Token (JWT) issued by an OpenID Provider (OP). Its audience is the client, so an API must not accept it as proof of access merely because the token is signed and contains familiar claims (OpenID Foundation, 2023a).

The distinction matters in an internal wiki, developer portal, or GitHub-connected service. A login can yield both an ID token for the application and an OAuth access token for a protected API. If the application treats either token as interchangeable, it can accept a token issued for the wrong recipient or confuse authentication with permission to perform a task.

This article covers ID token meaning and relying-party validation in the authorization-code flow, with related security considerations. It uses fictional identifiers and a proposed test plan; no provider tenant, token, or code exchange was operated for this revision. Flow-specific rules for implicit and hybrid responses require additional checks described in the OpenID Connect specification.

## Identify the Token and Its Intended Recipient

OpenID Connect adds an identity layer to OAuth 2.0. The OP authenticates the user and issues an ID token to the client, while an access token is intended to authorize requests to a resource server under the applicable OAuth design. The ID token answers a narrow question: what authenticated subject did this configured issuer assert to this configured client? It does not decide whether the subject may administer a repository or call every API at that issuer (OpenID Foundation, 2023a).

The required ID token claims include `iss` for issuer, `sub` for subject, `aud` for audience, `exp` for expiration, and `iat` for issuance time. An application should identify an account by the issuer and subject together, because a subject value is unique within an issuer's namespace, not across all providers. A displayed email address can change, and an `email_verified` value has a particular provider meaning; neither is a safe universal replacement for the issuer-subject pair (OpenID Foundation, 2023a).

The JWT form is a transport format, not a validation result. Decoding its header and payload makes claims readable but does not establish who issued them or whether the intended client was named. Likewise, a valid cryptographic signature alone does not prove that a token belongs to this login transaction. The application must enforce protocol context before creating its own session.

## Bind the Code Flow to the Browser Session

In the authorization-code flow, the client sends the browser to the OP and later receives a code at a registered redirect URI. The client exchanges the code with the OP's token endpoint and receives an ID token, often alongside an access token. This back-channel exchange limits direct browser exposure of tokens compared with front-channel token delivery (OpenID Foundation, 2023a). The client should retain the pending login transaction until all checks complete.

The authorization response must be correlated with the browser session that initiated it. A transaction-specific `state` value is one common correlation control, while Proof Key for Code Exchange (PKCE) binds the code to the client instance that began the flow. RFC 9700 discusses PKCE and cross-site request forgery protection; the exact combination depends on the client and implementation. Neither state nor PKCE proves the identity asserted inside the returned ID token (Lodderstedt et al., 2025).

If the client sent a `nonce` in its authentication request, OpenID Connect requires the returned ID token to contain the same value. Store the expected value with the pending transaction and reject a missing or mismatched nonce. An application also needs to prevent inappropriate reuse of a completed transaction. The specification leaves exact nonce replay handling to the client, so a design should describe how long it retains completed values and how it handles parallel logins (OpenID Foundation, 2023a).

![Authorization code flow showing a browser-bound transaction, code exchange, and separate ID token validation before session creation](../media/diagrams/openid-connect-id-tokens-flow.svg)

*Figure 2. Transaction binding and ID token validation are consecutive controls. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original abstraction of OpenID Connect Core authorization-code flow and RFC 9700 security guidance; transport and provider-specific steps are omitted.*

## Validate Claims Against Configured Provider Trust

Begin with a configured issuer, client identifier, acceptable response algorithms, and provider metadata. OpenID Connect Discovery defines an issuer identifier and a `jwks_uri` for the provider's signing keys. Compare the ID token's `iss` exactly with the trusted issuer, and use keys associated with that issuer. Do not let an untrusted token header select an arbitrary remote key source or redefine which provider the application trusts (OpenID Foundation, 2023b).

The `aud` claim must contain the client's own registered `client_id`; reject a token that lists only a different client or contains untrusted additional audiences. If `azp` is present, apply the specification and extension rules for that authorized-party claim. Validate `exp` against the current time and use `iat` under a documented age policy. Where the client requested `auth_time` or an authentication context, verify those values for the intended policy rather than assuming the provider's login met it (OpenID Foundation, 2023a).

Signature handling has an important code-flow nuance. OpenID Connect Core permits TLS server validation to validate the issuer instead of checking the ID token signature when the token arrives directly from the token endpoint; it requires signature validation for other ID tokens. A deployment may choose to verify the signature anyway, but a blanket claim that every code-flow ID token must be signature-checked would misstate the specification. Any chosen path must still validate the issuer, audience, expiration, nonce when sent, and negotiated algorithm or encryption conditions (OpenID Foundation, 2023a).

## Reject Wrong-Recipient and Wrong-Transaction Tokens

Consider a fictional wiki client registered as `wiki-prod` with issuer `https://login.example.org`. A token naming that issuer and client, a subject, a current expiration, and the expected nonce can proceed to the remaining checks. If the same issuer signs a token for `wiki-staging`, the production wiki rejects it. A valid issuer and user do not make a different application's audience acceptable.

Now consider a token for `wiki-prod` that arrives during another browser's pending login. Its signature, issuer, and audience might all be valid, but a nonce mismatch reveals that it does not belong to this transaction. The client must not attach the first user's identity to the second browser session. If a login uses several accepted providers, a token from the wrong configured issuer must also fail even when its `sub` happens to match a local value.

Finally, suppose an API receives the wiki's ID token as a bearer credential. The API should reject it because the token was issued to the wiki client, not as an access grant for that API. The wiki may create its own session after validation and then apply local authorization rules for roles and repository operations. It should use the appropriate access-token mechanism for any API call, with the intended resource and scopes checked separately.

![Decision table for issuer, audience, nonce, and token purpose showing which fictional tokens a wiki client accepts or rejects](../media/diagrams/openid-connect-id-tokens-decisions.svg)

*Figure 3. A signed token can still fail the recipient or transaction checks. Credit: Wiki of Ohara Editorial, original diagram. Provenance: fictional cases derived from OpenID Connect Core validation rules; no actual token or provider was tested.*

## Operate Validation and Test Failure Cases

Use a maintained OIDC client library configured with the exact issuer, client ID, redirect URI, and expected flow. Review how it obtains and caches provider keys, handles key rotation, and restricts algorithms. Pinning one signing key indefinitely can break during normal provider rotation; accepting keys from untrusted locations can break the trust boundary. Record the effective configuration and the library version so a future rejection can be investigated.

In a test tenant, attempt a normal login and deliberately supply wrong-issuer, wrong-audience, expired, unexpected-algorithm, and missing or mismatched-nonce cases. For each case, check that no application session is created and that logs identify a reason without persisting the full token. Also test parallel login transactions, a second registered client, and provider key rotation through the provider's documented method. These are proposed checks, not results claimed by this article.

Keep clocks accurate and tolerate only a documented, narrow skew where an implementation allows it. Do not use a decoder's output as evidence of validation, and avoid logging ID tokens or profile claims unnecessarily. A successful login is a point-in-time authentication result; it does not promise that a user remains active, has a particular local role, or has not lost API access. Session lifetime, account disablement, and logout need their own operating rules.

## What's Next?

Inventory every client that accepts an ID token and record its issuer, client ID, flow, algorithm policy, nonce behavior, and session mapping. Confirm that the audience check names that client and that local identity keys retain the issuer-subject pair. Then exercise the rejection cases in a controlled provider tenant and capture the library version and observed results.

Review nearby boundaries after the token is accepted: local authorization, access-token use, session renewal, logout, clock synchronization, and provider key rotation. The checks in this article were derived from primary specifications and inspected as documentation; no live interoperability test or independent technical review has been completed. Treat any provider-specific extension as a separate requirement to verify against that provider's current documentation.

## Related Articles

- [Public key infrastructure](public-key-infrastructure.md)
- [NTP and secure time](ntp-and-secure-time.md)
- [MCP authorization](mcp-authorization.md)

## Sources and References

Lodderstedt, T., Bradley, J., Labunets, A., & Fett, D. (2025). *Best current practice for OAuth 2.0 security* (RFC 9700). Internet Engineering Task Force. https://www.rfc-editor.org/rfc/rfc9700.html

OpenID Foundation. (2023a). *OpenID Connect Core 1.0 incorporating errata set 2*. https://openid.net/specs/openid-connect-core-1_0.html

OpenID Foundation. (2023b). *OpenID Connect Discovery 1.0 incorporating errata set 2*. https://openid.net/specs/openid-connect-discovery-1_0.html

## About the Author

Wiki of Ohara Editorial maintains practitioner-focused technical reference articles. This revision synthesizes published OpenID and IETF specifications and records its verification limits. No individual author credential or independent reviewer is asserted.
