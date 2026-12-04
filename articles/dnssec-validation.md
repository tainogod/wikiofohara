# DNSSEC Validation Checks the Chain Behind a DNS Answer

*Follow trust anchors, delegation records, signatures, and denial proofs to distinguish authenticated answers from unsigned or broken DNS data.*

**By Wiki of Ohara Editorial · Published 2026-11-29T00:29:44-08:00**

![A validating resolver follows a trust anchor through parent DS and child DNSKEY records before checking an answer signature](../media/diagrams/dnssec-validation-feature.svg)

*Figure 1. The simplified chain connects a configured trust anchor to a signed answer. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial rendering of RFCs 4033–4035, checked 2026-12-03; key rollover and negative answers are shown separately below.*

DNS Security Extensions (DNSSEC) validation checks whether a DNS answer can be authenticated through a chain of signed records. A validating recursive resolver begins with a configured trust anchor, checks signed delegations, and verifies the record set returned for a name. The result helps detect altered DNS data or a broken signing chain. DNSSEC does not encrypt queries or establish that the service reached through the answer is trustworthy.

The validator does more than verify a single signature. It must know which key is authorized for the zone, whether the signature covers the requested record set, and whether the signature is valid at the relevant time. It must also distinguish a deliberately unsigned child zone from a signed zone whose data fails validation. Those cases have different operational meanings.

This article focuses on a resolver's validation decisions rather than the steps to operate a signing service. It covers the principal records, positive and negative answers, status outcomes, and failure diagnosis. A hypothetical address lookup illustrates the mechanism; no live DNS query or cryptographic verification was run for this revision. Protocol claims are grounded in the relevant RFCs.

## Start With an Authenticated Trust Anchor

An RRset is a group of resource records with the same owner name, class, and type. RRSIG records carry signatures over RRsets, while DNSKEY records publish keys for a zone. A signature can be mathematically valid without belonging to the authorized zone. The resolver needs a path from a trusted starting key to the key that signed the answer (Arends et al., 2005b, 2005c).

The trust anchor is configured or obtained through an external trusted process. Many resolvers use a root-zone anchor, but the essential property is authenticated starting knowledge, not a particular hard-coded name. RFC 4035 describes this starting point as knowledge of an authenticated DNSKEY or DS record (Arends et al., 2005c). A validator cannot derive initial trust solely from the unverified answer it is evaluating.

DS records in a parent zone identify a child's DNSKEY through a digest. The validator authenticates the parent's signed DS RRset, checks the child key against that DS, and then uses the authenticated child key to verify signed child RRsets. The process can repeat down the DNS tree. A missing or incorrect link changes the validation result even if the final answer arrives from a server that appears operational.

## Check the Answer and the Delegation

For a positive answer, the validator checks the RRSIG covering the requested RRset against the appropriate authenticated DNSKEY. The covered name, type, algorithm, and signature validity interval must fit the response and the validator's rules. A signed A record does not automatically authenticate an unrelated TXT record because signatures cover RRsets, not the whole DNS message (Arends et al., 2005b, 2005c).

The parent-child boundary is just as important. A signed proof that a child has no DS can establish an insecure delegation, meaning that the downstream zone is intentionally outside the authenticated chain. That differs from a signed child whose required signature is missing or invalid. RFC 4033 describes these as insecure and bogus outcomes, respectively (Arends et al., 2005a).

Consider a hypothetical lookup of an A record in a signed zone. If an intermediary changes the address without producing an authorized signature, the resolver cannot validate the altered RRset. It should not present that altered data as secure merely because it received a syntactically valid DNS response. This illustrates signature checking; it is not evidence that a named domain or resolver was tested.

![Secure, insecure, bogus, and indeterminate outcomes are separated by the evidence a validating resolver has](../media/diagrams/dnssec-validation-states.svg)

*Figure 2. Four validation states and their differing meanings. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original summary of RFC 4033 state definitions, checked 2026-12-03; the boxes describe decisions, not observed resolver output.*

## Authenticate a Negative Answer Too

An NXDOMAIN response says that the requested name does not exist, but an unsigned assertion alone cannot prove that absence in a signed zone. NSEC records can establish a signed interval of names and types that rules out the requested data. The validator checks the denial evidence and its signatures under the applicable protocol rules (Arends et al., 2005b, 2005c). A negative answer is part of the security decision, not merely an empty positive answer.

NSEC3 provides an alternative form of authenticated denial based on hashed owner names. Its records can support proof of nonexistence without publishing the same clear-text ordering of names as NSEC (Laurie et al., 2008). The proof still needs valid signatures and correct coverage for the specific question. A hash in an NSEC3 record is not, by itself, evidence that every conceivable name is absent.

Negative-answer validation has edge cases, including wildcard names, aliases, and insecure delegations. An operator should inspect the exact response and chain instead of treating every NXDOMAIN as either safe or hostile. A resolver may cache validated negative information according to DNS rules, so a stale or broken proof can affect many clients. Diagnose the record set and signature state at the resolver that made the decision.

## Distinguish Failure From an Unsigned Zone

RFC 4033 describes secure, insecure, bogus, and indeterminate states (Arends et al., 2005a). Secure means the resolver can validate through a trust anchor; insecure means the chain proves an unsigned branch or local policy marks one as such. Bogus means a signed branch should validate but does not. Indeterminate means the validator lacks a trust anchor sufficient to decide for that part of the tree.

Expired signatures, clock error, missing DNSKEY or DS records, and faulty key rollover can make legitimate operations fail validation. The resolver may reject data even though no attacker modified it. Conversely, an unsigned delegation is not automatically a configuration error. Compare the signed parent proof, child keys, answer signatures, and validator clock before assigning a cause.

DNSSEC secures a narrow boundary. It does not hide the query from observers, replace transport protection, or authenticate the web server reached after resolution. The AD bit can communicate that a recursive resolver considers response data authentic, but RFC 4035 warns a stub resolver not to rely on that claim unless it trusts the resolver and the channel to it (Arends et al., 2005c). The application still needs its own trust and transport decisions.

![A diagnostic tree separates unsigned delegation, failed signature chain, and missing trust-anchor evidence](../media/diagrams/dnssec-validation-diagnosis.svg)

*Figure 3. Validation outcomes lead to different troubleshooting questions. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of RFCs 4033 and 4035, checked 2026-12-03; no live DNS result is implied.*

## Verify the Resolver's Decision in Practice

In a controlled environment, query a known signed name through the intended validating resolver and capture the returned status, RRsets, DNSKEY, DS, and RRSIG records. Trace each signature to the authenticated key and compare validity times with the resolver's clock. Record the resolver software, trust-anchor state, query flags, and command used. These are proposed checks; no resolver was queried for this article.

Also test a deliberately unsigned delegation and a negative answer from a signed zone. A verified absence of DS should lead to an insecure branch, while a signed denial proof requires its own validation. Compare the application-visible response with the resolver's internal validation log when available. Do not treat an AD bit seen over an untrusted client-to-resolver path as independent proof.

For this revision, RFCs 4033, 4034, 4035, and 5155 were checked, and article structure, links, metadata, and SVG parsing were validated locally. No DNS packet capture, cryptographic signature check, or key-rollover simulation was executed. Independent DNSSEC review remains pending. A production troubleshooting note should preserve the exact name, type, time, resolver version, and observed chain before claiming a result.

## What's Next?

Begin with one DNS answer that matters to your service and determine which resolver makes the validation decision. Identify its trust anchor and whether the application receives the answer over a trustworthy path. Then trace the parent DS, child DNSKEY, and answer RRSIG, noting any gap rather than treating a response code as a complete explanation.

For a failure, separate an authenticated unsigned delegation from a broken signed chain and inspect negative proofs when the name is absent. Record the resolver version, clock, and observed RRsets. That evidence turns “DNSSEC broke the site” into a specific key, signature, delegation, or trust-path question.

## Related Articles

- [Networking](../it/networking.md)
- [Threat modeling](../security/threat-modeling.md)
- [Defensive operations](../security/defensive-operations.md)

## Sources and References

Arends, R., Austein, R., Larson, M., Massey, D., & Rose, S. (2005a). *DNS security introduction and requirements* (RFC 4033). RFC Editor. https://www.rfc-editor.org/rfc/rfc4033

Arends, R., Austein, R., Larson, M., Massey, D., & Rose, S. (2005b). *Resource records for the DNS security extensions* (RFC 4034). RFC Editor. https://www.rfc-editor.org/rfc/rfc4034

Arends, R., Austein, R., Larson, M., Massey, D., & Rose, S. (2005c). *Protocol modifications for the DNS security extensions* (RFC 4035). RFC Editor. https://www.rfc-editor.org/rfc/rfc4035

Laurie, B., Sisson, G., Arends, R., & Blacka, D. (2008). *DNS security (DNSSEC) hashed authenticated denial of existence* (RFC 5155). RFC Editor. https://www.rfc-editor.org/rfc/rfc5155

## About the Author

Wiki of Ohara Editorial prepared this article. No individual author, credential, or independent technical reviewer is attributed to this revision.
