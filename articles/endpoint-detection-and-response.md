# Endpoint detection and response

> **Last updated:** 2026-11-30 20:02 UTC

> **Article status:** Researched draft · **Scope:** endpoint telemetry, detection, investigation, and response actions · **Sources checked:** 2026-11-30 · **Technical review:** pending

**Endpoint detection and response (EDR)** collects selected activity from computers and servers, analyzes it for suspicious behavior, and gives responders tools to investigate and contain incidents. Common observations include processes, files, network connections, sign-ins, and operating-system changes. An EDR alert is a lead for investigation, not proof of compromise; a quiet console is not proof of safety. The sensor, its collection rules, retention, connectivity, and attacker access all shape what an analyst can see (Microsoft, n.d.; National Institute of Standards and Technology [NIST], 2025).

## Background and terminology

An endpoint is a device or workload where software runs. EDR differs from traditional signature-only antivirus by correlating behavioral telemetry over time and supporting response actions such as isolating a device or quarantining a file, although exact capabilities vary by product and license. It also differs from a general audit log: a sensor may sample, aggregate, or throttle high-volume events. Microsoft's Defender for Endpoint documentation explicitly says its detection capability is not intended to record every endpoint operation. A missing event therefore cannot by itself establish that an action did not occur (Microsoft, n.d.).

Detection rules may come from a vendor, an organization's own analysts, or threat intelligence. Alerts can be grouped into incidents to show related activity. An analyst still needs asset context, user activity, change windows, and independent records to decide whether behavior is malicious. A build server spawning a compiler is routine; a document reader spawning a script interpreter may be unusual, but neither pattern is universally conclusive.

## Mechanism

The endpoint sensor observes supported activity and sends telemetry to an analysis service. That service applies detections and may correlate events across hosts and identities. Analysts inspect a timeline, process tree, file metadata, network destinations, and related alerts. They form a hypothesis, search for supporting or conflicting evidence, and scope the activity across other endpoints. The quality of this work depends on sensor health and consistent timestamps as much as on a detection rule.

Response actions can include collecting a file or live-response artifact, stopping a process, quarantining a file, isolating a host from ordinary network traffic, and changing indicators or policies. These actions have operational consequences. Isolating a production server can interrupt service; deleting a suspicious binary can destroy evidence or break a legitimate application. Incident command should match the action to the risk and preserve enough records for later review. NIST's current incident-response guidance treats detection, response, and recovery as coordinated risk-management activities (NIST, 2025).

```mermaid
flowchart TD
  A[Endpoint sensor] --> B[Selected telemetry]
  B --> C[Detection and correlation]
  C --> D[Analyst investigation]
  D --> E[Containment decision]
  E --> F[Recovery and lessons]
```

*Figure 1. EDR investigation path. Alt text: an endpoint sensor sends selected telemetry for detection, an analyst investigates, and the team chooses containment and recovery. Provenance: original diagram informed by Microsoft EDR capabilities and NIST SP 800-61 Revision 3; vendor-specific processing is simplified.*

## Applications and worked example

Imagine a hypothetical alert that a laptop's office application launched a script interpreter which then contacted an unfamiliar domain. The analyst checks the process lineage, command-line visibility, downloaded files, user timing, and other hosts with the same destination. They inspect proxy and DNS logs to corroborate the connection and determine whether data was transferred. If the device is still communicating with a suspicious host, isolation may be justified, but the responder should record the decision and coordinate with the user and service owner. This example is illustrative, not a report of an actual attack.

Suppose the EDR timeline lacks a file-write event. That absence could mean no write occurred, but it could also reflect sensor coverage, throttling, event loss, or a write outside the monitored path. Investigators should compare filesystem evidence and other logs before saying the payload was never saved. If a responder quarantines a file, retain its hash and relevant metadata and check whether the product preserves a recoverable copy. A console status of “remediated” is one piece of evidence, not a complete incident closure.

## Failure modes, tradeoffs, and open questions

An attacker with sufficient privilege may tamper with the sensor, disable a service, or move to an unmonitored platform. Network outages can delay telemetry, and cloud workloads can disappear before collection. Coverage reports should identify unmanaged devices, unsupported operating systems, stale agents, and policy drift. Detection engineering also needs false-positive management: an alert that fires constantly may be ignored, while a very narrow rule may miss variations of the same behavior.

EDR retention and privacy require deliberate choices. Detailed process and file telemetry can expose document names, command arguments, and user activity. Limit access to analysts with a need to investigate, document retention, and avoid exporting broad datasets into uncontrolled tools. Response permissions should be separated from ordinary viewing where possible. A compromised analyst account able to isolate every server can cause a wide outage.

Product claims about coverage should be tested against the organization's actual estate. A test may show that a simple known behavior is detected, yet sophisticated activity can still evade the sensor. Pair EDR with patching, identity controls, network records, backups, and human response practice. Detection latency, telemetry completeness, and response time are measurable operational properties, not labels supplied by a vendor brochure.

## Operational verification

In an authorized test environment, run a benign activity with known process, file, and network events. Check which events appear, their delay, and whether the sensor reports healthy status. Exercise a controlled alert and confirm that analysts can scope it and that an isolation action works without blocking required management channels. Test recovery from isolation and record exactly what the product did. No endpoint sensor or response action was operated for this article; these are proposed checks.

## Related articles

- [Incident evidence preservation](incident-evidence-preservation.md)
- [Memory forensics](memory-forensics.md)
- [Defensive operations](../security/defensive-operations.md)
- [Topic index](../reference/topic-index.md)

## References

Microsoft. (n.d.). *Overview of endpoint detection and response capabilities*. Microsoft Learn. https://learn.microsoft.com/en-us/defender-endpoint/overview-endpoint-detection-response

National Institute of Standards and Technology. (2025). *Incident response recommendations and considerations for cybersecurity risk management: A CSF 2.0 community profile* (Special Publication 800-61, Revision 3). https://csrc.nist.gov/pubs/sp/800/61/r3/final

## Editorial and verification record

Microsoft's EDR documentation and NIST SP 800-61 Revision 3 were checked on 2026-11-30. Figure 1 and the laptop scenario are original. No sensor, telemetry dataset, or response console was tested. Automated repository checks cover page structure and links; independent detection-engineering review is pending.
