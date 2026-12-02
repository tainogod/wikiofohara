# TLS 1.3 handshake

> **Last updated:** 2026-12-02 08:00 UTC
>
> **Article status:** Researched draft · **Scope:** Full TLS 1.3 handshake and derivation of traffic secrets · **Sources checked:** 2026-12-02 · **Technical review:** pending

The **TLS 1.3 handshake** is the exchange by which a client and server agree on cryptographic parameters, derive shared traffic keys, and authenticate the server before protected application data is trusted. This article describes the ordinary full handshake over a reliable stream, including ephemeral Diffie–Hellman key exchange and certificate authentication. Resumption, pre-shared keys, early data, client certificates, and application-specific identity rules need additional care. TLS protects a channel; an application still has to decide which server name and certificate identity it will accept (Rescorla, 2026; Saint-Andre & Salz, 2023).

## Background and terminology

TLS 1.3 is the current protocol version specified by RFC 9846, which obsoletes RFC 8446. Many tutorials still cite the older RFC; readers should use the newer specification when checking normative requirements (Rescorla, 2026). A handshake message is a structured protocol message, while a record is the unit protected and carried by TLS. The handshake begins in plaintext and then switches to keys derived from the negotiated shared secret. The client and server maintain separate write secrets, so each direction has independent traffic protection.

The most common full handshake starts with a client-generated ephemeral key share. The server replies with its own key share. Both parties compute the same Diffie–Hellman shared secret without transmitting that secret itself. The transcript of handshake messages enters key derivation and authentication checks. This ties the resulting keys and Finished messages to what both peers actually negotiated. HKDF, the HMAC-based extract-and-expand key derivation function, separates input key material into purpose-specific secrets (Rescorla, 2026; Krawczyk & Eronen, 2010).

## Mechanism

The client sends **ClientHello** with supported protocol versions, cipher suites, key shares, and other extensions. The server chooses compatible parameters and sends **ServerHello**, including its selected key share. Both sides can now calculate a shared secret and derive handshake traffic secrets. Subsequent server handshake messages are encrypted: typically EncryptedExtensions, Certificate, CertificateVerify, and Finished. The certificate chain supplies an identity claim; CertificateVerify proves possession of the certificate's private key for the transcript; Finished authenticates the handshake transcript with a derived key (Rescorla, 2026).

```mermaid
sequenceDiagram
  participant Client
  participant Server
  Client->>Server: ClientHello and key share
  Server->>Client: ServerHello and key share
  Server->>Client: Encrypted parameters and authentication
  Client->>Server: Finished
  Client->>Server: Protected application data
```

*Figure 1. Original simplified full-handshake sequence. Alt text: the client and server exchange key shares, the server sends encrypted authentication messages, the client sends Finished, and protected application data follows. Provenance: drawn for this article from RFC 9846; it omits optional messages and record-layer detail.*

After receiving the server messages, the client validates the certificate path, the intended reference identity, the signature, and Finished. It then sends its own Finished. The parties derive application traffic secrets from the key schedule. Applications should treat the peer as authenticated only if their specified identity checks succeed. A valid certificate for a different name is not authorization to talk to the intended service (Saint-Andre & Salz, 2023). TLS libraries usually perform much of this work, but application configuration controls trust stores, name checks, and whether insecure overrides are allowed.

The key schedule derives an early secret, a handshake secret, and a master secret. In the ordinary full handshake, the fresh ephemeral shared secret contributes to the handshake secret; transcript-bound derivations produce separate client and server handshake secrets and later application secrets. Readers should not collapse this into “the two peers exchange an encryption key.” The key is never sent in the clear, and different keys serve different directions and phases. RFC 9846 details the HKDF labels and inputs, while RFC 8448 provides worked handshake traces for the earlier TLS 1.3 specification (Rescorla, 2026; Thomson, 2019).

## Applications and worked example

In a **hypothetical** GitHub-hosted service deployment, a browser connects to `docs.example.org`. The browser advertises TLS 1.3 and a key share. The server replies with a compatible key share and a certificate that it claims is valid for `docs.example.org`. The browser computes the shared secret, checks the certificate path and name, verifies CertificateVerify and Finished, then sends its Finished. Only then should the application accept the connection as the intended server and transmit sensitive requests. A network observer may see addresses, timing, and some initial handshake metadata; TLS is not a general anonymity system.

If the server certificate is expired, untrusted, or for another name, the client must not silently treat the encrypted channel as authenticated. Encryption alone could protect traffic to an attacker-controlled endpoint. Likewise, if an application disables certificate validation for a test environment and accidentally ships that setting, the cryptography can be functioning while the identity guarantee fails. The practical configuration review therefore checks both protocol negotiation and application-level peer identity rules (Saint-Andre & Salz, 2023).

For diagnostic work, capture the negotiated version, cipher suite, certificate chain, name checked, and any validation error without collecting private keys or sensitive application data. Packet traces can show message order but cannot reveal encrypted handshake content without authorized secrets. A tool's “TLS 1.3” label confirms a negotiated version, not that the application verified the correct peer or used safe authorization after connection. Tests should separately exercise a wrong-name certificate and an untrusted issuer in a controlled environment.

## Failure modes, tradeoffs, and open questions

Session resumption and early data reduce latency but change the threat analysis. Early data can be replayed and is unsuitable for non-idempotent operations unless the application handles that property. A pre-shared-key-only mode can lack the forward-secrecy property of a fresh ephemeral exchange. Middleboxes, proxies, and TLS termination move the endpoint of protection; a service behind a reverse proxy should trace where plaintext appears and which identity is authenticated on each hop (Rescorla, 2026).

The handshake also does not tell an application whether a user is authorized. Server authentication establishes a channel to a named peer; user authentication and resource authorization are separate layers. Certificate revocation behavior, local trust-store policy, and operational key rotation can vary. Those details should be documented for the particular client and deployment rather than inferred from a diagram of the protocol. RFC 9325 gives broader operational recommendations for TLS use, including configuration and lifecycle concerns (Sheffer et al., 2022).

## Related articles

- [Public key infrastructure](public-key-infrastructure.md)
- [Certificate topics](../reference/topic-index.md)
- [DNSSEC validation](dnssec-validation.md)

## References

Krawczyk, H., & Eronen, P. (2010). *HMAC-based extract-and-expand key derivation function (HKDF)* (RFC 5869). RFC Editor. https://www.rfc-editor.org/rfc/rfc5869

Rescorla, E. (2026). *The Transport Layer Security (TLS) protocol version 1.3* (RFC 9846). RFC Editor. https://www.rfc-editor.org/rfc/rfc9846

Saint-Andre, P., & Salz, R. (2023). *Service identity in TLS* (RFC 9525). RFC Editor. https://www.rfc-editor.org/rfc/rfc9525

Sheffer, Y., Holz, R., & Saint-Andre, P. (2022). *Recommendations for secure use of Transport Layer Security (TLS) and Datagram Transport Layer Security (DTLS)* (RFC 9325). RFC Editor. https://www.rfc-editor.org/rfc/rfc9325

Thomson, M. (2019). *Example handshake traces for TLS 1.3* (RFC 8448). RFC Editor. https://www.rfc-editor.org/rfc/rfc8448

## Editorial and verification record

RFC 9846, RFC 9525, RFC 5869, RFC 9325, and RFC 8448 were checked on 2026-12-02 for the claims attached to them. The figure is an original simplification of the full handshake. No live TLS exchange or certificate validation test was run for this article; the example is hypothetical. Independent technical review is pending. Optional handshakes and precise record encodings require consulting RFC 9846.
