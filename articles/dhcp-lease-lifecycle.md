# DHCPv4 lease lifecycle

> **Last updated:** 2026-11-29 20:04 UTC

> **Article status:** Researched draft · **Scope:** address allocation, renewal, rebinding, and expiration in DHCPv4 · **Sources checked:** 2026-11-29 · **Technical review:** pending

The **DHCPv4 lease lifecycle** is the sequence by which a client obtains an IPv4 address and other network configuration for a limited time, then renews, rebinds, or releases that allocation. A lease is a time-bounded authorization to use an address, not a permanent identity for a device. This article covers the DHCPv4 state and message sequence in RFC 2131; DHCPv6 has a related but separate protocol and lifetime model (Droms, 1997).

## Background and terminology

A DHCP server manages a pool or other policy for address allocation. A client can start without a usable address and broadcast to discover servers. A **relay agent** may forward messages across a router so the server can serve another subnet. The familiar four-message acquisition shorthand is DISCOVER, OFFER, REQUEST, ACK, but the actual protocol also includes renewal, negative acknowledgment, decline, release, and information-only paths. Options can carry a router, DNS servers, and lease time; those are configuration values, not guarantees that the named services are reachable (Droms, 1997).

The client tracks a lease expiration and two earlier timers, **T1** and **T2**. T1 triggers renewal with the server that granted the address. T2 triggers rebinding, in which the client can seek an extension from another available server. RFC 2131 gives defaults of half the lease duration for T1 and 0.875 of the duration for T2 when the server does not specify them. These are relative durations; the client does not need to synchronize its clock with the server to use them (Droms, 1997).

## Mechanism

In the initial state, the client sends DHCPDISCOVER and can receive one or more DHCPOFFER messages. It selects an offer and sends DHCPREQUEST to announce its selection. The selected server replies with DHCPACK if the allocation stands, and the client enters BOUND after applying the configuration. A DHCPNAK instead rejects the proposed address and sends the client back toward initialization. This flow is subject to retransmission and state-specific rules, so a capture may not always show exactly one of each message (Droms, 1997).

At T1, the bound client sends a unicast DHCPREQUEST to the original server. A DHCPACK extends the lease and returns it to BOUND. If that does not succeed by T2, the client broadcasts a DHCPREQUEST in REBINDING so another server can respond. If the lease expires without an ACK, the client must stop using that address and seek a new configuration. A client can also send DHCPRELEASE when it voluntarily gives up the address, although a device that disappears without sending RELEASE simply leaves the server to reclaim the lease later (Droms, 1997).

```mermaid
stateDiagram-v2
  [*] --> SELECTING: DISCOVER
  SELECTING --> REQUESTING: OFFER and REQUEST
  REQUESTING --> BOUND: ACK
  BOUND --> RENEWING: T1
  RENEWING --> BOUND: ACK
  RENEWING --> REBINDING: T2
  REBINDING --> BOUND: ACK
  REBINDING --> SELECTING: lease expires
```

*Figure 1. Simplified DHCPv4 lease states. Alt text: a client selects an offer, becomes bound, attempts renewal at T1, rebinding at T2, and returns to selection if the lease expires. Provenance: original diagram derived from RFC 2131; error and reboot states are omitted.*

## Applications and worked example

Consider an illustrative eight-hour lease with no explicit T1 or T2 option. Using the RFC defaults, renewal begins around four hours and rebinding around seven hours after the lease begins. If the original server is temporarily unavailable at hour four but another authorized server responds at hour seven, the client may keep the address after a successful ACK. If no server responds before hour eight, the client cannot assume the address remains valid. The arithmetic is 0.5 × 8 = 4 and 0.875 × 8 = 7; actual timer behavior can include randomization and server-supplied values (Droms, 1997).

When troubleshooting a client that loses connectivity at regular intervals, correlate packet capture, client lease state, server logs, relay configuration, and actual lease timers. A missing DHCPACK may indicate packet loss, relay failure, server policy, address conflict, or an unreachable server. An address seen in a packet capture should not automatically be attributed to the same device days later, because leases can be reassigned.

## Failure modes, tradeoffs, and open questions

Overlapping pools, unauthorized DHCP servers, incorrect relay configuration, and exhausted address ranges can produce confusing or conflicting configuration. A DHCPACK can give a valid address with an unusable default gateway or DNS server, so address assignment alone does not prove connectivity. Client identifiers and MAC addresses can aid correlation, but both can change or be spoofed; durable asset identity needs more than a lease log.

Short leases reclaim addresses quickly but increase renewal traffic and sensitivity to outages. Long leases reduce churn but keep abandoned addresses allocated longer. Administrators should choose duration using pool size, mobility, and server resilience, then test the behavior when one server or relay is unavailable.

## Operational verification

In a controlled test network, capture a client's DHCP traffic from acquisition through a forced renewal and inspect the message type, transaction ID, server identifier, address, and lease-time options. Compare the observed T1 and T2 options with the server configuration. Do not assume the defaults if the server supplied explicit values. Review server logs to map the lease to a client identifier and time interval, preserving the log's time zone. A test that simply runs an operating-system address display command proves only the client's present configuration; it does not demonstrate how the lease was granted or whether rebinding works. These steps are a proposed test plan and were not executed for this article.

## Related articles

- [Networking](../it/networking.md)
- [DNSSEC validation](dnssec-validation.md)
- [Topic index](../reference/topic-index.md)

## References

Droms, R. (1997). *Dynamic Host Configuration Protocol* (RFC 2131). RFC Editor. https://www.rfc-editor.org/rfc/rfc2131

## Editorial and verification record

RFC 2131 was checked on 2026-11-29. The eight-hour example was calculated directly from the RFC defaults. The diagram is original. No live packet capture or DHCP server test was performed. Markdown and internal links were checked automatically; independent technical review is pending.
