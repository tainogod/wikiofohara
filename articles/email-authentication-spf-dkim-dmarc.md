# How SPF, DKIM, and DMARC Authenticate Different Email Domain Identities

*Trace the envelope sender, signing domain, and visible From address to diagnose alignment, forwarding failures, and the limits of domain authentication.*

**By Wiki of Ohara Editorial · Published 2026-11-30T00:10:36-08:00**

![An email passes separate SPF and DKIM checks before DMARC compares their domains with the visible From address](../media/diagrams/email-authentication-feature.svg)

*Figure 1. SPF and DKIM provide separate paths to DMARC alignment. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial interpretation of RFCs 7208, 6376, and 9989, checked 2026-12-03; receiver-specific handling is omitted.*

Email authentication involves several domain identities that a reader may never see. Sender Policy Framework (SPF) authorizes a sending IP address for an SMTP domain, while DomainKeys Identified Mail (DKIM) verifies a signature tied to a signing domain. Domain-based Message Authentication, Reporting, and Conformance (DMARC) asks whether a passing SPF or DKIM identity aligns with the domain in the visible From field. These checks make certain forms of direct domain spoofing harder, but do not establish that a person or message is trustworthy (Kitterman, 2014; Crocker et al., 2011; Herr & Levine, 2026).

The identities often differ for legitimate reasons. A bulk-mail platform may use its own SMTP return-path domain to handle bounces while signing messages for a customer's domain. A mailing list may forward or alter a message after the original sender authenticated it. The receiver must evaluate the actual protocol identifiers rather than treating a vendor logo, display name, or mailbox name as evidence of alignment.

This article focuses on domain-level mail authentication and operational diagnosis, not message-content filtering or mailbox compromise. It follows one hypothetical message through SPF, DKIM, and DMARC, then explains deployment and failure modes. The example uses reserved-style fictional domains and describes expected evaluation, not observed delivery. No production message, DNS lookup, or receiver test was performed for this revision.

## Identify the Three Domains Before Reading Results

The SMTP envelope carries a MAIL FROM identity used for delivery status; a receiver can also use a HELO identity in SPF evaluation under the protocol rules. Separately, the message header has an RFC 5322 From field visible to a recipient. A DKIM-Signature header identifies its signing domain with the `d=` tag and its selector with `s=`. The same message can therefore involve three or more domains without any protocol violation (Kitterman, 2014; Crocker et al., 2011).

DMARC uses the RFC 5322 From domain as its central reference. It does not accept an arbitrary SPF pass for a vendor return path as proof that the visible From domain was authorized. Nor does a valid DKIM signature from an unrelated third party necessarily satisfy DMARC. At least one passing mechanism must have an authenticated domain that aligns under the applicable DMARC policy and organizational-domain rules (Herr & Levine, 2026).

The sender publishes SPF, DKIM key, and DMARC policy records in DNS, but publication alone does not prove every authorized sender has been inventoried. A forgotten help-desk system can send legitimate mail that fails a newly strict policy. A receiver also applies local policy and may handle a message differently from the domain owner's requested disposition. Distinguish the owner's declaration, the receiver's authentication result, and the final delivery decision.

## Follow the SPF and DKIM Authentication Paths

SPF asks whether the connecting IP address is authorized by the SPF record for the evaluated SMTP domain. Its mechanisms can refer to IP ranges or other domains, subject to protocol evaluation limits. A pass is specific to that evaluated identity and IP; it says nothing by itself about the message's visible author. Ordinary forwarding can break SPF because the forwarder's IP may be absent from the original sender's policy (Kitterman, 2014).

DKIM signs selected header fields and a body hash using a private key. The receiver retrieves the public key from DNS at the selector and signing domain, then verifies the signature. This can survive a change in the sending IP, but message modification by an intermediary may invalidate it. A successful DKIM result means that a holder of the signing key took responsibility for signed material, not that the content is benign or factually correct (Crocker et al., 2011).

Consider a hypothetical message with From `alerts@example.org`, MAIL FROM `bounces.vendor.test`, and a DKIM signature using `d=example.org`. SPF may pass for the vendor's envelope domain yet remain unaligned with the visible From domain. If the DKIM signature passes, its signing domain aligns and can satisfy DMARC. If the only passing signature instead uses `d=vendor.test`, neither path necessarily aligns. This is a protocol illustration, not a tested mailbox or DNS configuration.

![A fictional vendor-sent message has an unaligned SPF path but an aligned DKIM path](../media/diagrams/email-authentication-alignment.svg)

*Figure 2. Distinct outcomes for the same message's envelope and signature domains. Credit: Wiki of Ohara Editorial, original diagram. Provenance: hypothetical identities evaluated against RFC 9989 alignment rules, checked 2026-12-03; no live message was sent.*

## Apply DMARC Alignment and Requested Policy

DMARC evaluates SPF and DKIM results in relation to the domain in the RFC 5322 From field. Either a passing aligned SPF result or a passing aligned DKIM result can satisfy the authentication requirement. Alignment can be strict, requiring the same domain, or relaxed, permitting a qualifying organizational-domain relationship. The exact relationship depends on the current protocol rules, not a visual similarity between names (Herr & Levine, 2026).

The domain owner can request `none`, `quarantine`, or `reject` handling through its published policy. `none` is useful while measuring the effect of a deployment, but it is not an enforcement request against unauthenticated mail. `quarantine` and `reject` express stronger preferences; the receiving system retains discretion under its own local policy. Reported disposition and observed mailbox placement can therefore differ.

A practical rollout begins with sender inventory, then tests alignment for each stream: transactional mail, marketing, support, internal alerts, and outsourced services. Configure at least one reliable aligned path for every legitimate stream, usually by setting an aligned DKIM signing domain when the envelope domain belongs to a vendor. Examine receiver reports and message headers before tightening policy. RFC 9989 is the current DMARC protocol specification and obsoletes RFC 7489, so older implementation notes need that version context (Herr & Levine, 2026).

## Separate Authentication Failure From Delivery and Safety

A forwarded message may lose SPF alignment because the last sending IP changed, while an intact aligned DKIM signature can still carry DMARC. A mailing list that rewrites a signed header or body can break DKIM as well. These are known interoperability pressures, not proof that the original sender was malicious. Inspect the chain of handlers and the receiver's Authentication-Results before assigning a cause (Kitterman, 2014; Crocker et al., 2011).

SPF records can become difficult to maintain when they include many third-party senders or exceed lookup limits. DKIM keys need protection and removal when a vendor relationship ends; shared selectors can make ownership harder to track. A strict DMARC policy deployed before all senders are aligned may block legitimate mail. Operators should treat failures by source and identity rather than weakening an entire domain's policy in response to one undocumented integration.

Passing domain authentication does not make a message safe. An attacker can register a lookalike domain and authenticate mail from it, or use a compromised legitimate account or authorized sending platform. DMARC also does not validate claims in the body or inspect attachments. Account security, abuse monitoring, user reporting, and content controls address different risks. In an investigation, preserve full headers and separate authentication evidence from judgments about sender intent.

![A diagnosis chart separates failed alignment, broken authentication, and authenticated malicious mail](../media/diagrams/email-authentication-diagnosis.svg)

*Figure 3. Authentication and safety require different conclusions. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of RFCs 7208, 6376, and 9989, checked 2026-12-03; examples describe possible outcomes rather than measurements.*

## Verify a Sender Stream Without Inventing a Pass

For each authorized stream, record a controlled message's visible From domain, SMTP envelope domain, sending IP, DKIM `d=` domain, selector, and receiver Authentication-Results. Check the published DNS records against those identities and confirm that at least one passing path aligns. A DNS record lookup alone cannot show how a particular receiver evaluated a message. Retain time, receiver, and message identifiers with sensitive content redacted.

When a message fails, first determine which underlying mechanism failed and whether a passing mechanism was merely unaligned. Check whether forwarding changed the connecting IP, whether a gateway altered signed content, or whether the selected DKIM key is missing or stale. Compare the observed disposition with the published DMARC policy and any local receiver exception. Do not infer the identity of a human sender from domain-level results.

The three primary RFCs were checked for this revision, including the current DMARC specification. Article structure, relative links, metadata, and SVG XML were checked locally. No message was sent, DNS record queried, signature verified, or receiver behavior measured. Independent mail-system review remains pending, and the hypothetical example should not be cited as an interoperability test.

## What's Next?

Start with one real sender stream and list its envelope, signing, and visible From domains. Send a controlled message through its normal route, then examine the receiver's authentication results and the message headers. If no passing mechanism aligns, fix that stream's configuration before changing the parent domain's policy.

Repeat the check across all authorized senders and receivers that matter to your organization. Document forwarding and mailing-list paths separately, because they may alter the evaluation. Only then consider stronger DMARC enforcement, while retaining the evidence needed to distinguish delivery problems from spoofing attempts.

## Related Articles

- [DNSSEC validation](dnssec-validation.md)
- [Threat modeling](../security/threat-modeling.md)
- [Defensive operations](../security/defensive-operations.md)

## Sources and References

Crocker, D., Hansen, T., & Kucherawy, M. (2011). *DomainKeys Identified Mail (DKIM) signatures* (RFC 6376). RFC Editor. https://www.rfc-editor.org/rfc/rfc6376

Herr, T., & Levine, J. (2026). *Domain-based message authentication, reporting, and conformance (DMARC)* (RFC 9989). RFC Editor. https://www.rfc-editor.org/rfc/rfc9989

Kitterman, S. (2014). *Sender Policy Framework (SPF) for authorizing use of domains in email, version 1* (RFC 7208). RFC Editor. https://www.rfc-editor.org/rfc/rfc7208

## About the Author

Wiki of Ohara Editorial prepared this article. No individual author, credential, or independent technical reviewer is attributed to this revision.
