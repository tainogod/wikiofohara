# OpenID Connect ID tokens

> **Last updated:** 2026-11-30 08:06 UTC

> **Article status:** Researched draft · **Scope:** ID token meaning and validation by an OpenID Connect client · **Sources checked:** 2026-11-30 · **Technical review:** pending

An **OpenID Connect (OIDC) ID token** is a signed statement from an identity provider, called the OpenID Provider, about an authentication event and the identity of a subject. A client, called the Relying Party, uses it to establish a session after validating the issuer, audience, signature, time claims, and flow-specific values. It is not a general-purpose API bearer token and should not be accepted by a resource server merely because it looks like a JSON Web Token (OpenID Foundation, 2023).

## Background and terminology

OpenID Connect adds an identity layer to OAuth 2.0. OAuth access tokens authorize access to protected resources; ID tokens convey claims for the client that requested authentication. Both may appear in the same response, which invites confusion. The issuer, abbreviated iss, names the OpenID Provider. The subject, sub, is the identifier for the authenticated user at that issuer. The audience, aud, identifies the intended client. A reliable local account key normally includes both issuer and subject; the same sub string from a different issuer must not be assumed to name the same person (OpenID Foundation, 2023).

The ID token is usually a JWT, with a header and claims set protected by a signature. Its claims can include authentication time, nonce, authorized party, and information about how authentication occurred. An email claim may be useful for display or contact, but it is mutable and can have different verification semantics. It is a poor sole key for account binding. The client should use provider metadata and the provider's published keys through a configured trust relationship, rather than accept a token's untrusted header as an instruction to fetch an arbitrary key.

## Mechanism

In the authorization-code flow, the browser is sent to the provider. The user authenticates there, and the provider returns an authorization code to the client's redirect URI. The client exchanges that code at the token endpoint and receives an ID token, often with an access token. The client verifies that the response is bound to its initiated request through state and, where used, nonce and PKCE. State protects the authorization response correlation; PKCE protects the code exchange; neither replaces ID token validation (OpenID Foundation, 2023).

The client first constrains accepted algorithms and validates the signature against the configured issuer's keys. It checks iss for exact match with its configured issuer and ensures aud contains its own client identifier. If there are multiple audiences, the azp authorized-party claim needs appropriate validation. It checks exp and iat, with a narrowly justified clock tolerance. If a nonce was sent, the nonce claim must match the value held for that browser session. Flow-specific hash claims, when present and required, are verified according to the specification. A signature pass without the issuer and audience checks leaves room for token substitution between applications.

```mermaid
sequenceDiagram
  participant C as Client
  participant B as Browser
  participant P as Provider
  C->>B: Start login with state and nonce
  B->>P: Authenticate and authorize
  P-->>C: Authorization code via browser
  C->>P: Exchange code
  P-->>C: ID token
  C->>C: Validate issuer, audience, signature, time, nonce
```

*Figure 1. Simplified authorization-code login. Alt text: a client starts a login, a provider authenticates through the browser, returns a code, and the client exchanges it and validates an ID token. Provenance: original diagram based on OpenID Connect Core; transport details and PKCE messages are abbreviated.*

## Applications and worked example

Imagine a GitHub-connected internal wiki at client ID wiki-prod and trusted issuer https://login.example.org. A returned token names iss=https://login.example.org, aud=wiki-prod, sub=248289761001, and an expiration five minutes in the future. The client also receives the expected nonce from its stored login transaction. These values are necessary checks, but the client must still validate the actual signature and algorithm using the provider's configured keys. If aud instead names wiki-staging, the production wiki rejects it even if the user, issuer, and signature appear legitimate. That is the key boundary: the token was issued for a different client.

After successful validation, the application may map the issuer-subject pair to a local account, apply its own authorization rules, and create a short-lived application session. A valid ID token does not itself grant administrator permissions, membership in a project, or access to every API named by the issuer. Those are separate decisions. If a deployment accepts several providers, keep their account namespaces distinct unless users explicitly link accounts through a controlled process.

## Failure modes, tradeoffs, and open questions

Accepting any signed JWT can become a cross-client or cross-issuer confusion bug. Skipping audience validation is especially dangerous when several applications trust the same provider. Following a key URL supplied by the token rather than trusted provider metadata can turn validation into an attacker-controlled fetch. Caching provider keys requires a rotation plan; pinning a single key forever breaks when the issuer rotates, while unconstrained discovery can weaken the trust boundary.

Clock skew must be handled narrowly. Permissive expiration tolerance extends replay time, while a server with an incorrect clock can reject valid logins. Browser and session handling matter as much as token parsing: a correct ID token attached to the wrong login transaction can still authenticate the wrong browser session if state or nonce handling is flawed. Logout and session revocation also have their own semantics; an ID token valid at issuance does not promise the account remains active indefinitely.

Organizations sometimes request many profile claims in the ID token to avoid another user-info request. That increases token size, privacy exposure in logs, and coupling to provider-specific mappings. Record only the claims needed for authentication, limit token logging, and separately document where permissions come from. A JWT decoder used for debugging merely reveals claims; it does not verify a signature or the surrounding protocol transaction.

## Operational verification

In a test tenant, run a normal authorization-code login, then exercise rejected cases: wrong audience, wrong issuer, expired token, unexpected algorithm, missing or mismatched nonce, and a token from a second valid client. Confirm that no application session is established and that logs record a reason without storing the full token. Test key rotation using the provider's documented method. Confirm the app uses issuer plus subject for identity mapping and that API authorization uses the correct access-token mechanism. These are a proposed test plan; no provider tenant or token exchange was operated for this article.

## Related articles

- [MCP authorization](mcp-authorization.md)
- [Agent permission boundaries](agent-permission-boundaries.md)
- [Topic index](../reference/topic-index.md)

## References

OpenID Foundation. (2023). *OpenID Connect Core 1.0 incorporating errata set 2*. https://openid.net/specs/openid-connect-core-1_0.html

## Editorial and verification record

OpenID Connect Core was checked on 2026-11-30. The example uses invented issuer and client identifiers and expresses validation logic rather than a test result. Figure 1 is original. Repository checks validate structure and internal links; protocol interoperability and independent technical review are pending.
