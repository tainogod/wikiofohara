# Email authentication with SPF, DKIM, and DMARC

> **Last updated:** 2026-11-30 08:05 UTC

> **Article status:** Researched draft · **Scope:** domain authentication and alignment for Internet mail · **Sources checked:** 2026-11-30 · **Technical review:** pending

**SPF, DKIM, and DMARC** are related controls that let a receiving mail service evaluate whether a message is authorized to use a domain. SPF checks the sending host against a domain's published policy. DKIM verifies a cryptographic signature over selected message content. DMARC connects those results to the domain visible in the From header and publishes a requested disposition and reporting policy. None proves that the human sender is trustworthy or that the message content is safe (Kitterman, 2014; Crocker et al., 2011; Herr & Levine, 2026).

## Background and terminology

Email has several identities. The SMTP envelope MAIL FROM address is used for delivery status and is commonly called the return path. A message also has a visible RFC 5322 From field. A DKIM signature declares a signing domain in its d= tag. These domains can differ legitimately, especially when a service sends mail for a customer or a mailing list forwards it. That distinction explains why a bare SPF or DKIM pass is insufficient to authenticate the visible author domain under DMARC (Herr & Levine, 2026).

The domain owner publishes SPF, DKIM keys, and DMARC policy in DNS. A receiver evaluates the records using the protocol rules and its own local policy. DNS records are declarations by the domain operator; they are not an inventory of all authorized mail unless the operator has enumerated its actual senders. A newly deployed enforcement policy can therefore reject legitimate mail from forgotten systems. The three mechanisms solve a narrower problem than phishing prevention: they constrain certain forms of domain impersonation while leaving lookalike domains, compromised legitimate accounts, malicious links, and social engineering possible.

## Mechanism

SPF evaluates whether the connecting IP address is authorized by the SPF record for the relevant SMTP identity. The receiver follows mechanisms such as ip4, ip6, and include, subject to the protocol's lookup and evaluation limits. An SPF pass for a vendor's envelope domain can be entirely valid while having no relationship to the visible From domain. Forwarding may also cause SPF to fail because the forwarder's IP is not in the original domain's authorization set (Kitterman, 2014).

DKIM signs specified header fields and a body hash with a private key. The domain publishes the corresponding public key under a selector in DNS. The receiver verifies the signature and reports a result for the signing domain. Because the signature covers selected material, message alteration by a mailing list or gateway can break verification. A valid signature indicates that a holder of the signing key took responsibility for the signed material; it does not establish that the content is true, benign, or approved by the visible person named in From (Crocker et al., 2011).

DMARC evaluates whether at least one authenticated identifier aligns with the visible From domain: an SPF pass aligned through the envelope domain or a DKIM pass aligned through the signing domain. Alignment can be relaxed or strict according to policy. The owner publishes a policy such as none, quarantine, or reject and can request aggregate reports. A receiver ultimately applies its own handling and may have local reasons to depart from the requested disposition. DMARC's current specification is RFC 9989; older implementation discussions often cite RFC 7489, so operational checks should use current requirements (Herr & Levine, 2026).

```mermaid
flowchart TD
  A[Incoming message] --> B[SPF checks sending IP]
  A --> C[DKIM verifies signature]
  B --> D[Compare SPF domain with From]
  C --> E[Compare DKIM domain with From]
  D --> F[DMARC result and receiver policy]
  E --> F
```

*Figure 1. Two independent authentication paths can satisfy DMARC alignment. Alt text: SPF and DKIM are checked separately, each authenticated domain is compared with the visible From domain, and the results feed DMARC handling. Provenance: original diagram based on RFC 7208, RFC 6376, and RFC 9989; receiver-specific exceptions are omitted.*

## Applications and worked example

Consider a hypothetical organization sending from news.example.org through a contracted mail platform. The platform uses bounce.vendor.example as MAIL FROM and signs with d=news.example.org. SPF may pass for bounce.vendor.example yet fail DMARC alignment because its organizational domain differs from example.org. If the DKIM signature passes and d=news.example.org aligns with the visible From domain, DMARC can pass. Conversely, a DKIM signature from vendor.example alone would not establish alignment with news.example.org. The exact organizational-domain comparison follows the DMARC rules; operators should inspect actual authentication results rather than infer alignment from brand names.

A safe deployment starts with an inventory of transactional services, marketing systems, help desks, and infrastructure notifications. Publish correct SPF authorization, configure each service to sign with an aligned DKIM domain where possible, and monitor DMARC aggregate data while policy is at none. Investigate failures by source and domain before increasing enforcement. An aggregate report shows patterns in receiver observations; it does not prove that every individual message was malicious. When a service cannot align, fix its domain configuration or choose an explicit subdomain strategy instead of weakening all mail from the parent domain.

## Failure modes, tradeoffs, and open questions

An SPF record with broad third-party includes increases the number of authorized senders and may hit evaluation limits. A terminal softfail is not a substitute for understanding sender inventory. DKIM keys require protection, rotation, and removal when a vendor relationship ends. Reusing one selector across unrelated systems complicates attribution. Mailing lists and forwarding still need attention: message transformations can break DKIM, and forwarding changes the sending IP. Some intermediaries use ARC to convey upstream authentication assessments, but that is a separate trust decision for the receiver.

DMARC enforcement can reduce direct spoofing of a protected domain but does not stop an attacker from registering a similar domain and authenticating mail from it. It also does not detect an attacker who controls a legitimate mailbox or an authorized sending integration. Security teams should combine authentication with account protection, abuse monitoring, user reporting, and content analysis. In incident triage, retain full headers and distinguish a receiver's authentication result from the domain owner's published intent.

## Operational verification

For a controlled message from each authorized sender, inspect Authentication-Results at a receiving system, its SMTP envelope domain, From domain, and DKIM d= value. Check that at least one passing mechanism aligns with From and that DNS records match the intended sender configuration. Then test a rejected or quarantined path in a controlled environment; a DNS lookup alone cannot verify receiver behavior. Compare aggregate reporting over time before tightening policy, especially for low-volume systems that may not appear in a short sample. These are verification steps, not tests performed for this article. RFC requirements and the illustrative alignment logic were source checked, but no production mail was sent.

## Related articles

- [DNSSEC validation](dnssec-validation.md)
- [Threat modeling](../security/threat-modeling.md)
- [Topic index](../reference/topic-index.md)

## References

Crocker, D., Hansen, T., & Kucherawy, M. (2011). *DomainKeys Identified Mail (DKIM) signatures* (RFC 6376). RFC Editor. https://www.rfc-editor.org/rfc/rfc6376

Kitterman, S. (2014). *Sender Policy Framework (SPF) for authorizing use of domains in email, version 1* (RFC 7208). RFC Editor. https://www.rfc-editor.org/rfc/rfc7208

Herr, T., & Levine, J. (2026). *Domain-based Message Authentication, Reporting, and Conformance (DMARC)* (RFC 9989). RFC Editor. https://www.rfc-editor.org/rfc/rfc9989

## Editorial and verification record

The three primary RFCs were checked on 2026-11-30. The worked example uses fictional domains and describes expected protocol evaluation, not an observed delivery result. Figure 1 is original. Markdown and internal links are subject to automated repository checks. Independent mail-system review and live interoperability testing are pending.
