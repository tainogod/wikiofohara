# Public key infrastructure

> **Last updated:** 2026-12-01 08:05 UTC

> **Article status:** Researched draft · **Scope:** certificate trust, issuance, validation, and lifecycle · **Sources checked:** 2026-12-01 · **Technical review:** pending

**Public key infrastructure (PKI)** is the system of authorities, certificates, keys, policies, and operations that binds public keys to identities or services. It lets a client verify that a presented public key belongs to an intended name under a trusted authority. The certificate alone does not prove the service is harmless or that its private key has never been copied. Trust depends on issuance checks, certificate-path validation, key protection, revocation or status handling, and the client's configured trust anchors (Cooper et al., 2008; National Institute of Standards and Technology [NIST], 2019).

## Background and terminology

A public-private key pair supports signatures or key establishment according to its algorithm and intended use. A certificate contains a public key, subject or subject alternative names, issuer, validity period, serial number, extensions, and an issuer signature. A certificate authority (CA) issues certificates after following its policy for checking the requester's authority over an identity or service name. A root CA is a trust anchor installed or otherwise configured by the relying system. Intermediate CAs form chains between leaf certificates and the root, allowing operational separation from the root's highly protected key.

X.509 certificates are used in TLS, client authentication, code signing, and other contexts, but their validation rules differ by application. An HTTPS client should check that the server certificate is valid for the hostname it intended to reach, not merely that some trusted CA signed a certificate. Extensions constrain whether a certificate may act as a CA or serve a particular purpose. RFC 5280 defines core Internet X.509 certificate and path-validation behavior, including name and policy constraints (Cooper et al., 2008).

## Mechanism

Issuance begins when a subject generates a key pair and submits a certificate request containing the public key and requested names. The CA validates the request under its issuance policy, assigns a serial number and validity interval, then signs the certificate. The private key should remain controlled by the subject; a CA signing the public key does not need to learn the subject's private key. The resulting certificate and intermediate chain can be presented to clients.

During validation, a relying party builds a path from the leaf through permitted intermediates to a configured trust anchor. It verifies signatures, validity times, basic constraints, key usage, name constraints, and relevant policy. The application then checks the intended service name and purpose. Certificate status may be evaluated through CRLs, OCSP, short lifetimes, or other policy-specific mechanisms. A path that cryptographically verifies but ends at an untrusted root is not accepted merely because its signatures are mathematically correct (Cooper et al., 2008).

```mermaid
flowchart TD
  A[Configured trust anchor] --> B[Intermediate CA]
  B --> C[Leaf certificate]
  C --> D[Service proves private-key possession]
  D --> E[Client checks path, name, purpose, and time]
```

*Figure 1. Simplified PKI trust path. Alt text: a root trust anchor signs an intermediate CA, which signs a leaf certificate; the service proves possession of its private key and the client validates the path and intended name. Provenance: original diagram derived from RFC 5280; protocol-specific proof messages are omitted.*

## Applications and worked example

Suppose an internal GitHub-connected service uses HTTPS at wiki.example.org. Its server presents a leaf certificate containing wiki.example.org and an intermediate certificate. The browser builds a path to a trusted root, checks that the certificate is within its validity period and usable for server authentication, and verifies that the hostname matches. The TLS handshake also demonstrates that the server has the corresponding private key. If the leaf instead names api.example.org, a trusted signature alone is insufficient for wiki.example.org. This is a fictional example; no live certificate was inspected.

A team operating its own internal CA must distribute the root carefully and maintain issuance records. Installing a broad internal root on every laptop gives that CA authority over many names, so a compromise of the CA key has large consequences. Narrower intermediates, key protection, documented enrollment, and monitoring reduce risk. Certificate automation can prevent expiration outages, but it must also verify that the correct names and keys are issued to the correct workloads.

## Failure modes, tradeoffs, and open questions

Expiration is an availability failure when a service fails to renew, not evidence that a certificate's key was compromised. Revocation signals suspected or known invalidity, but clients may differ in how they obtain and enforce status. A certificate for the correct hostname can still be issued improperly or used on an attacker-controlled server if the private key is stolen. Certificate transparency, monitoring, and key replacement help discover and respond to misissuance or compromise, but none substitutes for secure issuance controls.

Cross-signing and multiple trust stores complicate analysis. A certificate may validate in one client but fail in another because trust anchors, algorithms, name constraints, or status policy differ. Operators should test the actual client population. A command that prints “certificate valid” might check only signatures and dates; inspect whether it also checked hostname and intended use. Never weaken hostname checks as a routine fix for a misconfigured certificate.

Private-key handling is part of PKI. Limit who can export or use a CA or service key, rotate when compromise is suspected, and keep recovery material under separate controls. NIST's key-management guidance distinguishes key purpose and lifecycle, which should guide backup and retirement decisions. A certificate's public details can be shared; the private key must remain protected (NIST, 2019).

## Operational verification

For a real service, retrieve the full certificate chain using a controlled client and verify issuer path, trust anchor, hostname, key usage, expiration, and status behavior under the application's policy. Confirm the service's private key is restricted and that renewal is monitored before expiry. Test an intentionally wrong hostname in a lab to ensure the client rejects it. These are proposed checks; no certificate chain or CA was tested for this article.

## Related articles

- [Networking](../it/networking.md)
- [DNSSEC validation](dnssec-validation.md)
- [Cryptographic key rotation](key-rotation.md)
- [Topic index](../reference/topic-index.md)

## References

Cooper, D., Santesson, S., Farrell, S., Boeyen, S., Housley, R., & Polk, W. (2008). *Internet X.509 public key infrastructure certificate and certificate revocation list (CRL) profile* (RFC 5280). RFC Editor. https://www.rfc-editor.org/rfc/rfc5280

National Institute of Standards and Technology. (2019). *Recommendation for key management: Part 2—Best practices for key management organizations* (Special Publication 800-57 Part 2, Revision 1). https://csrc.nist.gov/pubs/sp/800/57/pt2/r1/final

## Editorial and verification record

RFC 5280 and NIST SP 800-57 Part 2 Revision 1 were checked on 2026-12-01. Figure 1 and the service example are original. No certificate or CA was operated. Automated repository checks cover structure and links; independent PKI review is pending.
