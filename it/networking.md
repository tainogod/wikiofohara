# Networking

> **Last updated:** 2026-11-29 11:08 UTC

A network moves data between endpoints. Troubleshooting begins by locating where a request stops.

| Term | Meaning |
| --- | --- |
| IP address | Address used to route packets to a network interface |
| DNS | System that translates names into records such as IP addresses |
| Port | Number identifying a service on a host |
| TCP / UDP | Transport protocols with different delivery guarantees |
| TLS | Protocol used to authenticate and encrypt many connections |
| HTTP | Request and response protocol used by web apps and APIs |

## Diagnostic sequence

Check the client's connection, name resolution, destination and service port, TLS handshake, then application response. Compare an affected client with a working one. A failed ping does not prove a service is down; ICMP may be blocked. An open port does not prove the application works.

**Practice:** For a site you operate, record the DNS answer, HTTP status, certificate identity, and response time. Explain which layer each result tests.

## Packet path and protocol layers

An application sends data through an operating-system socket. TCP provides a reliable ordered byte stream; it does not preserve application message boundaries. UDP sends datagrams and leaves reliability, ordering, and congestion behavior to the application or a higher protocol. IP routes packets between networks, while local link technologies carry frames across one segment. DNS supplies names and other records; it is not a general guarantee that an application behind an address is healthy. TLS authenticates a peer according to its certificate and protects the connection's contents when configured and validated correctly (Eddy, 2022; Mockapetris, 1987).

At every layer, distinguish a successful handshake from a successful user task. A DNS answer can point to the wrong deployment. A TCP connection can open even when the application returns an error. A valid TLS certificate can protect a connection to a service that serves the wrong data. An HTTP 200 can contain a broken page. A useful health check exercises the path that matters to the user.

## Diagnose from the client outward

Start with the exact URL, time, client network, and error. Resolve the hostname using the client's resolver and record the returned address and TTL. Compare with a working client. Test whether the destination address and port are reachable, then inspect the TLS certificate name and validity. Finally request a known application endpoint and record status, response headers, and body behavior. On Windows, `Resolve-DnsName`, `Test-NetConnection`, and `curl.exe` are distinct tools; on Linux or macOS, `dig`, `nc`, and `curl` can serve similar diagnostic roles when installed. Interpret each result at its layer and do not run tests against systems you are not authorized to assess.

If only one client fails, investigate local DNS cache, proxy, firewall, VPN, clock, and certificate store. If all clients fail, inspect the service, load balancer, route, or upstream dependency. Packet captures can show retransmissions, resets, or missing replies at the capture point. A capture does not prove why another component behaved that way, so correlate it with server logs and configuration changes.

## Reliability and security

Networks fail partially. A request may reach the server while the response is lost, which complicates retries for state-changing operations. APIs should use idempotency keys or state checks where duplicate requests would be harmful. Segment networks and enforce access at resource boundaries; network location alone is not proof of user authority. NIST's zero-trust architecture describes authentication and authorization before access to a resource (Rose et al., 2020).

## DNS and transport example

Suppose a client connects to the wrong instance after a deployment. DNS may return an old address because of caching or a stale record, while the TLS certificate still validates for the hostname. Capture the resolver used, answer and TTL, destination IP, server identity, and response headers. Compare them with the deployment record. If DNS is correct but the application is stale, inspect load-balancer routing or backend versions. This shows why one successful layer test does not establish the next layer. For signed DNS answers, see [DNSSEC validation](../articles/dnssec-validation.md); DNSSEC authenticates DNS data under its trust chain but does not establish that the web application is healthy.

## Addressing and routes

An IP address identifies an interface within a routing context; it does not by itself identify a person or application. A private address can be reused in another network. A route chooses a next hop for a destination prefix, while a firewall policy decides whether traffic is permitted. Network address translation can change the address seen by a server. In a diagnosis, record both the client's intended destination and the address actually reached. Traceroute-style tools can suggest a path, but routers may suppress or rate-limit replies, so missing hops are not proof of a break.

For a service reached through a load balancer, test the hostname and each backend where authorized. A client may reach a healthy front end that routes to one unhealthy instance. Correlate access logs, backend health, and application version. If a request times out, distinguish connection setup, TLS negotiation, queueing, and application processing. This layered timing is more useful than a single “network slow” label.

## References

Eddy, W. (Ed.). (2022). *Transmission Control Protocol (TCP)* (RFC 9293). RFC Editor. https://www.rfc-editor.org/rfc/rfc9293.html

Mockapetris, P. (1987). *Domain names: Concepts and facilities* (RFC 1034). RFC Editor. https://www.rfc-editor.org/rfc/rfc1034.html

Rose, S., Borchert, O., Mitchell, S., & Connelly, S. (2020). *Zero trust architecture* (NIST SP 800-207). https://doi.org/10.6028/NIST.SP.800-207

[← Index](../README.md) · [Systems →](systems.md)
