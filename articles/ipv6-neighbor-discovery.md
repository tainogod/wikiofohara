# IPv6 Neighbor Discovery Connects Routers, Addresses, and Link Layer Neighbors

*ICMPv6 messages let hosts find routers and resolve nearby addresses, while cache state and unauthenticated links create operational and security limits.*

**By Wiki of Ohara Editorial · Published 2026-12-06T00:29:45-08:00**

![IPv6 host uses router solicitation and advertisement for on-link information, then neighbor solicitation and advertisement for a local peer](../media/diagrams/ipv6-neighbor-discovery-feature.svg)

*Figure 1. Router discovery and neighbor resolution are related but distinct exchanges. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original schematic based on RFC 4861; addresses and participants are illustrative.*

IPv6 Neighbor Discovery, or ND, is a set of ICMPv6 procedures that helps a node learn about routers, on-link prefixes, and neighboring nodes. It also supports address resolution, reachability detection, redirect handling, and the messages used during Duplicate Address Detection (Narten et al., 2007). These functions replace several separate IPv4-era assumptions, but ND is not a simple rename of ARP.

The scope here is one link and the devices attached to it. A host can discover a router and resolve a neighbor's link-layer address without a central directory, yet it still needs valid local configuration and a trustworthy link. Router Advertisements influence prefix and default-router choices; Neighbor Advertisements affect address-resolution state. A capture at the wrong point may miss the multicast exchange and yield an incomplete explanation.

This entry distinguishes RFC-defined behavior from proposed operational checks. No IPv6 network, router, or client was configured or tested for this article. The diagrams show message roles and cache decisions, not measured timing or a claim that every operating system follows one display format.

## Discover Routers and On-Link Information

A host may send a Router Solicitation to ask routers for an advertisement rather than waiting for a periodic one. A Router Advertisement can convey default-router lifetime, prefix information, and other link parameters defined by the protocol (Narten et al., 2007). This gives a host information for route and address decisions, but the message is scoped to the local link. A router's mere presence does not prove the upstream network or DNS service works.

Prefix information helps determine whether a destination is on-link and can support stateless address autoconfiguration under RFC 4862 (Thomson et al., 2007). The on-link and autonomous-address flags have different meanings. A network operator should not infer a global address from a prefix option without checking how the host processed that option. DHCPv6 and manually configured parameters can coexist with Router Advertisements; the local deployment policy determines their roles.

Router lifetime and preference can change which default path a host uses. If multiple routers advertise, a host maintains candidate router state and reacts to lifetimes and reachability. Troubleshooting should compare advertisements with the host's actual routing table and interface state. A packet trace can show what arrived at the sensor; it cannot alone prove which router the host selected without observing host state.

## Resolve Neighbors and Track Reachability

When a node needs a link-layer address for an on-link IPv6 target, it can send a Neighbor Solicitation, commonly to the target's solicited-node multicast address. A node owning the target can answer with a Neighbor Advertisement containing information that updates neighbor state (Narten et al., 2007). The process is local to the link. An off-link destination is normally sent toward a router, so the host resolves that router as a neighbor rather than the remote endpoint.

Neighbor caches hold more than a static IPv6-to-MAC mapping. RFC 4861 defines reachability states and probes that help a node decide whether a cached next hop still works. A stale cache entry may be usable while confirmation is sought; transitions depend on traffic and timers. A troubleshooting snapshot should include the cache state, not just the address. Different operating systems may present these states differently.

Neighbor Unreachability Detection asks whether the path to a neighbor still works. It can use upper-layer confirmation or probe messages rather than assuming a received advertisement guarantees future reachability (Narten et al., 2007). Packet loss, sleeping devices, and failover can complicate the picture. Correlate solicitations and advertisements with routing, link status, and application errors before declaring a peer down.

![Message matrix separates router solicitation, router advertisement, neighbor solicitation, and neighbor advertisement](../media/diagrams/ipv6-neighbor-discovery-messages.svg)

*Figure 2. Four core messages answer different local-link questions. Credit: Wiki of Ohara Editorial, original diagram. Provenance: condensed from RFC 4861; optional fields and timing rules are omitted.*

## Check Address Uniqueness and Redirects

Duplicate Address Detection uses Neighbor Solicitation while an address is tentative to detect another node already using that address. RFC 4862 describes this as part of stateless autoconfiguration and applies it to unicast addresses under its stated exceptions (Thomson et al., 2007). A detected duplicate should block ordinary use of that address and trigger investigation. DAD does not prove that a device will never later conflict with another node.

Router Redirect messages can tell a host about a better first hop for a destination in permitted circumstances (Narten et al., 2007). They should not be treated as arbitrary route instructions from any node. A defender should check whether the observed sender is the current first-hop router and whether the redirect matches the route context. Unexpected redirects may indicate misconfiguration or malicious interference and merit corroboration.

The difference between address conflict and path failure matters. DAD concerns ownership of a candidate address before normal use; reachability detection concerns an existing next-hop relationship. A host with a valid address can still fail to reach a router. A host that reaches a router can still have a duplicate address on another interface. Keep the symptom tied to the specific ND procedure being investigated.

## Evaluate Local-Link Security and Evidence

Base Neighbor Discovery assumes a level of trust on the local link and is susceptible to forged or misleading messages if an attacker can inject traffic there. Rogue Router Advertisements can change default-route or prefix information, and forged Neighbor Advertisements can misdirect local traffic. RFC 4861 discusses these security considerations (Narten et al., 2007). The defensive response depends on switching features, host policy, segmentation, and monitoring available in the actual environment.

Do not treat multicast visibility as guaranteed. A sensor on a host sees its own view, while a mirror port may need correct VLAN and direction configuration to include the exchange. Wireless isolation and virtual switching can change what is observable. Record the capture point, filter, time base, and host cache state. A missing Neighbor Advertisement in one trace can mean the response did not reach that sensor, not necessarily that no device sent it.

Validate source addresses, hop limits, message type, and link context against RFC requirements when analyzing a suspicious packet. Then compare the host's router and neighbor state and switch telemetry. One packet rarely proves a sustained redirect or poisoning outcome. If an actual incident is suspected, preserve raw captures and configuration before changing the network, and distinguish observed packets from inferred impact.

![Defensive triage checks router source, prefix, neighbor-cache change, and independent host state](../media/diagrams/ipv6-neighbor-discovery-triage.svg)

*Figure 3. A proposed triage path separates suspicious messages from confirmed host impact. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial interpretation of RFC 4861 security considerations; no attack was reproduced.*

## Troubleshoot an Exchange Step by Step

Begin with interface and link status, the host's IPv6 addresses, and the route table. If the symptom is no default route, examine Router Advertisements and their lifetimes. If the route exists but an on-link target fails, inspect Neighbor Solicitation, Advertisement, and cache state. If an address will not become usable, investigate DAD and any conflicting response. This sequence avoids treating every IPv6 failure as one generic ND problem.

Use an authorized short capture at the affected host and, if necessary, a second vantage point. Preserve timestamps and filters, then match each message to the relevant RFC-defined exchange. Check whether a router advertised the intended prefix and whether the host accepted it. Compare the capture with the host state after the exchange; packet presence and accepted configuration are distinct observations.

Document the tested interface, OS version, router configuration, and exact result. No such test was run for this entry, so the steps above are an operational checklist rather than measured behavior. An independent protocol review remains pending. A future revision should record platform-specific commands only after they have been checked on the named versions.

## What's Next?

Pick one IPv6 connectivity symptom and identify which ND question it raises: router discovery, on-link decision, neighbor resolution, reachability, or address uniqueness. Capture only the relevant authorized link traffic, then compare it with the host's routing and neighbor state. Keep the vantage point and time uncertainty in the record.

If the messages look suspicious, corroborate their sender and actual host effect before declaring an attack. Maintain local-link controls and monitoring appropriate to the switching and wireless environment. Neighbor Discovery supplies necessary local information, but its messages are not a substitute for independently verified network trust.

## Related Articles

- [Network packet capture](network-packet-capture.md) — document what a sensor actually observed.
- [Network segmentation](network-segmentation.md) — constrain local-link and routed reachability.
- [NTP and secure time](ntp-and-secure-time.md) — align packet and host timelines.

## Sources and References

Narten, T., Nordmark, E., Simpson, W., & Soliman, H. (2007). *Neighbor discovery for IP version 6 (IPv6)* (RFC 4861). RFC Editor. https://www.rfc-editor.org/rfc/rfc4861

Thomson, S., Narten, T., & Jinmei, T. (2007). *IPv6 stateless address autoconfiguration* (RFC 4862). RFC Editor. https://www.rfc-editor.org/rfc/rfc4862

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
