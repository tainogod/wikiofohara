# Disk forensics

> **Last updated:** 2026-12-01 08:05 UTC

> **Article status:** Researched draft · **Scope:** acquisition and interpretation of storage artifacts during incident response · **Sources checked:** 2026-12-01 · **Technical review:** pending

**Disk forensics** examines stored data and filesystem metadata to investigate an event, recover context, and preserve evidence. It can reveal files, timestamps, logs, deleted-file remnants, browser data, and application state, depending on the device and acquisition method. A disk image records accessible storage at a particular time; it does not reconstruct every past action. Investigators should preserve the original evidence, document acquisition, verify copies with cryptographic hashes, and corroborate interpretations with other sources (National Institute of Standards and Technology [NIST], 2006).

## Background and terminology

A physical image attempts to copy storage sectors, including areas outside active filesystems where accessible. A logical acquisition collects selected files through a filesystem interface. A cloud volume snapshot is a provider-level point-in-time representation with its own consistency and access properties. These methods cover different evidence. A logical copy may omit deleted space, while a raw image of an encrypted volume may be unreadable without keys. Solid-state drives, thin provisioning, and background garbage collection can limit recovery of deleted material; absence of a deleted file is not proof it never existed.

Chain of custody records who handled an artifact, when, why, and how it moved. A hash helps show whether a copy matches the captured bytes, but it cannot prove that the source was unaltered before acquisition or that the tool captured every inaccessible sector. Time zone, clock accuracy, and filesystem timestamp semantics matter when building a timeline. NIST's forensic guidance treats acquisition, examination, analysis, and reporting as distinct steps (NIST, 2006).

## Mechanism

First identify the device, storage layout, power state, encryption status, and incident objective. Decide whether a live acquisition is necessary to preserve decryption access or whether powering down and imaging through a controlled interface is safer. Document that choice and the expected changes caused by the collection method. Use an approved imaging tool or provider snapshot mechanism, record tool version and settings, and capture errors or unreadable sectors. A hardware or software write blocker may help prevent modifications in suitable workflows, but its correct operation should be tested rather than assumed.

After acquisition, calculate a cryptographic digest of the image and verify copies before analysis. Store the original under controlled access and work from a copy. Examine filesystem structure, file metadata, event logs, application databases, and relevant deleted or unallocated areas. Link each artifact to its source path or offset and note parser version. A recovered text fragment may lack surrounding context; it should not be presented as a complete document without corroboration.

```mermaid
flowchart TD
  A[Source storage] --> B[Document and acquire]
  B --> C[Preserved image or snapshot]
  C --> D[Hash and verified working copy]
  D --> E[Examine artifacts]
  E --> F[Correlate and report limits]
```

*Figure 1. Disk-evidence handling path. Alt text: storage is documented and acquired, a preserved image is hashed and copied, then artifacts are examined and correlated. Provenance: original diagram informed by NIST SP 800-86; legal and platform-specific procedures are omitted.*

## Applications and worked example

Imagine a hypothetical endpoint alert showing that a script interpreter ran shortly before a suspicious network connection. A disk image may contain the script file, a download record, shell history, browser cache, and operating-system logs. The analyst compares timestamps and hashes with EDR and network telemetry. A file creation time alone is not definitive proof of execution: copying, restoring, or unpacking can set timestamps, and the system clock may be wrong. An execution artifact and independent log improve confidence, but each has its own limits.

Suppose the analyst finds a deleted archive name in filesystem metadata. That suggests an archive existed or was referenced, but it does not establish its contents or exfiltration. Recoverable blocks, application logs, cloud access records, and network evidence would be needed for a stronger claim. The image itself can contain private user data unrelated to the incident, so scope the examination, restrict access, and avoid copying unnecessary material into the report. This example is hypothetical, not a report of a real investigation.

## Failure modes, tradeoffs, and open questions

Live acquisition can alter access times, journal state, temporary files, and logs. Offline acquisition may lose access to an unlocked encrypted volume or volatile keys. A virtual disk snapshot can be application-inconsistent if a database was writing during capture. Record these limitations and, where feasible, coordinate application-consistent snapshots. An image that completed without tool errors may still omit protected, hidden, or remote storage.

Time analysis is especially vulnerable to overconfidence. Different filesystems track different timestamps, and applications can write or preserve their own time fields. Normalize displayed times carefully while retaining original values and offsets. Compare against reliable external records to estimate clock drift. A timeline should label inferred sequence separately from directly observed events, and it should not assign a single actor to a shared machine without identity evidence.

Tool results also need validation. A parser may misread a filesystem version, and carving may produce false fragments. Document exact tool and version, use a second method for consequential artifacts, and retain the raw location so another examiner can recheck it. A hash match between two copies establishes copy consistency; it does not certify every interpretation made by an analyst.

## Operational verification

In a lab, create known files and events, acquire the storage with the chosen method, compare source and image digests where possible, and recover the expected artifacts from a working copy. Exercise encrypted storage, read errors, and snapshot consistency if those conditions apply to production. Record collection effects on the source. These are suggested checks; no disk image or forensic parser was run for this article.

## Related articles

- [Memory forensics](memory-forensics.md)
- [Incident evidence preservation](incident-evidence-preservation.md)
- [Endpoint detection and response](endpoint-detection-and-response.md)
- [Topic index](../reference/topic-index.md)

## References

National Institute of Standards and Technology. (2006). *Guide to integrating forensic techniques into incident response* (Special Publication 800-86). https://nvlpubs.nist.gov/nistpubs/legacy/sp/nistspecialpublication800-86.pdf

## Editorial and verification record

NIST SP 800-86 was checked on 2026-12-01. Figure 1 and the endpoint scenario are original. No imaging tool or evidence source was tested. Automated repository checks cover structure and internal links; independent forensic review is pending.
