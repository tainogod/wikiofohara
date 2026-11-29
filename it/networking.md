# Networking

> **Last updated:** 2026-11-29 08:23 UTC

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

[← Index](../README.md) · [Systems →](systems.md)
