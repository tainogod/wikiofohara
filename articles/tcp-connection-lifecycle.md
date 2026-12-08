# Follow TCP Connection States from Handshake Through Graceful Close

*Sequence numbers, acknowledgments, half-closes, resets, and TIME-WAIT explain what a socket trace can and cannot prove about application behavior.*

**By Wiki of Ohara Editorial · Published December 8, 2026, 12:16 a.m. PST**

![TCP connection proceeds through SYN SYN-ACK established data transfer and graceful or abortive close](../media/diagrams/tcp-connection-lifecycle-feature.svg)

*Figure 1. A successful handshake does not prove application success. Credit: Wiki of Ohara Editorial, original diagram. Provenance: RFC 9293 state machine abstraction; no packet capture.*

A TCP connection is a stateful byte-stream relationship between two endpoints identified by addresses and ports. It begins with synchronization, carries acknowledged data, and ends through a graceful close or an abort. The state machine matters because a packet capture showing a SYN, FIN, or RST does not by itself reveal the complete application cause. RFC 9293 consolidates the contemporary TCP specification and state transitions (Eddy, 2022).

A service can appear unreachable for reasons before, during, or after the handshake. A SYN without a reply may indicate filtering or a missing path; a reset may reflect a listener decision, a middlebox, or an abort. A successful handshake says only that the transport connection was established. It does not prove that TLS negotiation, authentication, or an application request succeeded.

This article walks through active and passive opens, data exchange, half-close, simultaneous conditions, and TIME-WAIT. A fictional client-server trace shows how to reason from packets without claiming a live capture. RFC 9293 was checked on December 8, 2026. No operating-system stack or packet trace was tested for this entry.

## Open a Connection with Sequence Synchronization

The passive endpoint enters LISTEN and waits for a connection request. An active opener sends SYN with an initial sequence number and enters SYN-SENT. The listener acknowledges that SYN and sends its own SYN, entering SYN-RECEIVED. The initiator acknowledges the peer’s SYN; both sides can then reach ESTABLISHED under the specified transition rules (Eddy, 2022).

Sequence numbers are not merely counters for packets. TCP numbers bytes in the stream, and a SYN consumes one sequence number. Acknowledgments indicate the next byte expected, allowing the sender to infer which data has been received. Initial sequence number selection and other protections reduce some risks from blind spoofing, but a trace must still be interpreted in its actual network context.

A capture at only one point can miss segments or show a different order than an endpoint saw. A retransmitted SYN may reflect loss of a response, not multiple independent connection attempts. Record capture location, timestamps, direction, and any offload features before drawing conclusions. A three-way handshake is the common case; RFC 9293 also describes less common simultaneous-open behavior.

## Exchange Bytes While Managing Flow and Loss

In ESTABLISHED state, either endpoint can send data within its allowed window. TCP acknowledges received bytes, retransmits when needed, and uses flow control so a receiver can advertise available buffer space. Congestion control is a separate sender-side concern governed by additional specifications. The application sees an ordered byte stream, not packet boundaries (Eddy, 2022).

For a fictional HTTPS request, the client may establish TCP, begin TLS, and then send application data. If TLS fails, TCP can still show an established connection followed by close. Therefore a network trace and an application log answer different questions. A packet containing bytes does not prove the server parsed or accepted a complete request.

Zero-window announcements, duplicate acknowledgments, and retransmissions can explain poor throughput, but they are not self-explanatory diagnoses. A receiver may deliberately slow the sender, or a capture point may lose packets. Correlate endpoint metrics, sequence gaps, and capture quality. Do not calculate a loss rate from a partial trace without accounting for offload, sampling, and observation position.

![First FIN creates a half-close before the other endpoint sends its FIN and active closer enters TIME-WAIT](../media/diagrams/tcp-connection-lifecycle-mechanism.svg)

*Figure 2. A FIN closes one sending direction before the connection is fully done. Credit: Wiki of Ohara Editorial, original diagram. Provenance: RFC 9293 close behavior; conceptual sequence.*

## Distinguish Half-Close from Full Termination

A graceful close uses FIN to signal that one side has no more bytes to send. The other side can acknowledge the FIN and continue sending its own data until it closes its direction. This half-close is why a connection can remain active after one FIN. A FIN consumes sequence space, and the peer’s acknowledgment confirms the transport-level receipt of that closing signal (Eddy, 2022).

Typical active-close states include FIN-WAIT-1 and FIN-WAIT-2 before the peer’s FIN arrives. The passive closer can enter CLOSE-WAIT after receiving the first FIN, then LAST-ACK after sending its own FIN. The exact path can differ if both sides close nearly together, producing CLOSING. Use the state diagram and observed packet order rather than forcing every trace into one four-packet story.

A socket stuck in CLOSE-WAIT suggests the local application has not completed its close after the peer’s FIN, but the trace alone cannot name the code path. FIN-WAIT-2 may persist while waiting for the peer’s close. Correlate socket state with process identity and application logs. Do not treat every long-lived state as a protocol defect without the service’s expected behavior.

## Interpret Resets and TIME-WAIT Carefully

RST aborts a connection and discards synchronized state rather than performing a graceful FIN exchange. It may be sent by an endpoint reacting to an unexpected segment, a closed port, or application abort; a middlebox can also generate a reset. The reset indicates a transport event, not necessarily the intent of a particular user or process. RFC 9293 specifies valid reset handling by state (Eddy, 2022).

The active closer commonly enters TIME-WAIT after acknowledging the peer’s FIN. This state helps prevent delayed segments from an earlier incarnation of the same endpoint pair from being confused with a new connection. Its duration is tied to the protocol’s maximum segment lifetime concept and implementation behavior. A large TIME-WAIT count can be normal under many short connections; investigate workload and port reuse before changing stack settings.

A reset after data transfer can mean that some data was not delivered to the application. RFC 9293 notes circumstances in which an implementation should reset when a close would otherwise conceal lost received data (Eddy, 2022). Do not assert that all prior application work was rolled back or committed based on a late RST. That conclusion requires application-level evidence.

![Troubleshooting correlates capture point sequence numbers endpoint socket state and application logs](../media/diagrams/tcp-connection-lifecycle-decision.svg)

*Figure 3. Packets and application logs answer different questions. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Original diagnostic workflow based on RFC 9293; no traffic measured.*

## Use the State Machine in Troubleshooting

Start with the four-tuple, capture point, and question being investigated. Find SYN and its response, then inspect sequence and acknowledgment progression. Mark the first application data, FINs, and resets. Compare the trace with endpoint socket state and logs. If a packet is missing, record it as unobserved rather than assume it never crossed the network.

A SYN sent repeatedly without SYN-ACK narrows the question to reachability, filtering, listener state, or packet loss. An immediate RST narrows it differently, but source authenticity and middlebox behavior still matter. An established TCP session followed by a TLS alert points above TCP. This layered reasoning is more useful than labeling every timeout a “TCP problem.”

The source review used RFC 9293 for state names, synchronization, close, reset, and TIME-WAIT behavior. This article did not capture traffic, inspect a host stack, or run socket commands. Its diagrams are explanatory rather than measured traces. Independent protocol review remains pending, especially before using a state transition as evidence in a production incident.

## What's Next?

Capture one controlled connection and annotate every observed transition against RFC 9293. Record the endpoint pair and observation point, then separate transport establishment, application exchange, and shutdown. Use endpoint state and logs to answer questions the packets alone cannot settle.

When troubleshooting a failure, identify the first stage that diverges from expectation. A missing SYN response, reset during data, and ordinary TIME-WAIT are different findings. Preserve the uncertainty of a partial capture instead of turning an absent packet into a definite cause.

## Related Articles

- [DNS resolution](dns-resolution.md) — distinct related scope.

- [TLS 1.3 handshake](tls-1-3-handshake.md) — distinct related scope.

- [Network packet capture](network-packet-capture.md) — distinct related scope.

## Sources and References

Eddy, W. (Ed.). (2022). *Transmission Control Protocol (TCP)* (RFC 9293). RFC Editor. https://www.rfc-editor.org/rfc/rfc9293

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
