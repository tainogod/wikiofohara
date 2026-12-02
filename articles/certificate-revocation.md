# Certificate revocation

> **Last updated:** 2026-12-02 20:00 UTC
>
> **Article status:** Researched draft · **Scope:** Withdrawal and checking of X.509 certificate validity before scheduled expiry · **Sources checked:** 2026-12-02 · **Technical review:** pending

**Certificate revocation** is the issuer's declaration that a certificate should no longer be relied on before its normal expiry. The underlying problem is time: a certificate can be valid when issued yet become unsafe when its private key is exposed, its subject changes, or it was issued in error. Revocation information gives relying parties a way to learn that the issuer has withdrawn that certificate. It does not erase copies of the certificate or automatically stop every client from accepting it. That depends on how and when each client checks status (Cooper et al., 2008).

## Background and terminology

An X.509 certificate binds a public key to a subject identity under an issuer's signature. A relying party validates a path to a trusted root, the intended identity, validity dates, key usage, and other constraints. Revocation is another part of that path validation. The issuer can publish a certificate revocation list (CRL) or answer a status request through the Online Certificate Status Protocol (OCSP). These mechanisms have distinct freshness, privacy, availability, and operational characteristics (Cooper et al., 2008; Santesson et al., 2013).

A certificate's serial number identifies it within its issuer's scope. A CRL enumerates revoked serial numbers and carries issuer-signed timing information. An OCSP response answers about a certificate's status, commonly `good`, `revoked`, or `unknown`. `Good` is a status response under the protocol; it is not a guarantee that the certificate was correctly issued or that the server is authorized for the application's purpose. A client must still perform the other validation checks (Santesson et al., 2013).

## Mechanism

When a certificate needs to be revoked, the certificate authority (CA) identifies the certificate and publishes status under its policy. A relying party obtains status information from a configured or certificate-indicated location, validates the status object's signature and issuer relationship, checks its time bounds, and applies local policy to the result. A CRL can be cached until its next update; an OCSP response can likewise be cached within its stated validity. Because status is not continuously refreshed, revocation has a detection interval. The operator should treat the timestamp of status publication and the client's cache behavior as part of the response plan (Cooper et al., 2008; Santesson et al., 2013).

```mermaid
flowchart TD
  A["Certificate issued"] --> B["Revocation decision"]
  B --> C["Issuer publishes status"]
  C --> D["Client checks signed status"]
  D --> E["Client applies policy"]
```

*Figure 1. Original editorial diagram of the revocation path. Alt text: after issuance and a revocation decision, the issuer publishes status and the client checks it before applying policy. Provenance: created from RFC 5280 and RFC 6960; it does not imply instantaneous propagation.*

For CRLs, the client needs a current list from the appropriate issuer and must account for base and, where used, delta CRLs. For OCSP, the responder can be the issuer or a properly authorized delegate. Response validity includes signature, certificate identity, and timing fields. Merely receiving a network response is insufficient. A compromised responder or an incorrectly configured client could undermine the status check. The protocol details are specified in RFC 5280 and RFC 6960 (Cooper et al., 2008; Santesson et al., 2013).

## Applications and worked example

Consider a **hypothetical** internal TLS certificate whose private key is found in a public repository. The response team first identifies every service using that key, replaces the key pair and certificate, and revokes the old certificate with its issuer. It then checks the issuer's status publication and tests a representative set of clients. Revocation alone would leave the old key usable wherever a client does not check status or accepts stale status. Key replacement and service restart are therefore operationally necessary, not optional paperwork.

The team should record the certificate serial number, issuing CA, discovery time, replacement time, revocation request time, issuer publication time, and client validation results. The exposure window is not automatically equal to the time between discovery and revocation request. It also depends on when the key was exposed, whether it was used, and how clients behaved. If that evidence is absent, the report should say unknown rather than claiming that no misuse occurred. This scenario is illustrative and no certificate was revoked for this article.

In a private PKI, clients can sometimes enforce strict revocation checking because the organization controls both status service and clients. In a public-web context, availability and privacy tradeoffs can cause different behavior. A client that fails open when a status service is unreachable preserves availability but can accept a revoked certificate. A client that fails closed may refuse legitimate connections during a status outage. The appropriate policy depends on the system's threat model and service requirements; it must be tested rather than inferred from the existence of a CRL URL.

## Failure modes, tradeoffs, and open questions

Freshness is a hard limit. A certificate might be revoked immediately in the CA database but remain accepted until a client refreshes its cached status. Some clients never consult the status service in a given context. A long certificate lifetime increases the period for which status matters, while shorter lifetimes reduce reliance on revocation but create more issuance and renewal work. Revocation is one layer of credential lifecycle management, not a replacement for protecting private keys (Cooper et al., 2008).

Status responders themselves require availability, integrity, and monitoring. A malformed, expired, or unverifiable response should not be confused with a positive indication that a certificate is valid. Operators should test how their actual applications handle an unreachable responder and a known revoked certificate. Certificate transparency, where applicable, helps discover issuance but does not itself revoke a certificate. An incident response plan should pair revocation with replacement, service inventory, logs, and a clear communication path to affected users.

## Related articles

- [Public key infrastructure](public-key-infrastructure.md)
- [TLS 1.3 handshake](tls-1-3-handshake.md)
- [Cryptographic key rotation](key-rotation.md)

## References

Cooper, D., Santesson, S., Farrell, S., Boeyen, S., Housley, R., & Polk, W. (2008). *Internet X.509 public key infrastructure certificate and certificate revocation list (CRL) profile* (RFC 5280). RFC Editor. https://www.rfc-editor.org/rfc/rfc5280

Santesson, S., Myers, M., Ankney, R., Malpani, A., Galperin, S., & Adams, C. (2013). *X.509 Internet public key infrastructure online certificate status protocol—OCSP* (RFC 6960). RFC Editor. https://www.rfc-editor.org/rfc/rfc6960

## Editorial and verification record

RFC 5280 and RFC 6960 were checked on 2026-12-02. The figure and key-exposure scenario are original and illustrative. No CA or client revocation behavior was tested. Actual failure policy and cache freshness depend on the client and deployment; independent technical review remains pending.
