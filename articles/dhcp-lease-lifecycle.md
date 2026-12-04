# DHCPv4 Leases Move From Address Selection Through Renewal and Expiration

*Follow the client states, messages, and timers that govern IPv4 address use, then diagnose outages with packet and server evidence.*

**By Wiki of Ohara Editorial · Published 2026-11-29T12:09:42-08:00**

![DHCPv4 client states move from discovery to bound use, renewal at T1, rebinding at T2, and expiration](../media/diagrams/dhcp-lease-lifecycle-feature.svg)

*Figure 1. The principal DHCPv4 lease path, with error and reboot branches omitted for clarity. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original rendering of RFC 2131 state and timer descriptions, checked 2026-12-03; no packet capture was used.*

A DHCPv4 lease lets a client use an IPv4 address and related configuration for a bounded period. The client obtains an offer, requests an allocation, and receives an acknowledgment before using the assigned settings. It later tries to renew the lease, then to rebind through any suitable server if the original server does not respond. Expiration ends authorization to keep using the address.

A lease is not a permanent device identity. The same address can be reassigned after expiration, and a device can receive a different one after a network move. Troubleshooting therefore requires time-bound client and server evidence rather than an address alone. A working address also does not establish that the default router or DNS service supplied in options is reachable.

This article covers DHCP for IPv4 as specified in RFC 2131, with option numbers from RFC 2132. DHCPv6 has a separate specification and should not be inferred from these states or default timers. The eight-hour lease example below is calculated from RFC defaults, not observed on a live network. No DHCP server, relay, or client was exercised for this revision.

## Discover an Offer and Request One Address

A client without a usable lease typically sends DHCPDISCOVER to locate servers. One or more servers can return DHCPOFFER messages with an address and proposed configuration. The client chooses an offer and sends DHCPREQUEST to indicate the selection. The selected server replies with DHCPACK if it commits the allocation, after which the client enters BOUND and can use the parameters (Droms, 1997).

The familiar discover-offer-request-ack sequence is a useful shorthand, not the entire protocol. The client may retransmit messages, reject an unusable address, or return through initialization after a negative acknowledgment. A client with a remembered lease can use a reboot verification path instead of beginning with a fresh selection. Captures should be interpreted against the current client state rather than expected to show one perfect four-packet exchange.

A relay agent can forward client messages to a server on another subnet. This arrangement lets one service manage addresses for several networks, but it adds a path that can fail independently of the server. Identify the link, relay, server, transaction ID, and client identifier when correlating logs. A packet observed near the client may not be the same packet format the server sees after relay processing.

## Track Lease Time, T1, and T2 Separately

The lease duration sets the outside boundary for using the assigned address. T1 is the point at which a BOUND client begins RENEWING with the server that granted it the lease. T2 is the later point at which the client enters REBINDING and can ask another server to extend the allocation. RFC 2131 computes expiration from the client's DHCPREQUEST send time and the duration in the ACK; its defaults are 0.5 times the lease for T1 and 0.875 times the lease for T2 when the server does not supply values (Droms, 1997).

RFC 2132 defines the IPv4 address lease time option as code 51, renewal time as code 58, and rebinding time as code 59 (Alexander & Droms, 1997). Inspect the actual ACK before using defaults, since a server may specify different valid times. These timers are relative to the lease, so ordinary client-server wall-clock synchronization is not needed to count them. Logs still need time-zone and clock context when incidents are reconstructed.

For an illustrative eight-hour lease without explicit T1 or T2 values, the default renewal point is four hours and the default rebinding point is seven hours. The calculations are 0.5 × 8 = 4 and 0.875 × 8 = 7. They identify state-transition thresholds, not guaranteed moments when an ACK appears. Retransmission timing and network conditions can shift observed packets.

![An eight-hour illustrative lease marks T1 at four hours, T2 at seven hours, and expiry at eight hours](../media/diagrams/dhcp-lease-lifecycle-timers.svg)

*Figure 2. Default timer arithmetic for a hypothetical eight-hour lease with no explicit T1 or T2 options. Credit: Wiki of Ohara Editorial, original diagram. Provenance: calculation from RFC 2131 defaults, checked 2026-12-03; the figure is not a captured lease.*

## Renew, Rebind, or Stop Using the Address

At T1, the client in RENEWING sends DHCPREQUEST to the original server, normally by unicast. A DHCPACK extends or updates the lease and returns the client to BOUND. A client that receives a DHCPNAK cannot simply continue to treat its previous configuration as valid. RFC 2131 specifies state-dependent responses and retransmission behavior, so operators should consult the packet sequence rather than infer one cause from a missing ACK (Droms, 1997).

If no renewal succeeds before T2, the client enters REBINDING and broadcasts a DHCPREQUEST. This gives other authorized servers a chance to respond. Rebinding can help when the original server is unreachable, provided the other server can make a valid decision about the address. A successful ACK restores a bound lease; otherwise the client keeps trying only until the lease expires.

When the lease expires before an ACK, RFC 2131 requires the client to stop using that network address and return to initialization. The client may send DHCPRELEASE when voluntarily giving it up, but a powered-off device may disappear without doing so. The server can reclaim the lease according to its own state and policy later. This explains why a former lease entry is evidence of past allocation, not perpetual ownership.

## Diagnose Failures With State and Packet Evidence

Regular connectivity loss near a lease boundary is a clue, not a diagnosis. Compare the client state and lease options with packet capture, server logs, relay configuration, and link behavior. A renewal request may be absent because the client failed to send it, or an ACK may be lost on the return path. Different observations point to different owners of the next check.

Overlapping pools, an unauthorized DHCP server, exhausted addresses, or a misconfigured relay can produce conflicting or missing offers. A valid ACK may still include an unusable router or DNS option, leaving the client addressed but unable to reach its application. Distinguish address acquisition from subsequent connectivity tests. The server's allocation record and the client's applied configuration should agree before investigating higher layers.

Short leases reclaim addresses sooner and can increase renewal traffic and sensitivity to a server outage. Long leases reduce churn but can hold abandoned addresses longer. Choose a duration using pool size, mobility, and resilience requirements rather than a fixed universal number. Rehearse behavior during loss of one server or relay before claiming the design tolerates that failure.

![A diagnostic split distinguishes missing discover, missing offer, missing acknowledgment, and valid lease with failed services](../media/diagrams/dhcp-lease-lifecycle-diagnosis.svg)

*Figure 3. Observations that separate allocation failure from later connectivity failure. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial diagnostic model based on RFC 2131 and RFC 2132, checked 2026-12-03; no network was measured.*

## Verify a Lease in a Controlled Network

Capture a controlled client's traffic from acquisition through a forced renewal. Record message type, transaction ID, client and server identifiers, assigned address, and lease, T1, and T2 options. Compare the decoded options with server configuration and the client's displayed state. A present address alone proves neither which server supplied it nor whether rebinding works.

Test a server interruption only in a safe test network. Observe whether the client attempts unicast renewal, enters broadcast rebinding at the configured T2, and stops using an unextended address at expiration. Preserve the packet timestamps and the server log time zone. Do not generalize one client implementation's retransmission cadence to every platform.

These are proposed checks, not completed tests for this article. RFC 2131 and RFC 2132 were checked and the eight-hour arithmetic was verified directly; the diagrams are explanatory drawings. The repository's structural, link, metadata, and SVG checks do not substitute for a live network test. Independent protocol review remains pending.

## What's Next?

For an intermittent client, collect its actual ACK options and compute the expected renewal and rebinding windows. Place packet and server events on the same time axis, then identify where the expected exchange stops. Keep a record of which address belonged to which client during the relevant lease interval.

For a new DHCP deployment, test an unavailable server and a failed relay before relying on lease duration as a resilience mechanism. Confirm that router and DNS options work after the lease is granted. An explicit state trace turns “DHCP is down” into a smaller, testable network question.

## Related Articles

- [Networking](../it/networking.md)
- [DNSSEC validation](dnssec-validation.md)
- [Defensive operations](../security/defensive-operations.md)

## Sources and References

Alexander, S., & Droms, R. (1997). *DHCP options and BOOTP vendor extensions* (RFC 2132). RFC Editor. https://www.rfc-editor.org/rfc/rfc2132

Droms, R. (1997). *Dynamic Host Configuration Protocol* (RFC 2131). RFC Editor. https://www.rfc-editor.org/rfc/rfc2131

## About the Author

Wiki of Ohara Editorial prepared this article. No individual author, credential, or independent technical reviewer is attributed to this revision.
