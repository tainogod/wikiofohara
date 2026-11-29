# Incident evidence preservation

> **Last updated:** 2026-11-29 13:33 UTC

> **Article status:** Researched draft · **Scope:** preserving digital evidence during security incident response · **Sources checked:** 2026-11-29 · **Technical review:** pending

**Incident evidence preservation** is the controlled collection, recording, and storage of information that may explain a security event. It keeps investigators able to distinguish an observed fact from a later interpretation and to assess whether evidence changed after collection. Preservation is part of incident response, not a guarantee that every artifact will be legally admissible or that a complete attack story can be reconstructed (Kent et al., 2006).

## Background and terminology

Evidence may be volatile, such as memory and active network connections, or more persistent, such as disk files and central logs. A **chain of custody** records who controlled an item, when, where, and why it changed hands. A cryptographic digest can detect changes to a captured image, but the digest alone does not establish that the source system was trustworthy or that the capture was complete. NIST SP 800-86 emphasizes documented procedures, tool integrity, secure storage, and records of major investigative actions (Kent et al., 2006).

The response team must also respect legal authority, privacy, and organizational retention rules. A technically feasible capture can still be inappropriate if it includes unrelated personal data or exceeds an investigator's authority. Those constraints should be identified before emergency access is needed, while an incident-specific decision still records the actual basis for collection.

## Mechanism

First, identify the question the evidence must answer: which account acted, what process ran, what data moved, or when a configuration changed. Record the system identifier, time source and offset, operator, collection method, tool and version, and the observed state before changing it. Capture volatile material when necessary and feasible; isolation, shutdown, and acquisition can each alter it. Preserve originals or authoritative exports, calculate integrity digests where applicable, and perform analysis on controlled copies. Record every transfer and transformation so a later reader can trace a conclusion back to its source (Kent et al., 2006).

```mermaid
flowchart TD
  A["Define investigative question"] --> B["Record source and time context"]
  B --> C["Capture with documented method"]
  C --> D["Protect original and record digest"]
  D --> E["Analyze a controlled copy"]
  E --> F["Link finding to source artifact"]
```

*Figure 1. Original evidence-handling workflow. Alt text: the investigative question leads to source recording, acquisition, integrity protection, copy-based analysis, and a traceable finding. Provenance: original diagram based on NIST SP 800-86.*

## Applications and worked example

Suppose a GitHub organization reports an unexpected workflow change. The investigator exports the relevant audit-log interval, records the export request and time zone, preserves the raw response, and notes any provider pagination or retention limit. They then compare repository commits, workflow runs, and credential events on working copies. If the audit log says an actor updated a workflow, that is an observed provider event; the actor's intent and the full causal sequence remain hypotheses until corroborated. This is an illustrative workflow, not a report of a real compromise.

For a disk image, calculate a digest immediately after acquisition and again before analysis. Matching values show that the compared bytes have not changed between those checks, assuming the digest computation and recorded value are reliable. They do not prove that omitted partitions, encrypted volumes, or remote data were captured. For cloud services, the provider export and its metadata may be the practical original; record the API request and response context rather than pretending a physical disk image exists.

## Failure modes, tradeoffs, and open questions

Collecting only a screenshot may discard timestamps, field names, identifiers, and pagination context. Converting logs to a local time zone without keeping original timestamps can obscure ordering. Investigators can also overwrite access times or rotate logs while collecting. A good record explains these effects, including failed commands and gaps, rather than silently presenting a clean timeline (Kent et al., 2006).

Perfect preservation may conflict with containment. Disconnecting a host can stop ongoing harm but lose a live connection list; leaving it online can allow further damage. The response lead should document the choice, its urgency, and what evidence survived. Independent review of the evidence and interpretation is especially valuable when decisions affect public attribution or legal action.

## Operational verification

An evidence package can be reviewed for reproducibility without repeating the incident. Select a finding and trace it backward to its source artifact, collection record, storage location, and any transformation used in analysis. Verify that the recorded digest matches the preserved file, that timestamps retain their original offset, and that the chain-of-custody record covers transfers. Where a cloud provider supplies an export, check the query, pagination, retention window, and account used to request it. Record missing pages or expired records as gaps rather than filling them with inference. A second analyst should be able to separate the raw observation from the first analyst's interpretation. These are review criteria, not a claim that a real evidence package was inspected for this article. A complete record may still contain incomplete evidence when a system never logged the event in question.

## Related articles

- [Defensive operations](../security/defensive-operations.md)
- [Threat modeling](../security/threat-modeling.md)
- [Topic index](../reference/topic-index.md)

## References

Kent, K., Chevalier, S., Grance, T., & Dang, H. (2006). *Guide to integrating forensic techniques into incident response* (NIST SP 800-86). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-86

## Editorial and verification record

NIST SP 800-86 was checked on 2026-11-29. The GitHub scenario and diagram are original illustrations. No live incident artifact was acquired or independently reviewed. Markdown structure and internal links were checked automatically; independent technical review is pending.
