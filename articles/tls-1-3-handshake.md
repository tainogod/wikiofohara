# The TLS 1.3 Handshake Establishes Authenticated Keys Before Application Traffic

*Follow the full certificate-based exchange from ClientHello through Finished, and distinguish channel encryption from service identity, resumption, and application authorization.*

**By Wiki of Ohara Editorial · Published 2026-12-02T00:06:53-08:00**

![Client and server exchange hello messages and key shares, then authenticate encrypted handshake messages before protected application data](../media/diagrams/tls-1-3-handshake-feature.svg)

*Figure 1. Simplified full TLS 1.3 handshake with server certificate authentication. Credit: Wiki of Ohara Editorial, original diagram. Provenance: drawn from Rescorla (2026), RFC 9846; optional messages and record framing are omitted.*

The TLS 1.3 handshake is the exchange through which peers negotiate parameters, derive traffic secrets, and authenticate the connection before ordinary application data is trusted. This article describes the common full handshake using ephemeral Diffie–Hellman key exchange and a server certificate over a reliable stream. Pre-shared keys, resumption, early data, and client certificates alter the sequence or security properties and are discussed separately. The current TLS 1.3 specification is RFC 9846, published in July 2026, which obsoletes RFC 8446 (Rescorla, 2026).

A secure channel does not by itself tell an application that it has reached the intended service. The client must evaluate the certificate path and the name it expected, and the application must still decide what a connected user may do. A valid encryption key shared with the wrong endpoint is a failed identity decision. That separation matters when diagnosing a “TLS works” report that overlooks disabled name checking or a proxy that terminates the connection elsewhere.

This article follows the visible message order, explains where secrets and transcript checks enter, and walks through an illustrative browser connection. It then identifies resumption and 0-RTT exceptions and gives a verification plan. The cited RFCs were checked; no packet trace, certificate validation test, or live TLS connection was performed for this revision.

## Read the Full Handshake Message Sequence

The client begins with `ClientHello`, advertising supported versions, cipher suites, key shares, and other extensions. The server selects compatible parameters in `ServerHello`, including its share when ephemeral Diffie–Hellman is used. Each peer can then compute the shared secret without sending that secret over the network. RFC 9846 describes this exchange as the basis for deriving handshake traffic keys (Rescorla, 2026).

After `ServerHello`, the server sends protected handshake messages. In a certificate-authenticated full handshake these normally include `EncryptedExtensions`, `Certificate`, `CertificateVerify`, and `Finished`. `CertificateVerify` signs the handshake transcript using the certificate's private key; `Finished` supplies a keyed check over the transcript. An optional `CertificateRequest` appears if the server asks the client to authenticate with a certificate (Rescorla, 2026).

The client checks the server's messages and sends its own `Finished`, along with certificate messages if requested. The peers derive application traffic secrets for protected records. A simplified diagram can obscure the exact point at which each direction has keys and may send data, so protocol debugging should consult the RFC's state machine. In particular, early data is an explicit exception to the ordinary rule that application data follows the handshake.

## Derive Phase-Specific Secrets From Shared Inputs

TLS 1.3 does not send an application encryption key to the peer. Both sides derive purpose-specific secrets from the negotiated inputs using an HKDF-based key schedule. For the ordinary full handshake, an ephemeral shared secret contributes to the handshake secret; transcript-dependent derivations then produce separate client and server handshake traffic secrets. Later derivations yield application traffic secrets (Rescorla, 2026).

The transcript matters because the peers must agree on what they negotiated. `CertificateVerify` and `Finished` bind authentication and key confirmation to handshake messages rather than to an isolated certificate or key share. A network attacker who changes a negotiated parameter should cause the peer checks to fail, assuming a correct implementation and identity policy. The exact cryptographic labels and record transitions are specified in RFC 9846; this article does not replace that normative detail.

Separate secrets protect different directions and phases. This is why a single “TLS key” description is too imprecise for incident analysis or protocol implementation. The handshake also depends on the selected key-exchange mode: a PSK-only exchange does not have the same forward-secrecy property as a fresh ephemeral contribution. Record the negotiated mode when comparing connections, especially if resumption is enabled.

![Key-schedule diagram shows shared input feeding separate handshake and application traffic secrets for each direction](../media/diagrams/tls-1-3-handshake-keys.svg)

*Figure 2. TLS 1.3 derives distinct secrets for phase and direction. Credit: Wiki of Ohara Editorial, original diagram. Provenance: conceptual simplification of the RFC 9846 key schedule; it omits labels, extract steps, and optional PSK branches.*

## Validate the Server Behind a Fictional Documentation Site

Imagine a browser connecting to the fictional service `docs.example.org`. The browser advertises TLS 1.3 and a key share; the server responds with compatible parameters and a certificate claiming the service identity. The browser computes its shared secret and validates the certificate chain, signature proof, transcript check, and reference name before treating the server as the intended destination. RFC 9525 gives procedures for verifying a service identity presented through a certificate (Saint-Andre & Salz, 2023).

If the certificate is for another name or chains to an untrusted issuer, a working cipher does not repair the identity failure. A test setting that disables certificate verification can make traffic confidential to an attacker-controlled endpoint. The application should fail the connection according to its policy rather than silently accepting it. A secure deployment also needs to know whether a reverse proxy terminates TLS and what protects the next hop.

For a diagnostic record, capture the negotiated version, cipher suite, server identity checked, certificate validation outcome, and termination point without retaining private keys or sensitive requests. A packet capture can show the initial hello exchange and record timing, but protected handshake contents are not readable to an ordinary observer. This scenario describes checks to perform; no actual `docs.example.org` service or browser test was used.

## Recognize Resumption, Early Data, and Endpoint Limits

Session resumption can reduce the cost of a later connection by using a pre-shared key established earlier. A new ephemeral exchange may be combined with the PSK, while PSK-only operation has different forward-secrecy properties. A diagram of the full certificate handshake does not describe every resumed connection. Inspect the negotiated mode before assuming certificate messages or fresh key shares appeared in a particular trace (Rescorla, 2026).

Zero round-trip time, or 0-RTT, permits a client to send early application data before the normal handshake finishes. RFC 9846 warns that early data lacks cross-connection non-replay guarantees and is not forward secret in the same way as ordinary 1-RTT data. An application must account for replay before allowing a non-idempotent request through that path. Reducing latency is not a sufficient reason to enable early data for state-changing operations without that analysis.

TLS also has an endpoint boundary. A load balancer or reverse proxy can terminate one protected connection and initiate another, leaving plaintext or a new trust decision between them. Server authentication does not authorize a human user to edit a resource. RFC 9325 provides broader operational recommendations for secure TLS use, while an application still needs its own identity and authorization rules (Sheffer et al., 2022).

![Decision visual distinguishes full handshake, resumed connection, and early-data path with their different checks](../media/diagrams/tls-1-3-handshake-modes.svg)

*Figure 3. Resumption and early data change what a full-handshake diagram can establish. Credit: Wiki of Ohara Editorial, original diagram. Provenance: conceptual comparison from RFC 9846; no latency or replay measurement is claimed.*

## Verify Protocol Negotiation and Application Identity Separately

Test the client and server combination that will actually be deployed. Confirm the negotiated version and key-exchange mode, the certificate chain, and the exact reference identity the application checks. Exercise a wrong-name and an untrusted-issuer case in a controlled environment and verify that both fail as intended. A “TLS 1.3” indicator alone does not establish correct peer identity or application authorization.

If resumption or early data is enabled, test those paths independently. Record which requests can be sent early and how the service handles a replayed or duplicated request without exposing a live user action. Where a proxy terminates TLS, trace each hop and identify the identity validated on it. Keep operational evidence tied to software versions and configuration, because libraries and deployment policies can change behavior.

Use neighboring controls to complete the picture. [Public key infrastructure](public-key-infrastructure.md) explains certificate trust and issuance; [certificate revocation](certificate-revocation.md) focuses on the status of issued certificates; [key rotation](key-rotation.md) addresses lifecycle changes that can affect TLS credentials. Those checks support, but do not replace, application-level authorization after the channel is established. The current normative source for protocol behavior remains RFC 9846.

## What's Next?

For one service, write down the expected DNS name, trust anchor policy, termination point, and whether it accepts resumed sessions or early data. Inspect a controlled connection for the negotiated mode and certificate-validation result. Test a wrong-name certificate without bypassing validation and record the client’s actual failure behavior.

Then review the next hop after any proxy and test the application’s own authorization separately. Keep the TLS library, server configuration, and test evidence with the deployment record. This article was checked against primary RFCs and repository validation, but no live handshake, replay, certificate, or independent technical review was completed.

## Related Articles

- [Public key infrastructure](public-key-infrastructure.md) — the certificate trust system used in authentication.
- [Certificate revocation](certificate-revocation.md) — evaluating the status of issued certificates.
- [Key rotation](key-rotation.md) — managing cryptographic credential changes.

## Sources and References

Rescorla, E. (2026). *The Transport Layer Security (TLS) protocol version 1.3* (RFC 9846). RFC Editor. https://www.rfc-editor.org/rfc/rfc9846

Saint-Andre, P., & Salz, R. (2023). *Service identity in TLS* (RFC 9525). RFC Editor. https://www.rfc-editor.org/rfc/rfc9525

Sheffer, Y., Holz, R., & Saint-Andre, P. (2022). *Recommendations for secure use of Transport Layer Security (TLS) and Datagram Transport Layer Security (DTLS)* (RFC 9325). RFC Editor. https://www.rfc-editor.org/rfc/rfc9325

## About the Author

Wiki of Ohara Editorial prepared this researched draft from the cited IETF standards. No individual author, credential, or independent reviewer is asserted. Independent technical review remains pending.
