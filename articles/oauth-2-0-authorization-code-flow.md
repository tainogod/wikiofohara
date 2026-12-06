# Follow the OAuth Authorization Code Flow Across Browser and Token Boundaries

*The browser carries a short-lived code, while the client exchanges it for tokens; PKCE and exact redirects protect the handoff.*

**By Wiki of Ohara Editorial · Published 2026-12-06T12:17:09-08:00**

![A browser moves from client to authorization server and back with a code, while the client exchanges it on a separate token channel](../media/diagrams/oauth-code-flow-feature.svg)

*Figure 1. Authorization and token exchange are separate legs of the flow. Credit: Wiki of Ohara Editorial, original diagram. Provenance: schematic based on RFC 6749, RFC 7636, and RFC 9700; no live authorization server was tested.*

The OAuth 2.0 authorization code flow lets a client obtain delegated access after a resource owner interacts with an authorization server. The browser transports the authorization request and returns a short-lived code to the client's registered redirect endpoint. The client then exchanges that code at the token endpoint for an access token, and sometimes a refresh token (Hardt, 2012). This article explains that handoff and its current security requirements rather than treating OAuth as an identity protocol.

The distinction matters to a GitHub-connected application. A user may approve a limited scope, but the resulting token represents delegated API authority, not a general assertion that the application knows the user's identity. An OpenID Connect ID token is a separate identity artifact with its own issuer, audience, and validation rules. Confusing these objects can make an application accept a token for the wrong purpose.

The flow is commonly paired with Proof Key for Code Exchange, or PKCE, which binds a code to the client instance that initiated the request (Sakimura et al., 2015). Modern OAuth security guidance requires public clients to use PKCE and recommends it for confidential clients (Lodderstedt et al., 2025). Redirect matching, CSRF protection, issuer binding, and secure token storage remain separate concerns. The example below is conceptual; no authorization server or browser trace was exercised for this entry.

## Identify the Actors and Their Responsibilities

The resource owner is the person or organization granting access; the client is the application seeking it. The authorization server authenticates the owner, obtains consent where applicable, issues the code, and later issues tokens. The resource server accepts access tokens for protected APIs. These roles can be deployed by one provider, but their security decisions are distinct (Hardt, 2012).

The client registers a redirect URI and obtains a client identifier. A confidential server-side client can authenticate to the token endpoint, whereas a browser or mobile public client cannot keep a static secret confidential. A client identifier is not a password. PKCE provides a per-request proof that is useful even when a code is intercepted, but it does not make a malicious client trustworthy.

The authorization code is a temporary credential for the token endpoint. It is delivered through a browser redirect and should be bound to client, redirect URI, and PKCE challenge. The access token is the credential sent to the resource server; its permissions and lifetime are defined by the authorization server. A refresh token, if issued, deserves stronger storage and rotation controls because it can extend access without another browser interaction.

## Trace the Request and Code Exchange

The client first creates a fresh PKCE verifier and derives a challenge, normally with the `S256` method. It stores the verifier privately for that authorization attempt and sends the challenge, client ID, response type `code`, redirect URI, and requested scope through the browser to the authorization endpoint (Sakimura et al., 2015). The authorization server authenticates the resource owner and makes the access decision. The browser may display consent, but consent presentation varies by server and policy.

If authorization succeeds, the server redirects the browser to the registered client endpoint with a code and, when used, a `state` value. The client must associate the response with the initiating browser session and expected issuer before accepting it. RFC 9700 recommends exact redirect URI matching and requires defenses against CSRF and authorization-server mix-up where applicable (Lodderstedt et al., 2025). A code appearing at an unexpected endpoint or in an unrelated session is not an ordinary success response.

The client sends the code, matching redirect URI, and original PKCE verifier to the token endpoint over TLS. The server recomputes the challenge and rejects an exchange with a different verifier. It returns an access token only after validating the code and client conditions. The browser does not need to receive the access token in this pattern, although a browser-based client may itself perform a token request under its own architecture.

![A paired-request diagram shows the PKCE challenge sent before authorization and verifier presented only at token exchange](../media/diagrams/oauth-code-flow-pkce.svg)

*Figure 2. PKCE binds the browser-visible code to the initiating client instance. Credit: Wiki of Ohara Editorial, original diagram. Provenance: RFC 7636 and RFC 9700; the diagram omits optional parameters and is not an implementation trace.*

## Apply the Flow to a Repository Integration

Suppose a code review dashboard requests read-only repository metadata. It sends the user to the provider's authorization endpoint with only the needed scope, a registered callback, a random session binding value, and an `S256` challenge. After the user returns, the dashboard checks the session and exchanges the code with its stored verifier. It then calls the repository API using the access token and records the scope granted, without treating the access token as an ID token.

The dashboard must account for denial and partial authorization. The provider may return an error, omit an optional scope, or issue a token whose authority is narrower than requested. The client should show a clear error or reduced-function state rather than silently retrying with broader permission. Before every API action, it should use the resource server's authorization result as the operative decision, because a prior consent screen is not proof of current access.

For a multi-provider dashboard, issuer confusion becomes a concrete risk. A callback that accepts a code from one authorization server and sends it to another can bind the wrong session or expose credentials. RFC 9700 requires a mix-up defense for clients that interact with more than one server (Lodderstedt et al., 2025). Keep provider-specific redirect or issuer state and validate the returned context before exchange.

## Recognize Failure Modes and Limits

PKCE protects against misuse of a code by a party lacking the verifier. It does not protect a client from malicious JavaScript that can steal both verifier and tokens, nor does it constrain a token after issue. Store tokens according to client type, limit their scopes and lifetime, and avoid logging codes, verifiers, or token responses. A reverse proxy or analytics system that captures redirect URLs can create an exposure path.

Loose redirect matching can send a code to an attacker-controlled endpoint or a page with unsafe forwarding behavior. RFC 9700 favors exact matching, with defined exceptions, because wildcard and prefix policies are hard to reason about (Lodderstedt et al., 2025). A registered redirect should be reviewed like an entry point, including open redirects and third-party scripts. `state` or PKCE-based CSRF protection must be bound to the initiating user agent, not merely present as a constant string.

OAuth 2.0 specifies delegation, not a universal token format or a fixed user interface. An opaque access token cannot be validated by decoding it as if it were a JWT. A provider may use additional profiles, sender constraints, or refresh-token rotation. Read the actual provider's metadata and API rules. This article cannot establish that a particular implementation follows the RFCs without a live protocol and configuration test.

![A failure map separates redirect mismatch, session binding failure, code theft, and overbroad token use](../media/diagrams/oauth-code-flow-failures.svg)

*Figure 3. Different controls protect different points of the flow. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of RFC 6749, RFC 7636, and RFC 9700; no incident is claimed.*

## Review a Deployment with Evidence

Start with the registered callback list, supported authorization server, token endpoint, and client type. Inspect actual requests in a test environment for `response_type=code`, `code_challenge_method=S256`, and exact callback use, while redacting credentials. Confirm that the client stores a verifier per attempt and rejects a mismatched session or issuer. Verify denial, expired code, and reused-code paths without using a production user's token.

Review how tokens are stored and used after exchange. Check that API calls request only required scopes, secrets do not enter browser URLs or logs, and refresh tokens are guarded according to their value. Confirm that an access token for one resource or audience is not accepted as another. A passing authorization redirect alone is insufficient evidence for the complete integration.

Finally, document the provider's current implementation profile and test date. RFC 6749 is foundational, while RFC 9700 updates security best practice; older tutorials may omit PKCE or recommend deprecated flows. The technical review record should identify the exact client version, provider, test cases, and reviewer. None of those live results is attributed to this researched entry.

## What's Next?

Draw one application’s browser leg, token leg, and resource API leg, then identify where each credential travels. Inspect its callback registration and PKCE behavior in a test environment. Record rejected mismatch cases as carefully as successful authorization.

Use the findings to reduce scopes and remove any token exposure through logs or browser history. Recheck after a provider or client update. Independent technical review and a live integration test remain pending for this article.

## Related Articles

- [OpenID Connect ID tokens](openid-connect-id-tokens.md) — distinguish identity assertions from API access.
- [Federated identity](federated-identity.md) — place delegation beside authentication architecture.
- [Least privilege](least-privilege.md) — scope delegated authority to the task.

## Sources and References

Hardt, D. (2012). *The OAuth 2.0 authorization framework* (RFC 6749). RFC Editor. https://www.rfc-editor.org/rfc/rfc6749

Lodderstedt, T., Bradley, J., Labunets, A., & Fett, D. (2025). *Best current practice for OAuth 2.0 security* (RFC 9700). RFC Editor. https://www.rfc-editor.org/rfc/rfc9700

Sakimura, N., Bradley, J., & Agarwal, N. (2015). *Proof key for code exchange by OAuth public clients* (RFC 7636). RFC Editor. https://www.rfc-editor.org/rfc/rfc7636

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
