# Federated identity

> **Last updated:** 2026-11-30 20:01 UTC

> **Article status:** Researched draft · **Scope:** trust relationships and assertions between an identity provider and relying party · **Sources checked:** 2026-11-30 · **Technical review:** pending

**Federated identity** lets one service, the identity provider (IdP), authenticate a person and convey a protected assertion to another service, the relying party (RP). The RP can then establish a local session without collecting the person's primary credential. Federation can support single sign-on across organizations, but it transfers trust to the IdP, the protocol configuration, and the RP's validation logic. An assertion is a statement about an account and authentication event; it is not automatic authorization to every resource at the RP (National Institute of Standards and Technology [NIST], 2025).

## Background and terminology

An IdP controls authentication for subscriber accounts. An RP consumes a federation assertion, such as an OpenID Connect ID token or a SAML assertion, under a trust agreement. The assertion includes a subject or federated identifier, audience, issuer, time restrictions, and other protocol-specific data. The RP maps that identifier to a local account or creates an account under a provisioning policy. The identity proofing and authenticator strength behind the login affect what confidence the RP can place in the assertion (NIST, 2025).

Federation is often described as “one login,” but several independent decisions remain. The IdP decides whether a user authenticated; the RP decides what that user may do locally. A directory group or role claim can inform authorization only if the RP trusts its source, meaning, freshness, and provisioning process. A shared email address is not a stable identity key by itself, because addresses can be renamed or reassigned. Persistent mapping should use a protocol-defined identifier scoped to the issuer.

## Mechanism

The parties establish trust before a user logs in. The RP configures the intended IdP, accepted signing keys or metadata, protocol endpoints, client identity, redirect addresses, and permitted claims. The IdP registers the RP and constrains which assertions it may receive. During login, the RP creates a request tied to the browser session. The user authenticates at the IdP, which returns a protected assertion through the specified protocol channel. The RP verifies signature or other protection, issuer, audience, expiration, correlation with its request, and any required replay protection before establishing its own session (NIST, 2025).

Back-channel and front-channel federation expose different information to the browser and require different safeguards. Regardless of channel, a replayed or substituted assertion must not authenticate an unrelated session. The RP should reject an assertion intended for another service even if the same IdP signed it. When multiple IdPs are allowed, the account mapping must include the issuer so identical subject strings cannot collide. User logout, account disablement, and session revocation require explicit design; a valid assertion at one moment does not ensure indefinite access.

```mermaid
sequenceDiagram
  participant U as User
  participant R as Relying party
  participant I as Identity provider
  U->>R: Request protected service
  R->>I: Initiate federated login
  U->>I: Authenticate
  I-->>R: Protected assertion
  R->>R: Validate and map account
  R-->>U: Local session
```

*Figure 1. Simplified federation transaction. Alt text: the user accesses a relying party, authenticates at an identity provider, and the relying party validates an assertion before creating a session. Provenance: original diagram based on NIST SP 800-63C-4; protocol-specific messages are abbreviated.*

## Applications and worked example

Consider a hypothetical company that lets staff use its managed identity service to sign in to a GitHub-connected wiki. The wiki trusts one configured issuer and maps each issuer-subject pair to a wiki account. An employee whose IdP account is disabled cannot start a new federated login, but an already active wiki session may remain until the RP expires or revokes it. The operational design therefore defines session lifetime and how provisioning or deprovisioning events reach the wiki. This scenario does not assert any capability of the actual Wiki of Ohara deployment.

Suppose a contractor also has an account at another accepted IdP and both accounts use the same email address. The wiki must not merge them automatically on email alone. The person should link accounts through a controlled process if the organization wants one local identity. The RP then applies its own permissions, such as editor or reader, rather than treating every successful federation as an editor approval. That distinction matters when group claims are stale or a trust agreement changes.

## Failure modes, tradeoffs, and open questions

Misconfigured issuer or audience validation can turn a valid token for one client into an unauthorized login at another. Stale signing keys can break legitimate access; unconstrained key discovery can weaken the trust boundary. Protect metadata updates and rehearse IdP certificate or key rotation. An IdP outage can prevent new logins even if the RP itself is healthy, so critical services may need an explicit break-glass procedure with separate logging and oversight.

Provisioning can lag authentication. A user may authenticate successfully but lack a local role, or a removed group membership may persist in an RP session. Define how often attributes refresh and which system is authoritative. Privacy also matters: assertions should include only attributes the RP needs, and identifiers should be scoped according to the trust agreement. A federation broker may simplify integrations while adding another party that can see or transform assertions.

The RP should record enough evidence to troubleshoot a failed login without logging complete bearer assertions or sensitive claims. Compare local clocks, redirect configuration, trust metadata, and correlation values. A browser error page may reveal little; an internal trace can distinguish authentication failure at the IdP from assertion validation failure at the RP. Never weaken validation simply to silence an intermittent configuration problem.

## Operational verification

In a test tenant, run successful login, wrong-audience, wrong-issuer, expired-assertion, replay, disabled-account, and signing-key-rotation cases. Confirm that a valid identity assertion creates only the intended local permissions and that account linking cannot be triggered merely by matching email. Measure how quickly deprovisioning affects new and existing sessions. These are proposed checks; no IdP or RP deployment was tested for this article.

## Related articles

- [OpenID Connect ID tokens](openid-connect-id-tokens.md)
- [Password hashing](password-hashing.md)
- [Agent permission boundaries](agent-permission-boundaries.md)
- [Topic index](../reference/topic-index.md)

## References

National Institute of Standards and Technology. (2025). *Digital identity guidelines: Federation and assertions* (Special Publication 800-63C-4). https://csrc.nist.gov/pubs/sp/800/63/c/4/final

## Editorial and verification record

NIST SP 800-63C-4 was checked on 2026-11-30. Figure 1 and the wiki scenario are original and illustrative. No identity provider was operated and no token was validated in a test tenant. Automated repository checks cover structure and links; independent identity-engineering review is pending.
