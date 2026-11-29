# Data classification

> **Last updated:** 2026-11-29 20:04 UTC

> **Article status:** Researched draft · **Scope:** assigning handling requirements to information according to its impact · **Sources checked:** 2026-11-29 · **Technical review:** pending

**Data classification** assigns information to categories that determine how people and systems may store, share, retain, and protect it. The classification should reflect the harm from unauthorized disclosure, alteration, or loss of availability, not merely a label that sounds important. A classification scheme is useful only when a person can apply it consistently and when the resulting controls follow the data through repositories, backups, exports, and collaboration tools (National Institute of Standards and Technology [NIST], 2004).

## Background and terminology

Organizations often use labels such as public, internal, confidential, and restricted. Those names are local policy choices; their meaning must be defined in terms of permitted recipients, storage locations, encryption, approval, and retention. FIPS 199 provides a federal security-categorization model based on the potential impact of losing confidentiality, integrity, or availability. It does not mandate those four commercial labels. Treating a single confidentiality label as the entire risk decision can miss a public dataset whose integrity is essential to operations (NIST, 2004).

**Owner** means the person or function authorized to decide how data should be used and protected. A **custodian** operates the systems that store it. A data subject may have rights or expectations that constrain both. Classification should travel with the information or remain traceable through metadata and inventory records, particularly when a GitHub repository, issue, or build artifact duplicates part of a source system.

## Mechanism

Begin with the data's purpose, origin, applicable obligations, and plausible misuse. Assess the consequences of disclosure, modification, and unavailability separately. Then map the assessment to a documented label and handling rules. A system containing several data types may inherit the most demanding relevant controls, while individual records can retain more specific handling decisions. Reassess when the data is combined with another dataset, published, anonymized, or retained beyond its original purpose (NIST, 2004).

```mermaid
flowchart TD
  A["Identify information and owner"] --> B["Assess disclosure, change, and loss"]
  B --> C["Assign documented label"]
  C --> D["Apply access, storage, and retention rules"]
  D --> E["Review after use or context changes"]
```

*Figure 1. Original classification workflow. Alt text: identify the information, assess three impact types, assign a label, apply controls, and review changes. Provenance: original diagram informed by FIPS 199; the labels are organization-specific.*

## Applications and worked example

Suppose a training team keeps public lesson plans, internal instructor notes, and a roster containing learner names and accommodations. The lesson plans may be publishable, but the roster needs restricted access and a documented retention period. If someone copies an example from the roster into a GitHub issue, the issue inherits the sensitivity of the copied information even though the repository is normally used for public documentation. The team should remove the exposed copy, assess who could see it, and update the workflow that allowed it. This is a hypothetical example, not a report of a real disclosure.

For an operational check, take three representative records and ask two trained staff members to classify them independently using the policy. Compare the labels and the controls each person would apply. Disagreement points to ambiguous definitions or missing context. Check whether access permissions, export restrictions, backup handling, and deletion behavior match the chosen labels in the actual systems. The review should report exceptions rather than silently treating a label in a spreadsheet as proof of protection.

## Failure modes, tradeoffs, and open questions

Overclassification can block useful work and encourage unauthorized workarounds. Underclassification can expose sensitive information. A label can become stale when a dataset is enriched; combining seemingly harmless records may identify individuals or reveal business patterns. Classification also does not substitute for data minimization: if the organization no longer needs a record, keeping it with a strong label may still create avoidable risk.

Automated classifiers can find patterns and suggest labels, but they cannot always infer context, contractual obligations, or the effect of combining datasets. The owner should resolve uncertainty and record exceptions. The program should define who can downgrade a label, what evidence supports the decision, and whether downstream copies can be located and updated.

## Operational verification

A useful control test follows one sample record from creation to archive. Confirm that its label appears where users make sharing decisions, that access checks enforce the stated audience, and that logs can show a transfer without unnecessarily copying the sensitive content. Export the record to a test location and check whether the destination retains or recreates the handling rule. Restore a backup copy in a controlled environment and confirm that classification metadata or an equivalent inventory record survives. These are proposed checks, not tests conducted for this article. The review should identify untracked copies such as attachments, local downloads, and build artifacts because they often sit outside the primary application's controls.

Record the policy version and the date on which each sample was classified. Without that context, a later audit cannot distinguish a broken control from a policy changed after the record was created. Recheck the sample after a migration or sharing-policy change.

## Related articles

- [Security foundations](../security/foundations.md)
- [Threat modeling](../security/threat-modeling.md)
- [Topic index](../reference/topic-index.md)

## References

National Institute of Standards and Technology. (2004). *Standards for security categorization of federal information and information systems* (FIPS PUB 199). https://doi.org/10.6028/NIST.FIPS.199

## Editorial and verification record

FIPS 199 was checked on 2026-11-29. The training-data example and diagram are original illustrations. No organization policy or live data store was tested. Internal links and Markdown structure were checked automatically; independent review is pending.
