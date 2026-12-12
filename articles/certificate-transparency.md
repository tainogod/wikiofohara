# Certificate Transparency Makes Public TLS Issuance Visible to Domain Owners

*Append-only logs and signed promises support detection of unexpected certificates, while monitoring and response remain essential for practical protection.*

**By Wiki of Ohara Editorial · Published 2026-12-12T00:15:49-08:00**

![A certificate authority submits a certificate to a public log that monitors and auditors inspect](../media/diagrams/certificate-transparency-feature.svg)

*Figure 1. Public logging makes certificate issuance observable beyond the issuing authority. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Conceptual interpretation of RFC 9162; no live log was queried.*

Certificate Transparency, or CT, is a system for publicly recording the existence of TLS server certificates as they are issued or observed. Append-only logs make it possible for domain owners and independent monitors to notice certificates they did not expect. The protocol also provides cryptographic evidence for auditing the logs themselves (Laurie et al., 2021).

Visibility addresses a weakness of public-key infrastructure: a browser may trust many certification authorities, and an owner may not know that a certificate for its domain was issued elsewhere. CT cannot prevent every misissuance by itself. It gives observers a place to find evidence and, with active monitoring, a chance to investigate and respond. A certificate's presence in a log is not proof that the certificate was authorized.

This article explains submissions, signed certificate timestamps, Merkle-tree proofs, monitoring, and limits. It treats RFC 9162 as an experimental protocol specification and does not assume that every browser or log deploys its version 2 format. The RFC and the Certificate Transparency project documentation were checked on December 12, 2026; no live log or certificate was tested here.

## Follow a Certificate from Issuance to a Log

A certification authority may submit a certificate or precertificate to a CT log. A precertificate permits logging before the final certificate is delivered, while binding the eventual certificate to the logged issuance. The log validates an accepted submission under its rules and returns a signed certificate timestamp, or SCT. RFC 9162 describes the SCT as a promise that the log will incorporate the entry within its maximum merge delay (Laurie et al., 2021).

The SCT is evidence of a log's promise, not proof that inclusion has already happened. A monitor can later request the entry and verify an inclusion proof against a signed tree head. If a log fails to include a promised entry in time, that is a log-behavior problem. Keeping those two claims separate prevents an analyst from treating a timestamp as proof that every later audit step succeeded.

Public CT data can expose domain names and issuance patterns. That visibility is the purpose of the system, but it can also reveal infrastructure naming choices. Operators should review certificate naming and use the appropriate public/private PKI boundary rather than expect public CT logs to conceal a sensitive hostname. Internal certificates issued by a private trust system are a different scope.

## Verify Append-Only Behavior with Merkle Proofs

CT logs organize entries in a Merkle tree. Each leaf represents an entry, internal nodes hash their children, and a signed tree head commits to a tree size and root hash. An inclusion proof demonstrates that a particular entry belongs to a committed tree. A consistency proof demonstrates that a later tree extends an earlier one without changing the earlier entries (Laurie et al., 2021).

These proofs are useful because an observer need not download every entry to verify a narrow claim about inclusion or append-only growth. They do not by themselves guarantee that all observers see the same tree. Independent auditors and gossip or comparison mechanisms can detect conflicting views when they exchange signed heads. A single monitor with one view has a narrower claim than a community comparing observations.

Imagine a domain owner finding a certificate for an unfamiliar subdomain in a log. The owner can verify that the entry is present, inspect issuer, subject names, validity, and SCT information, and compare it with an inventory of approved issuances. The discovery is a lead, not a conclusion that compromise occurred. A forgotten automation, another business unit, or a genuinely unauthorized issuance could each explain it.

![An SCT promise is followed by inclusion and consistency proofs against signed tree heads](../media/diagrams/certificate-transparency-proofs.svg)

*Figure 2. A signed promise and a later inclusion proof answer different questions. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Simplified proof sequence based on RFC 9162; no proof was computed for this entry.*

## Monitor Names and Investigate Unexpected Issuance

A useful CT monitor watches the organization's registered domains and known naming patterns. It needs a current inventory of approved issuers, certificate automation, expected subdomains, and responsible teams. Without that context, alerts may be noisy or missed. The Certificate Transparency project describes monitors as observers that inspect logs for certificates of interest (Certificate Transparency, n.d.).

When an unexpected certificate appears, preserve the log entry, timestamps, issuer details, chain, and the organization's issuance records. Determine whether the certificate was requested by an authorized team or service. If not, contact the issuing authority through its documented problem-reporting process and assess whether the certificate is being served or used. Escalation should be based on verified evidence rather than the presence of an unfamiliar name alone.

CT monitoring is not the same as revocation. A log can reveal issuance, but it does not remove a certificate from clients' trust. Revocation and browser handling have their own mechanisms and limitations. The related [certificate revocation](certificate-revocation.md) entry addresses that separate response path. A useful playbook connects detection to inventory review, CA contact, and service investigation.

## Understand Coverage and Trust Limits

CT coverage depends on which certificates are submitted, which logs are watched, and which client policies require evidence. RFC 9162 is an experimental specification; a deployed ecosystem may use earlier CT structures or browser-specific policies. Avoid claiming that checking one log proves absence of all certificates for a domain. A monitoring design should document its log list, collection delay, query coverage, and alerting gaps.

A log can be append-only yet contain a certificate that was improperly issued. CT exposes evidence of issuance but does not perform domain validation or decide whether a business approved the request. A CA's validation process and a domain owner's monitoring process are separate controls. Likewise, an inclusion proof says an entry is in a particular tree; it says nothing about whether the certificate's private key is secure.

Operational failure can also hide an alert. A monitor may lag, miss a log, normalize internationalized names incorrectly, or lose a notification. Periodically test with a known authorized issuance and verify the end-to-end path from log entry to analyst review. Record the time to detection and the decision outcome. No such test was performed for this article.

![Monitoring checks log coverage, name matching, alert delivery, and human disposition](../media/diagrams/certificate-transparency-monitoring.svg)

*Figure 3. Detection requires a working monitor and an issuance inventory. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Original proposed control sequence informed by RFC 9162 and CT project guidance; no monitor was run.*

## Build a Reviewable CT Response Process

Begin with an inventory of publicly trusted certificates and their expected issuing services. Subscribe a monitor to every organizational domain, and define how subdomains, wildcard certificates, and acquisitions are handled. Give alerts a responsible team and retain the evidence needed to reproduce the finding. A monitored domain without an owner is a reporting gap, not a finished control.

For each alert, compare the certificate with change records and service scans, then classify it as expected, misconfigured, suspicious, or unresolved. Preserve uncertainty while the issuer investigates. If an unauthorized certificate is confirmed, coordinate revocation, key and account investigation, and client-impact assessment. Document what was observed and when, rather than inventing a use of the certificate that was never established.

The related [public-key infrastructure](public-key-infrastructure.md), [certificate revocation](certificate-revocation.md), and [TLS 1.3 handshake](tls-1-3-handshake.md) pages cover trust and transport mechanisms. CT's narrow contribution is public, auditable evidence of certificate issuance. This entry is a researched draft based on checked sources, with no live log test or independent review.

## What's Next?

Choose one registered domain and compare its certificate inventory with results from a documented CT monitor. Verify at least one known authorized issuance end to end, including the alert's routing to a reviewer. Then document which logs and certificate types the monitor does and does not cover.

Treat an unexpected entry as a starting point for investigation. Confirm issuance authority, service use, and potential impact before declaring an incident. Revisit the monitoring scope when certificate automation, domains, or browser policy changes.

## Related Articles

- [Public-key infrastructure](public-key-infrastructure.md)
- [Certificate revocation](certificate-revocation.md)
- [TLS 1.3 handshake](tls-1-3-handshake.md)

## Sources and References

Certificate Transparency. (n.d.). *How CT works*. https://certificate.transparency.dev/howctworks/

Laurie, B., Messeri, E., & Stradling, R. (2021). *Certificate transparency version 2.0* (RFC 9162). RFC Editor. https://www.rfc-editor.org/rfc/rfc9162.html

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
