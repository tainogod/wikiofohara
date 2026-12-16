# ACME Certificate Issuance and Renewal Depend on Verified Domain Control

*An automated renewal service must validate evidence of domain control, manage keys safely, and confirm that every endpoint actually serves the replacement certificate.*

**By Wiki of Ohara Editorial · Published 2026-12-16T01:26:46-08:00**

![An ACME client communicates with its certificate authority and a separate domain validation endpoint before deploying a certificate](../media/diagrams/acme-certificate-renewal-feature.svg)

*Figure 1. Certificate issuance involves a validation transaction and a separate deployment transaction. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Conceptual synthesis of RFC 8555, sections 4 and 7.*

Automatic Certificate Management Environment (ACME) is the protocol used by a certificate applicant and a certificate authority (CA) to automate issuance and related certificate management operations. RFC 8555, published in March 2019, defines the protocol for verifying control of identifiers and obtaining X.509 certificates (Barnes et al., 2019). An administrator can use an ACME client to request and replace certificates without completing an individual manual validation form each time. The resulting certificate still depends on the normal public key infrastructure and on the CA's issuance policies.

A certificate is evidence of a relationship between an identifier and a public key, as attested by the issuing CA. It is not proof that the web application behind a hostname is safe, nor does it imply that a DNS zone belongs to the legal entity operating a particular business. A TLS connection and a certificate renewal are separate operations: the first uses existing credentials to authenticate a connection, while the second obtains credentials for later connections. Keeping that distinction clear helps diagnose outages in environments that otherwise appear fully automated.

Consider a team running a public service behind two load balancers. It has a valid certificate today, and a service process obtains its replacement next week. If one load balancer continues to present the old certificate, the eventual expiration will affect requests that land on that node even though the renewal job reported success. The practical question is therefore how to verify the complete chain of work from the CA's authorization decision to the certificate observed by a real client.

## Accounts, orders, and the keys that authorize requests

An ACME client discovers the CA's protocol endpoints from a directory object, then registers or looks up an account. The client proves possession of its account private key when signing protocol requests using JSON Web Signatures. The server associates later signed requests with that account and applies replay protection using server-issued nonces (Barnes et al., 2019, sections 6 and 7). The certificate key, by contrast, is the key whose public portion will appear in the issued certificate.

Separating those two keys has practical consequences. If the TLS private key is exposed, someone possessing it may be able to impersonate the corresponding endpoint under appropriate network and trust conditions. If an ACME account key is exposed, the risk concerns unauthorized management operations under that account, including the use of existing authorizations subject to CA policy. Neither key belongs in an application repository, a container image, or a shared incident report.

An order records the identifiers the applicant wants and the CA's requirements for their authorization. For example, an order may cover both example.com and www.example.com. The applicant has to satisfy the necessary authorizations, unless the server accepts existing valid authorization records. The order and authorization objects have their own statuses, so an order identifier should be retained in diagnostic logs rather than treating every unsuccessful response as an entirely new transaction.

## How an authority validates a requested domain

An ACME challenge asks the applicant to demonstrate control of an identifier through a mechanism supported by the CA. With HTTP-01, the applicant makes a challenge response available at a designated path on the relevant hostname, and the CA checks the response over HTTP. The response associates the server's challenge with the applicant's account key. If a reverse proxy redirects or rewrites the path, a valid response prepared on the origin alone may not be sufficient (Barnes et al., 2019, section 8).

DNS-01 places a derived value in a designated TXT record under the domain's challenge namespace. The CA observes that record through DNS. This works where an HTTP service is not publicly available and supports wildcard issuance at Let's Encrypt, but it requires authorized control over the relevant DNS records (Let's Encrypt, 2026). DNS propagation and caching make the time between record creation and remote visibility important, especially when authoritative servers disagree.

A team should choose the challenge mechanism according to its existing trust boundaries. In the load-balancer example, HTTP validation requires a predictable response through the public frontend path; DNS validation can instead use a dedicated record-management capability restricted to challenge records. A broadly privileged DNS credential stored on every web server is a larger exposure than the renewal process requires. Where provider permissions are too coarse, a separate, narrowly delegated validation zone may reduce the privilege granted to the ACME client.

![HTTP-01 checks a public web endpoint while DNS-01 checks an authoritative TXT response](../media/diagrams/acme-certificate-renewal-challenges.svg)

*Figure 2. The two challenge paths depend on different infrastructure and privileges. Credit: Wiki of Ohara Editorial, original diagram. Provenance: RFC 8555, section 8, and the Let's Encrypt challenge guide; example hostnames are illustrative.*

## From a valid authorization to a deployed certificate

When the order is ready, the client submits a certificate signing request (CSR) to the order's finalization endpoint. Its identifiers must correspond to the identifiers specified in the original order. A finalized order can remain in processing while the CA issues the certificate; the client observes its status before attempting retrieval (Barnes et al., 2019, section 7.4). That intermediate state is useful because a delayed response does not justify repeatedly ordering certificates.

Once issuance is complete, the client retrieves the issued certificate chain and associates it with the private key used to construct the CSR. The operator should check that the leaf public key corresponds to the expected private key, names match the requested service, validity dates are appropriate, and the configured chain validates against the intended trust store. These are distinct from the CA's domain-control check. A perfectly valid certificate can be the wrong certificate for a specific service if it was installed on the wrong endpoint.

For the two load balancers, stage the new key and chain using restrictive file permissions or the platform's secret store, then deploy using a supported configuration transaction. Keep the previous valid version available for authorized rollback unless it was compromised. After reloading or replacing each frontend, make a TLS connection through an independent client using the expected server name and verify the certificate that is actually presented. A successful local file write is not sufficient evidence of successful renewal for the service.

## Renewal timing, retries, and outage recovery

Renewal should start well before expiration so that a temporary CA or DNS failure does not immediately become a service outage. Let's Encrypt's integration guide recommends using ACME Renewal Information (ARI) when available and provides a lifetime-relative fallback schedule (Let's Encrypt, 2025). Do not assume that a certificate lifetime or provider policy will remain fixed. Calculate the alert and renewal schedule from the validity interval of each deployed certificate and the guidance applicable to its issuer.

A renewal process can fail because validation cannot reach the expected endpoint, an account or DNS credential has become invalid, the CA is returning a rate-limit response, or a certificate deployment operation is failing. The status and error associated with the failed stage provide better diagnostic evidence than a generic “renewal failed” message. Honor a server's retry guidance, use bounded backoff, and avoid turning a temporary interruption into a flood of new orders.

An illustrative service has 20 days of validity remaining and experiences a DNS validation failure on its next renewal. The correct response is to preserve the current working credentials while investigating the authorized DNS update and observing the result through the public authoritative infrastructure. If the replacement has already been issued, resume deployment rather than request another certificate. If compromise is suspected, treat containment, replacement, and revocation as an incident rather than casually restoring the compromised key.

![Renewal failure is handled according to whether validation, issuance, or deployment has failed](../media/diagrams/acme-certificate-renewal-recovery.svg)

*Figure 3. A stage-specific recovery plan avoids repeated issuance when only deployment needs repair. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Proposed operational decision model based on RFC 8555 order statuses and the Let's Encrypt integration guide; no outage measurement is implied.*

## Operating a renewable certificate inventory

An organization should maintain a certificate inventory keyed by service and endpoint, with the names covered, owning team, issuing CA, expiration observed from the installed certificate, challenge mechanism, account reference, deployment destination, and last successful independent verification. Keep private key material out of that inventory. A useful monitoring signal is the remaining lifetime of the certificate actually being served by each endpoint, with separate monitoring for the renewal job and the destination configuration.

Test renewal in a staging CA environment or an authorized nonproduction service before relying on it for production. Use a test hostname, run an issuance transaction, simulate a temporary validation failure, and prove that the client resumes appropriately. Verify whether an interrupted deployment leaves the preceding valid certificate in service. Staging credentials and certificates must remain separate from production trust decisions.

An outage recovery exercise should also address the loss of a frontend and the loss of the renewal process's persistent state. Recreating every ephemeral instance should not automatically result in every instance ordering a new certificate: Let's Encrypt specifically recommends durable storage for credentials where the architecture allows it (Let's Encrypt, 2025). Where keys must remain hardware-bound, plan for the fact that a replacement machine may require separate issuance. The best policy depends on the threat model and the deployment design rather than on convenience alone.

## What's Next?

Begin with one authorized service, identify its challenge mechanism and renewal owner, and check the certificate served by each public frontend. Trace the public key and names in the installed certificate back to the replacement transaction and record the next renewal decision in the inventory. An exercise that leaves an old certificate on one node is a useful way to test whether monitoring actually detects deployment drift.

As certificate lifetimes or CA policies change, repeat the staging exercise and revise the recovery thresholds. A CA response marked valid should remain a milestone, not the final success condition for the entire service. Operational success requires evidence from the endpoint that users connect to, with sufficient time remaining for safe recovery.

## Related Articles

- [Public key infrastructure](public-key-infrastructure.md)
- [TLS 1.3 handshake](tls-1-3-handshake.md)
- [DNS resolution](dns-resolution.md)

## Sources and References

Barnes, R., Hoffman-Andrews, J., McCarney, D., & Kasten, J. (2019). *Automatic Certificate Management Environment (ACME)* (RFC 8555). Internet Engineering Task Force. https://www.rfc-editor.org/info/rfc8555/

Let's Encrypt. (2026, February 12). *Challenge types*. https://letsencrypt.org/docs/challenge-types/

Let's Encrypt. (2025, June 23). *Integration guide*. https://letsencrypt.org/docs/integration-guide/

## About the Author

Wiki of Ohara Editorial prepared this researched reference entry. No individual author or independent technical reviewer is attributed.