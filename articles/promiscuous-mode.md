# Promiscuous Mode Changes Interface Filtering, Not Network Forwarding

*A capture interface can accept more frames delivered to its port, but switched topology, radio mode, drivers, and offload still constrain visibility.*

**By Wiki of Ohara Editorial · Published 2026-12-06T12:16:00-08:00**

![A switch forwards host traffic to the intended port while a promiscuous capture interface sees only frames delivered to its own port](../media/diagrams/promiscuous-mode-feature.svg)

*Figure 1. Interface receive mode does not make a switch mirror unrelated unicast traffic. Credit: Wiki of Ohara Editorial, original diagram. Provenance: schematic based on Wireshark's Ethernet capture guidance; no physical capture was performed.*

Promiscuous mode tells a network interface to deliver frames to the capture stack that it would normally filter because they are not addressed to its own MAC. It is a receive behavior of the interface and driver, not a command to the surrounding network to forward every conversation to that port. On a switched Ethernet network, a host may therefore see little additional unicast traffic unless a switch mirror, tap, hub, or topology choice delivers it (Wireshark, n.d.-a). This distinction is central to packet-capture planning and incident evidence.

The term is often used loosely to mean “see everything.” That creates false confidence when an analyst searches a host capture for traffic between two other machines. An empty capture may reflect the switch path, a wrong interface, a filter, permission limits, driver behavior, or offload, rather than absence of the event. The capture plan must identify where packets travel and what the chosen sensor can actually receive.

This entry explains the mechanism, how it differs from wireless monitor mode, and how to validate an observation. It does not describe unauthorized interception. Wireshark's official capture documentation and FAQ were checked on 2026-12-06; no adapter, driver, or switch was tested for this article. Any example result is illustrative unless a local test is separately recorded.

## Locate Filtering in the Packet Path

An Ethernet switch learns MAC addresses and generally forwards unicast frames toward the port where the destination resides. It also handles broadcast, multicast, unknown unicast, and configured mirroring according to its design. A host interface ordinarily accepts frames for its own address plus relevant broadcast and multicast traffic. Promiscuous mode relaxes the host-side destination filter for frames that actually arrive at the interface (Wireshark, n.d.-a).

This creates two distinct gates: forwarding by the network and acceptance by the capture interface. Opening the second gate does not open the first. If a switch never sends another host's unicast frame to the analyst's port, promiscuous mode cannot recover that frame. Conversely, a mirror port may deliver such frames, but capture software and adapter settings must still accept and store them correctly.

Operating-system capture APIs, virtual switches, and containers add further gates. A virtual machine may see only traffic delivered to its virtual NIC; a host bridge or hypervisor may apply separate filtering. A container can have a different network namespace or virtual interface from the physical port. Document the exact interface and topology rather than assuming the mode's label has the same effect everywhere.

## Compare Ethernet Capture with Wireless Monitor Mode

Wireshark exposes a promiscuous-mode option in its capture settings and a separate monitor-mode option for supported 802.11 interfaces (Wireshark, n.d.-b). Wireless monitor mode concerns radio frames and channel visibility rather than simply receiving Ethernet frames for other MAC addresses. Adapter, driver, operating system, channel, and regulatory settings determine what is available. A normal Wi-Fi connection capture may show only the host's decoded traffic even when a checkbox suggests a broad capture.

For wired investigation, a span or mirror port can copy selected source traffic to a sensor. A network tap is another way to expose a link. Both require an explicit topology decision and can have capacity or direction limits. On a busy link, a mirror destination can drop packets when oversubscribed; a tap may need appropriate speed and media support. Neither mechanism can be inferred from the sensor being in promiscuous mode.

Wireshark's FAQ notes that it usually requests promiscuous mode by default, while TShark can suppress it with `-p` (Wireshark, n.d.-c). That is a request to the capture stack, not proof that the adapter accepted the mode or that third-party traffic reached it. The analyst should record the option, interface, OS, driver, and capture point. If wireless monitor mode is used, record the channel and radio settings as well.

![A two-gate diagram separates switch delivery from interface acceptance and marks wireless monitor mode as a different path](../media/diagrams/promiscuous-mode-gates.svg)

*Figure 2. Packet visibility requires both delivery and capture acceptance. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Wireshark Ethernet capture and user-guide descriptions; paths are schematic.*

## Design a Capture That Answers the Question

Begin with a narrow question: which two endpoints, protocol, direction, and time window matter? Trace the expected packet path through switches, VLANs, virtual networks, and routers. Choose a capture point that is on that path or receives a verified mirror. Then select the interface and capture filter. This order prevents a broad but misplaced capture from consuming time and producing misleading silence.

For an illustrative incident, suppose a server and gateway exchange packets on a different switch port from the analyst's laptop. Turning on promiscuous mode on the laptop cannot make the server-to-gateway unicast stream appear. A mirror of the server port or a sensor on the gateway path could expose it, subject to switch configuration and capture capacity. A control packet or broadcast seen on the laptop does not prove that the entire flow is visible.

Validate the capture point with known benign traffic before relying on the absence of suspect packets. Generate an approved test exchange between the endpoints and confirm both directions appear with expected addresses and timestamps. Check for packet loss, link speed mismatch, and offload artifacts. If the test fails, fix visibility before drawing a conclusion about the incident. No such validation was performed for this article.

## Interpret Missing and Distorted Packets Carefully

Capture software can apply a capture filter before writing packets or a display filter afterward. A restrictive capture filter can permanently omit relevant packets, while a display filter can merely hide them from view. Record both and preserve the raw file where lawful and appropriate. A missing frame in a filtered view is not evidence that the network never carried it.

Checksum offload, segmentation offload, and virtualized networking can make packets captured on a host look different from frames on the wire. Wireshark's FAQ explains that locally captured outgoing packets can appear to have an incomplete checksum because the NIC fills it later (Wireshark, n.d.-c). Do not report a network corruption incident from that artifact alone. Compare with a wire-side observation or adjust the interpretation using the interface's offload configuration.

Promiscuous mode may also expose traffic the operator did not intend to collect if a shared segment or mirror delivers it. Scope the capture to an authorized investigation, minimize retention, and secure the file. Packet captures can include credentials, personal data, session identifiers, and internal topology. The ethical and legal authority to collect is separate from the technical ability of the adapter.

![A capture review checks topology, interface state, filter, packet loss, and offload before interpreting an absent flow](../media/diagrams/promiscuous-mode-review.svg)

*Figure 3. An absent packet needs a visibility check before an incident conclusion. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of Wireshark capture guidance; no packet-loss measurement is shown.*

## Record Evidence and Repeatability

A useful capture record names the physical or virtual interface, switch port or mirror source, VLAN, direction, capture mode, filters, clock source, file hash, and start and end time. Note adapter and driver versions when hardware behavior matters. Record dropped-packet indicators and whether a known test flow was visible. These facts allow another analyst to assess what the file could and could not show.

When comparing host and network captures, align clocks and account for different vantage points. A host capture may see a packet before NIC processing; a tap sees traffic on the link; a firewall log sees a policy decision. The observations need not be identical to be useful. Explain the differences instead of forcing them into a single packet count without checking loss and offload.

Finally, distinguish a verified capability from an unchecked setting. Enabling the option in a GUI is a configuration action. Seeing known third-party traffic at the intended capture point is evidence of actual visibility. This article has source review but no local capture test or independent reviewer; its proposed checks should be executed on the relevant hardware before relying on them.

## What's Next?

Draw the path of one flow you need to observe and mark the sensor's exact port. Confirm whether the switch or virtual network delivers the packets there, then test a known benign flow with the selected interface and filters. Keep the raw capture and its configuration record.

Use the result to document the sensor's visibility limits and adjust mirror or tap placement if needed. Revalidate after a topology or driver change. Independent technical review of this researched draft remains pending.

## Related Articles

- [Network packet capture](network-packet-capture.md) — plan acquisition and preserve evidence.
- [Network segmentation](network-segmentation.md) — understand how topology changes visibility.
- [IPv6 neighbor discovery](ipv6-neighbor-discovery.md) — interpret one class of local control traffic.

## Sources and References

Wireshark. (n.d.-a). *CaptureSetup/Ethernet*. Wireshark Wiki. https://wiki.wireshark.org/CaptureSetup/Ethernet

Wireshark. (n.d.-b). *The “Capture Options” dialog box*. Wireshark User's Guide. https://www.wireshark.org/docs/wsug_html_chunked/ChCapCaptureOptions.html

Wireshark. (n.d.-c). *Frequently asked questions*. https://www.wireshark.org/download/docs/faq

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
