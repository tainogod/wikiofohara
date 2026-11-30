# Memory forensics

> **Last updated:** 2026-11-30 08:09 UTC

> **Article status:** Researched draft · **Scope:** acquisition and interpretation of volatile system memory during incident response · **Sources checked:** 2026-11-30 · **Technical review:** pending

**Memory forensics** examines a system's volatile memory to investigate processes, network activity, credentials, code, and other state that may disappear when power is removed. It can reveal evidence that is absent from disk, but the act of collecting memory changes the system and may fail to capture all relevant state. A memory image is a time-bound observation, not a complete recording of what happened. Investigators must document acquisition, preserve the original image, and corroborate interpretations with other evidence (National Institute of Standards and Technology [NIST], 2006).

## Background and terminology

RAM holds operating-system and process state while a device runs. Some malware operates mainly in memory, and encryption keys or decrypted content may appear there during normal operation. The contents change rapidly as processes allocate and release pages. A physical-memory acquisition tool attempts to capture available RAM; a process dump captures a narrower address space; a virtual-machine snapshot may include memory if configured to do so. These are different artifacts with different coverage and privacy consequences. Swap, page files, and hibernation files can contain related data on disk but are not substitutes for a live memory capture.

Order of volatility matters in response. Powering off a device can destroy RAM evidence. Keeping it running may permit an adversary to continue activity or allow volatile state to change. The choice depends on containment urgency, system safety, legal authority, and expected evidentiary value. NIST's forensic guidance recommends planning collection and recording what was done; it does not imply that memory should always be acquired before every other action (NIST, 2006).

## Mechanism

A responder first identifies the host, its clock, running status, isolation state, and business role. They select an approved acquisition method appropriate to the operating system, hardware, and environment. The collector itself consumes memory and may load a driver or use privileged interfaces; that footprint should be documented. The output is written to a destination with sufficient capacity and controlled access, ideally away from the evidence host. Calculate a cryptographic digest after capture, record its algorithm and value, and use the digest to detect later accidental change. A digest proves consistency between copies of the acquired artifact; it does not prove that the capture included every byte of RAM or that the host was uncompromised.

Analysis reconstructs structures such as process lists, loaded modules, open handles, command lines, and network connections using knowledge of the operating-system version. Cross-check views because an artifact may be paged out, overwritten, intentionally hidden, or misparsed by a tool using the wrong profile or symbols. A suspicious process with an unusual parent or executable path is a lead, not a conclusion. Combine it with endpoint telemetry, event logs, file hashes, network records, and timeline data before attributing intent or impact.

```mermaid
flowchart TD
  A[Live host] --> B[Document state and collect]
  B --> C[Preserved memory image]
  C --> D[Hash and controlled copy]
  D --> E[Parse processes and artifacts]
  E --> F[Corroborate with other evidence]
```

*Figure 1. Memory-evidence workflow. Alt text: responders document a live host, collect a memory image, preserve and hash it, parse artifacts, then corroborate findings. Provenance: original diagram informed by NIST SP 800-86; legal and organization-specific steps are omitted.*

## Applications and worked example

In a hypothetical intrusion investigation, an endpoint reports a suspicious script interpreter but the process exits before disk triage. A prior authorized memory capture may contain its command line, loaded modules, or remnants of a network connection. The analyst can compare those artifacts with EDR alerts and proxy logs. If the memory image shows a connection to an unfamiliar address, that alone does not prove data theft. The connection may be unrelated, and the image may not show transferred bytes or their meaning. A network log, destination ownership, process context, and data-access records are needed to support an impact claim.

Memory can also help investigate credential exposure. A recovered secret may indicate that a process held it, but a forensic report should avoid reproducing the secret in a broad audience document. Validate whether the secret was active, where it could be used, and whether access logs show misuse. Rotate or revoke it under the incident plan. The image itself should be handled as sensitive data because it may contain personal information, private keys, documents, and authentication material unrelated to the incident.

## Failure modes, tradeoffs, and open questions

Acquisition tools can crash a fragile host, conflict with security software, or produce incomplete images. Cloud and managed platforms may not expose physical memory capture at all; hypervisor snapshots or provider telemetry may be the only available sources. A snapshot taken after containment may miss processes that ran earlier. Tool output can change with operating-system updates, and unsupported parsers can misidentify structures. Keep tool versions, symbols, and analysis commands with the case record so another analyst can assess the interpretation.

Chain of custody is more than a hash. Record the collector, time and time zone, machine identifier, command or interface used, output destination, transfers, access, and any transformations. Avoid analyzing the sole original copy. Restrict who can open the image and apply a retention rule compatible with investigation and legal needs. If the image was acquired remotely, distinguish transport integrity from acquisition completeness. An encrypted transfer protects movement but does not repair a truncated or corrupted capture.

Live response creates a tension between preservation and containment. Disconnecting a host may prevent further exfiltration but can sever a remote collection session. Leaving it connected may preserve more state but expose the environment. Make that choice under incident command with the affected system's risk in view. Memory analysis findings also have temporal limits: a clean image at one instant does not establish that no malicious process ran earlier or will run later.

## Operational verification

In a lab host, exercise the approved acquisition tool against a known benign workload and record image size, digest, tool output, system changes, and any failure. Use a second copy for analysis and verify that copied image hashes match. Check that the parser recognizes the OS build and can recover known processes, then demonstrate a corroborated finding against independent host logs. Test access controls and retention for the image. These are recommended checks; no host memory was acquired or parsed for this article.

## Related articles

- [Incident evidence preservation](incident-evidence-preservation.md)
- [Defensive operations](../security/defensive-operations.md)
- [Topic index](../reference/topic-index.md)

## References

National Institute of Standards and Technology. (2006). *Guide to integrating forensic techniques into incident response* (Special Publication 800-86). https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-86.pdf

## Editorial and verification record

NIST SP 800-86 was checked on 2026-11-30. The scenario and Figure 1 are original. No acquisition, parser run, or independent case review was performed. Repository checks address Markdown structure and links; specialist technical review remains pending.
