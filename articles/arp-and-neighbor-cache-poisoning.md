# ARP and Neighbor Cache Poisoning Exploit Local Address Trust

*IPv4 ARP and IPv6 Neighbor Discovery bind network addresses to link-layer neighbors; false bindings can redirect or disrupt traffic on a local link.*

**By Wiki of Ohara Editorial · Published 2026-12-06T12:16:00-08:00**

![An endpoint accepts a false local address binding and sends traffic toward the wrong link-layer device](../media/diagrams/arp-neighbor-poisoning-feature.svg)

*Figure 1. A false address-to-link-layer binding changes where an endpoint sends frames. Credit: Wiki of Ohara Editorial, original diagram. Provenance: schematic based on RFC 826 and RFC 4861; it is not a recorded attack trace.*

ARP and neighbor cache poisoning are related attacks against local address resolution. IPv4 hosts use the Address Resolution Protocol to map a local IP address to an Ethernet address; IPv6 hosts use Neighbor Discovery messages and neighbor caches for comparable link-layer reachability (Plummer, 1982; Narten et al., 2007). An attacker who causes a host to accept a false mapping can misdirect or deny traffic. The mechanism is limited by local-link access and the network's forwarding and validation controls.

These attacks are often described as generic “man in the middle” techniques, but that phrase hides important conditions. A false mapping may cause traffic to reach the attacker, disappear, or take an unexpected route. Encryption can protect application content even when a local path is compromised, though metadata and availability may still be affected. A defensible analysis records the actual cache entry, switch path, and packet evidence rather than inferring interception from an alert alone.

This entry compares IPv4 ARP poisoning with IPv6 Neighbor Discovery cache manipulation and describes defensive checks. It does not provide packet-forging instructions or an exploit recipe. The RFCs and vendor controls were checked on 2026-12-06, but no network lab or product configuration was tested for this article. Where a control is vendor-specific, that scope is stated explicitly.

## Establish the Normal Address-Resolution Path

On a local IPv4 Ethernet segment, a host needs a destination MAC address before sending a frame to a peer or default gateway. ARP requests ask which interface owns a target IP address, and ARP replies carry a corresponding hardware address (Plummer, 1982). Hosts cache mappings to avoid repeated requests. The protocol's original exchange was not built around cryptographic authentication of every response.

IPv6 Neighbor Discovery uses ICMPv6 Neighbor Solicitation and Neighbor Advertisement messages among other functions. A neighbor cache tracks link-layer addresses and reachability state, and the protocol also supports router discovery and duplicate address detection (Narten et al., 2007). This broader role means a false local message can affect more than a simple address lookup. IPv4 ARP and IPv6 ND should be investigated separately because their packet types and controls differ.

The local link is the critical boundary. A remote Internet host cannot normally send an ARP reply directly to an endpoint's Ethernet segment. A compromised machine, rogue device, misconfigured bridge, or shared virtual network may have the needed local position. VLANs, switches, and virtual overlays define which messages can reach a victim. Confirm this topology before naming an attacker path.

## Explain How False Bindings Change Traffic

An IPv4 poisoning attempt tries to make the victim associate a trusted IP address, often its gateway, with an attacker-controlled MAC address. If accepted, subsequent frames for that IP take the wrong local path until the cache is repaired or replaced. The attacker's device may forward traffic onward or simply drop it. Address conflict detection and gratuitous ARP behavior add legitimate unsolicited traffic, so an unsolicited ARP message alone is not proof of malice (Cheshire, 2008).

An IPv6 attempt can similarly seek a false neighbor cache entry, but the ND protocol has different message validation and reachability behavior. An analyst should inspect the specific Neighbor Advertisement, source link-layer option, cache state transition, and router context under RFC 4861 (Narten et al., 2007). Secure Neighbor Discovery was standardized as one protection approach, though deployment and equipment support are separate questions (Arkko et al., 2005). Do not assume an IPv4 switch feature protects IPv6 ND.

Suppose a workstation suddenly maps the documented gateway IP to a new MAC. The event is suspicious if the gateway equipment did not change, neighboring hosts show inconsistent bindings, and switch records place the new MAC on an unexpected access port. It remains an investigation hypothesis until packet, cache, and asset evidence agree. A legitimate failover, virtual router, or maintenance event may also move a gateway address.

![A comparison table separates ARP replies from IPv6 Neighbor Advertisements and lists the cache and topology evidence needed](../media/diagrams/arp-neighbor-poisoning-comparison.svg)

*Figure 2. The two protocols expose different packet evidence for a similar false-binding outcome. Credit: Wiki of Ohara Editorial, original diagram. Provenance: RFC 826 and RFC 4861; examples are schematic.*

## Investigate with Cache, Packet, and Switch Evidence

Capture traffic at a point that can actually observe the suspect segment, and note whether a mirrored port or host interface was used. Record the time, interface, VLAN, relevant ARP or ICMPv6 messages, and the before-and-after neighbor table. A local capture may miss packets exchanged between other hosts on a switch. Correlate it with switch MAC tables and authenticated device inventory instead of trusting one viewpoint.

For IPv4, compare the sender protocol and hardware addresses in ARP traffic with the expected gateway and DHCP binding data. For IPv6, compare Neighbor Advertisements and router-related messages with the expected neighbor cache and router identity. Look for repeated changes, competing addresses, and whether traffic loss begins with a cache update. Preserve raw captures securely because they may contain user data or internal topology.

An investigation should also ask whether the application traffic was protected. A TLS session may reject a spoofed endpoint while still suffering connection resets or latency. Plaintext protocols may expose content if the false path forwards traffic. Do not report confirmed credential theft without evidence of actual disclosure. A cache-poisoning alert proves neither packet interception nor application compromise by itself.

## Deploy Controls with Their Assumptions Visible

Dynamic ARP Inspection is a switch feature that can check ARP packets against trusted IP-to-MAC bindings, often populated through DHCP snooping. Cisco documentation explains the trusted-port and binding-database dependencies (Cisco, n.d.). If static addresses are common or the database is incomplete, legitimate traffic can be blocked or malicious traffic accepted through an incorrectly trusted interface. Configure and test the control on the actual switch model and topology.

IPv6 defenses need their own plan. RFC 3971 defines Secure Neighbor Discovery, and RFC 9099 discusses operational IPv6 security considerations (Arkko et al., 2005; Vyncke et al., 2021). Router Advertisement filtering, neighbor validation, switch policies, and segmentation may be relevant depending on equipment. A control's name is not evidence that it validates the exact ND message involved. Test allowed and denied cases in a lab before production rollout.

Segmentation reduces the number of hosts sharing an address-resolution domain. Endpoint monitoring can flag unexpected gateway MAC changes, while network inventory helps distinguish failover from spoofing. TLS and other end-to-end authentication can constrain content compromise even if local forwarding is wrong. These layers protect different outcomes; none eliminates the need to understand local topology and response procedures.

![A defense map layers local-port validation, cache monitoring, segmentation, and end-to-end authentication around the affected link](../media/diagrams/arp-neighbor-poisoning-defenses.svg)

*Figure 3. Controls act at link, endpoint, and application layers. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of RFCs and Cisco's Dynamic ARP Inspection guidance; no control is represented as tested.*

## Respond and Restore a Trusted Mapping

First preserve the evidence needed to explain the state change: packet capture, cache entries, switch port and MAC tables, DHCP or address-management records, and change tickets. Then isolate the suspected local source using approved network procedures. Flushing a cache without identifying the source may restore traffic briefly while losing a useful timeline. Response should coordinate with operations if a legitimate gateway failover is in progress.

After containment, verify the intended gateway or neighbor MAC against authoritative device inventory and confirm that endpoints relearn a stable mapping. Monitor for recurrence across the affected segment. If traffic was redirected, review relevant authentication and application logs for evidence of tampering or disclosure. The impact statement should distinguish observed outage, confirmed interception, and mere exposure potential.

Record which validation controls were in place, their configuration, and why they did or did not catch the message. For a product feature, include the software version and test result. This article supplies a defensive framework only; it does not claim an actual incident, live packet test, or independent reviewer. The remaining gap is to apply and verify these checks in a specified network.

## What's Next?

Map the local address-resolution domain for a critical gateway and document its expected MAC, switch port, and failover behavior. Capture a clean baseline and compare it with endpoint neighbor tables. Verify whether both IPv4 and IPv6 controls are configured for the same segment.

Test a safe change or simulated mismatch in an isolated environment before relying on switch inspection rules. Keep raw evidence, expected behavior, and reviewer decisions together. Independent technical review of this entry remains pending.

## Related Articles

- [IPv6 neighbor discovery](ipv6-neighbor-discovery.md) — examine ND's normal states and messages.
- [Network packet capture](network-packet-capture.md) — collect and interpret packet evidence.
- [Network segmentation](network-segmentation.md) — reduce local broadcast-domain exposure.

## Sources and References

Arkko, J., Kempf, J., Zill, B., & Nikander, P. (2005). *SEcure Neighbor Discovery (SEND)* (RFC 3971). RFC Editor. https://www.rfc-editor.org/rfc/rfc3971

Cheshire, S. (2008). *IPv4 address conflict detection* (RFC 5227). RFC Editor. https://www.rfc-editor.org/rfc/rfc5227

Cisco. (n.d.). *Dynamic ARP Inspection*. Cisco IOS XE 17 configuration guide. https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/sec-crypto/fhs-sisf/fhs-and-sisf-configuration-guide/dynamic-arp-inspection.html

Narten, T., Nordmark, E., Simpson, W., & Soliman, H. (2007). *Neighbor Discovery for IP version 6 (IPv6)* (RFC 4861). RFC Editor. https://www.rfc-editor.org/rfc/rfc4861

Plummer, D. C. (1982). *An Ethernet address resolution protocol* (RFC 826). RFC Editor. https://www.rfc-editor.org/rfc/rfc826

Vyncke, É., Chittimaneni, K., Kaeo, M., & Rey, E. (2021). *Operational security considerations for IPv6 networks* (RFC 9099). RFC Editor. https://www.rfc-editor.org/rfc/rfc9099

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
