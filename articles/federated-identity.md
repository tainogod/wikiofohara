# Federated Identity Transfers Authentication Evidence Across a Defined Trust Boundary

*Follow the identity provider, protected assertion, and relying party checks to separate successful login from local authorization and session control.*

**By Wiki of Ohara Editorial · Published 2026-11-30T12:04:36-08:00**

![A user authenticates with an identity provider and a relying party validates an assertion before creating a local session](../media/diagrams/federated-identity-feature.svg)

*Figure 1. The relying party validates an assertion under a prior trust agreement. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of NIST SP 800-63C-4 and OpenID Connect Core 1.0, checked 2026-12-03; protocol messages are simplified.*

Federated identity lets a relying party (RP) accept authentication evidence from a separate identity provider (IdP). The person authenticates at the IdP, which issues a protected assertion for the RP under a configured trust relationship. The RP validates that assertion and may establish its own application session. It need not collect the person's primary credential, but it becomes dependent on the IdP and the validation rules at the boundary (National Institute of Standards and Technology [NIST], 2025).

Federation often appears to users as single sign-on, yet authentication and authorization remain separate decisions. The IdP can say which account authenticated and under what conditions; the RP decides what that account may do in its own service. A valid assertion intended for another RP must not create a local session. A successful login also does not prove that a role claim is current or that an existing RP session has been revoked.

This article focuses on the trust arrangement, assertion validation, account mapping, and session lifecycle. OpenID Connect provides a concrete protocol example; SAML can express similar federation goals with different message formats and bindings. A fictional wiki deployment illustrates the decisions, not the actual Wiki of Ohara configuration. No IdP, RP, token, or login flow was tested for this revision.

## Establish Trust Before a User Starts Login

An RP first decides which IdP it will trust, which protocol endpoints and signing keys are accepted, which client or service identifier represents it, and which claims it needs. The IdP registers the RP and constrains where authentication responses may be delivered. Metadata and keys are security inputs, not merely convenience settings. An uncontrolled change to their source can alter who may assert identities to the RP.

NIST describes federation as exchanging protected assertions between parties with defined roles and safeguards (NIST, 2025). In OpenID Connect, the ID token carries claims about an authentication event and has an issuer, subject, audience, and expiration among its core fields (Sakimura et al., 2023). The RP must interpret them under the exact protocol profile it uses. A token's readable claims do not make it trustworthy before validation.

The trust agreement should also define attribute meaning and privacy. A group name might mean “employee” at one IdP but have a different lifecycle at another. The RP should request only attributes needed to deliver its service and decide which system is authoritative for each. A broker can reduce integration work, but it becomes another party able to transform or relay identity information and needs its own accountability.

## Validate the Assertion and Bind It to the Session

A browser-based login begins with an RP request tied to a local browser session. After the person authenticates, the IdP returns protocol material to the RP, sometimes through both browser and back-channel steps. The RP verifies the protection on the assertion and checks the intended issuer, audience, validity period, and correlation or replay safeguards. OpenID Connect Core specifies ID-token validation requirements and flow-specific checks; a generic “signature valid” flag is insufficient (Sakimura et al., 2023).

An assertion signed by a trusted IdP can still be wrong for this login if it targets another client or arrives outside its permitted time. A replayed assertion must not authenticate an unrelated session. When multiple IdPs are configured, the RP must bind the subject to its issuer rather than treating an identical subject string from two issuers as one person. NIST's federation requirements address assertion protection against manufacture and reuse at a different RP (NIST, 2025).

Only after validation should the RP map the federated identity to a local account and create a local session. A persistent subject identifier scoped to the issuer is safer for mapping than email alone because addresses can change or be reassigned. The RP then applies its own permissions. A role or group claim may inform them, but the RP must know its source, freshness, and provisioning rules before granting access.

![Issuer, audience, time, correlation, and account mapping are distinct relying-party checks](../media/diagrams/federated-identity-validation.svg)

*Figure 2. Each check closes a different substitution or mapping error. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original summary of NIST SP 800-63C-4 and OpenID Connect Core validation requirements, checked 2026-12-03; no token was evaluated.*

## Map Accounts Without Collapsing Distinct People

Consider a hypothetical company that lets staff sign in to an internal wiki through its managed IdP. The wiki maps each issuer-subject pair to one local account and grants editor rights only under a separate local rule. Disabling the IdP account should block a new federated login, but an already active wiki session may continue until the RP expires or revokes it. The organization must define that gap rather than assume deprovisioning is instantaneous everywhere.

Now suppose a contractor signs in through a second accepted IdP and both accounts display the same email address. The RP must not silently merge them just because the address matches. A controlled account-linking process can require the person to prove control of both identities and obtain any necessary approval. Otherwise a reused or reassigned address could attach a new person to old data or privileges.

Provisioning and login can fail independently. A person may authenticate correctly but lack an RP account or required role; an RP might retain an old group assignment after the IdP changes it. Record whether roles are read from each assertion, synchronized separately, or stored locally. In troubleshooting, distinguish an IdP authentication failure from an RP validation rejection and a valid login that lacks authorization.

## Prepare for Key Changes, Outages, and Revocation

Signing keys and trust metadata change over time. A stale RP key set can reject legitimate assertions, while overly permissive key discovery can weaken the issuer boundary. Rehearse key rollover and verify that old keys stop being accepted according to the protocol and policy. Log enough to diagnose failures without storing complete bearer assertions or unnecessary personal claims.

An IdP outage may prevent new logins even when the RP is available. Critical services may need a separately governed recovery account, with strong protection and explicit audit review. That exception should not quietly bypass the normal trust model for all users. Test outage procedures before they are needed and document which existing sessions continue to function.

Logout and account disablement require their own design. Ending an IdP session does not necessarily terminate every RP session, and an RP can have a valid local session after the original assertion expires. Define session lifetime, refresh behavior, deprovisioning signal, and revocation expectations. Treat any claim of immediate access removal as a testable property of the deployment, not an automatic property of federation.

![An identity lifecycle separates new login, local session, role change, and revocation](../media/diagrams/federated-identity-lifecycle.svg)

*Figure 3. Identity changes can reach the relying party at different times. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of NIST federation guidance and OpenID Connect session behavior, checked 2026-12-03; timing is conceptual, not measured.*

## Verify the Trust Boundary in a Test Tenant

In an authorized test tenant, begin with one successful login and capture the intended issuer, audience, subject mapping, and local role. Then try an assertion or response meant for another client, one with an expired validity period, and one from an untrusted issuer. Confirm that the RP rejects each condition under the protocol's safe test method. Record actual software versions and results rather than treating a checklist as evidence.

Test account lifecycle separately. Disable a test account at the IdP and observe whether new login fails and when an existing RP session ends. Exercise signing-key rollover, local role removal, and a same-email account from another IdP. Check that logs explain the decision without exposing reusable tokens. These are proposed tests; none was run for this article.

For this revision, NIST SP 800-63C-4 and OpenID Connect Core 1.0 incorporating errata set 2 were checked as primary sources. Article structure, relative links, metadata, and SVG XML were checked locally. No token validation, IdP outage, account linking, or revocation behavior was observed. Independent identity-engineering review remains pending.

## What's Next?

Draw the trust path for one RP: which IdP can issue assertions, how keys and metadata are obtained, which claims identify the person, and how local privileges are assigned. Verify one successful login and one rejection for a wrong audience or issuer in a controlled environment. Keep the observed evidence with the configuration.

Then test a lifecycle change that matters to your organization, such as termination, role removal, or signing-key rotation. Measure how long existing sessions continue and decide whether that behavior meets the service's requirements. Federation becomes dependable when the trust agreement and the RP's actual validation and revocation behavior match.

## Related Articles

- [OpenID Connect ID tokens](openid-connect-id-tokens.md)
- [Password hashing](password-hashing.md)
- [Threat modeling](../security/threat-modeling.md)

## Sources and References

National Institute of Standards and Technology. (2025). *Digital identity guidelines: Federation and assertions* (Special Publication 800-63C-4). https://csrc.nist.gov/pubs/sp/800/63/c/4/final

Sakimura, N., Bradley, J., Jones, M., de Medeiros, B., & Mortimore, C. (2023). *OpenID Connect Core 1.0 incorporating errata set 2*. OpenID Foundation. https://openid.net/specs/openid-connect-core-1_0.html

## About the Author

Wiki of Ohara Editorial prepared this article. No individual author, credential, or independent technical reviewer is attributed to this revision.
