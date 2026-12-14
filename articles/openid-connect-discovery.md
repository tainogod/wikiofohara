# OpenID Connect Discovery Connects Issuer Metadata to Token Validation

*A relying party must bind the discovered issuer, endpoints, and signing keys to its configured trust decision before accepting identity claims.*

**By Wiki of Ohara Editorial · Published 2026-12-14T00:48:36-08:00**

![A relying party retrieves issuer metadata and a JWK set before validating a signed ID token](../media/diagrams/openid-connect-discovery-feature.svg)

*Figure 1. Discovery supplies configuration that still requires validation. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Conceptual interpretation of OpenID Connect Discovery; no provider response is depicted.*

OpenID Connect (OIDC) Discovery lets a relying party obtain an OpenID Provider's configuration from a predictable location. The document identifies the issuer, protocol endpoints, and the URI of a JSON Web Key Set used to validate signatures. Discovery reduces manual configuration, but it introduces a trust step: the relying party must ensure the metadata belongs to the issuer it intended to use (OpenID Foundation, 2023a).

The metadata document is not an authorization grant and does not validate an ID token by itself. A client still needs to apply OIDC Core rules for issuer, audience, signature, expiration, and other relevant claims. A signing key found at a URL is meaningful only when that URL was reached through an accepted issuer configuration and the selected key is appropriate for the token (OpenID Foundation, 2023b).

This entry covers provider configuration discovery, issuer matching, JWK retrieval, caching, and operational failure modes. It does not cover the entire authorization code flow or client registration. The OpenID Connect Discovery and Core specifications incorporating errata set 2 were checked on December 14, 2026; no identity provider was configured or tested.

## Anchor Discovery to an Intended Issuer

A relying party begins with an issuer identifier obtained through a trusted configuration or approved issuer-discovery process. It retrieves the provider configuration from the well-known openid-configuration path specified for that issuer. The returned issuer value must exactly match the issuer used to obtain the document, and the same identifier must match the iss claim in ID tokens from that provider (OpenID Foundation, 2023a).

This equality rule prevents a metadata fetch from silently changing the identity provider. If an operator expects a corporate issuer but a response points to a look-alike host, the client should abort operations that require that invalid metadata. Redirect handling and URL construction also deserve review, especially when issuers have path components. Do not infer trust from the fact that a JSON document was served over HTTPS alone.

For an illustrative application, the configured issuer might be an organization's identity domain. The client obtains its discovery document and checks that the returned issuer is the same exact identifier. Only then does it use the advertised endpoints and JWK set. The [federated identity](federated-identity.md) article provides the broader relationship between identity providers and relying parties.

## Read Endpoints and Signing Keys as Different Metadata

Provider metadata includes an authorization endpoint, token endpoint where applicable, supported capabilities, and jwks_uri. The specification requires the JWK Set URI to use HTTPS and requires the set to avoid private or symmetric key values. A relying party should select a signing key according to the token header and permitted algorithms, not simply try every key or accept an algorithm chosen by untrusted input (OpenID Foundation, 2023a).

The JWK set can change during signing-key rotation. Caching avoids a network fetch for every token, but stale keys can cause valid tokens to fail and overly permissive refresh behavior can invite abuse. Define bounded cache and retry behavior, monitor key changes, and test planned rotation with the provider. A key identifier helps select a candidate key; it is not proof that the token's signature is valid.

Endpoints may also change, but a surprising metadata change should be treated as a configuration event. Log the accepted issuer, retrieval time, key-set version or hash, and validation outcome without storing whole tokens unnecessarily. This creates evidence for troubleshooting while respecting the sensitivity of identity data. The [OIDC ID tokens](openid-connect-id-tokens.md) page focuses on token contents and validation after discovery.

![The configured issuer is compared with metadata issuer and token issuer before key-based signature validation](../media/diagrams/openid-connect-discovery-flow.svg)

*Figure 2. Issuer equality binds discovery to later token validation. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Original flow derived from OIDC Discovery and Core; no live token was examined.*

## Validate Tokens after Metadata Passes

OIDC Core requires the relying party to validate an ID token's signature and claims under the flow it used. The issuer must match the expected provider, and the audience must identify the client. Expiration and relevant nonce or authentication-time checks depend on the flow and request. A successfully fetched JWK set does not waive these checks (OpenID Foundation, 2023b).

Separate ID-token validation from API access-token validation. The two tokens can have different audiences and purposes. An API should not accept an ID token merely because it verifies under the provider's public key. The [OAuth 2.0 authorization code flow](oauth-2-0-authorization-code-flow.md) page covers the related access-token acquisition path.

An illustrative test can use a provider's documented test tenant and harmless accounts. Verify a normal token, then test expected rejection when the configured issuer differs, the audience is wrong, the token is expired, or the signing key is unknown. These are proposed tests, not results from this article. Preserve sanitized validation traces rather than retaining complete credentials.

## Handle Unavailable or Conflicting Metadata

Discovery and JWK endpoints can become unavailable. A relying party needs a bounded policy for using cached metadata and keys, with an explicit expiry and monitoring. Failing open by skipping signature validation is not a recovery strategy. A failure should be visible to operators as an identity-service dependency, not silently converted into a trusted token.

Conflicting information deserves separate handling. An issuer mismatch is a validation failure, while a temporary network error may call for a retry under the cache policy. A new key may be part of normal rotation or an unauthorized change. The deployment should distinguish those states and have a known escalation path.

Multi-tenant applications can add complexity because they may accept several issuers. Each issuer requires its own allowlisted configuration and key cache. A token should not cause arbitrary discovery of a URL supplied by the token itself. Review the trust list, tenant mapping, and key selection together to prevent cross-issuer confusion.

![A review matrix separates valid metadata, issuer mismatch, key rotation, and endpoint outage](../media/diagrams/openid-connect-discovery-tests.svg)

*Figure 3. Discovery failure modes require different decisions. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Proposed validation matrix based on OIDC specifications; no provider test was run.*

## Operate Discovery as a Monitored Dependency

Inventory configured issuers and the applications that depend on each one. Record the exact issuer string, approved discovery URL, expected endpoint hosts, supported algorithms, cache policy, and rotation contact. Reconcile this inventory with changes made by the provider. The specification's equality checks should be implemented in code and exercised in tests.

Monitor metadata retrieval failures and signature-validation errors separately. An increase in unknown-key failures may reflect normal rotation, a stale cache, or a malicious token. Correlate with the provider's change notice and local configuration before changing trust settings. Do not add an arbitrary key or issuer just to clear an alert.

Keep a recovery procedure for temporary provider outages, including what the application does with sessions already established. The procedure should preserve verification of newly presented tokens and avoid promising availability that the identity dependency cannot supply. This article has source checks but no live OIDC integration result or independent technical review.

## What's Next?

Choose one relying party and map its configured issuer through discovery, JWK retrieval, and ID-token verification. Test the equality and rejection cases with nonproduction credentials, then record the cache and rotation behavior. Verify that the application never treats a token-supplied URL as a new trusted issuer.

Revisit the mapping when the provider changes endpoints, keys, or supported algorithms. Keep the evidence with the application configuration so a later incident can distinguish an outage from a trust change. Independent review remains pending for this entry.

## Related Articles

- [OpenID Connect ID tokens](openid-connect-id-tokens.md)
- [Federated identity](federated-identity.md)
- [OAuth 2.0 authorization code flow](oauth-2-0-authorization-code-flow.md)

## Sources and References

OpenID Foundation. (2023a). *OpenID Connect Discovery 1.0 incorporating errata set 2*. https://openid.net/specs/openid-connect-discovery-1_0.html

OpenID Foundation. (2023b). *OpenID Connect Core 1.0 incorporating errata set 2*. https://openid.net/specs/openid-connect-core-1_0.html

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
