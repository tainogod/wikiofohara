# Classifying AI Incidents Without Confusing Risk, Attempts, and Confirmed Harm

*An evidence-centered taxonomy separates hazards, vulnerabilities, demonstrations, attack attempts, system behavior, and documented impact while preserving uncertainty and preventing duplicate incident reports.*

**By Wiki of Ohara Editorial · Published 2026-12-02T12:06:30-08:00**

![An evidence ladder separates a possible hazard, disclosed vulnerability, controlled demonstration, attempted attack, observed system behavior, and confirmed impact.](../media/diagrams/ai-incident-taxonomy-feature.svg)

*Figure 1. AI security labels require progressively different evidence and should not be treated as interchangeable severity levels. Credit: Wiki of Ohara Editorial. Provenance: original diagram based on OECD (n.d.), NIST (2025), and MITRE (n.d.); no real incident record is depicted.*

An AI incident taxonomy is a consistent method for describing what happened in or around an AI system and how much of that account the evidence supports. A possible hazard, disclosed vulnerability, researcher demonstration, attempted attack, and confirmed production incident answer different questions. Combining them into one category can inflate impact, hide uncertainty, and make defensive priorities harder to compare. A clear label should narrow a claim rather than make it sound more dramatic.

The classification problem extends beyond cybersecurity. The OECD defines an AI incident as an event in which development, use, or malfunction leads to actual harm, while an AI hazard could plausibly lead to such harm (OECD, n.d.). Security reporting also needs terms for weaknesses, adversarial activity, observed system behavior, and effects. One case may contain several labels, but each label requires its own evidence.

This article provides an evidence-oriented taxonomy for Wiki of Ohara entries and after-action reports. It explains classification, claim construction, a hypothetical assistant case, record reconciliation, and common reporting failures. The taxonomy is an editorial method rather than a universal standard or new incident registry. No real incident was investigated for this revision, and independent technical review remains pending.

## Distinguish possibility, activity, behavior, and harm

A hazard describes a plausible path to harm, while a vulnerability describes a weakness that may allow an unwanted outcome under stated conditions. A controlled demonstration shows that a mechanism worked in a defined test environment. An attack attempt establishes adversarial activity against a target, whether or not the activity changed system behavior. A confirmed attack requires evidence that adversary-induced behavior occurred, and a confirmed incident requires documented consequences under the definition being used.

These terms do not form a simple severity ladder. A high-impact vulnerability can remain unexploited, while a low-complexity attack can produce a limited but confirmed effect. A researcher demonstration can expose an urgent design flaw without proving that production users were harmed. The report should state the evidence status and the potential or observed impact separately.

Terminology also varies across registries and organizations. OECD’s public monitor distinguishes incidents with actual harm from hazards with plausible harm, while MITRE ATLAS organizes adversarial techniques and case studies. NIST provides common terminology for adversarial machine-learning concepts across the AI lifecycle (NIST, 2025). A framework can name a mechanism, but its catalog does not prove that the mechanism occurred in a particular case.

## Build every claim from a traceable evidence chain

Begin with the source record and the observed event. Identify the organization or system, event date, affected version, environment, and stable advisory or incident identifier when available. Separate exposure, adversarial activity, system behavior, and impact. Record unknown when a source does not establish a field rather than completing the story with a plausible inference.

Each material statement should identify its evidence type. A vendor advisory may establish affected versions and a remediation date, while a researcher paper may establish a controlled mechanism. Service logs may prove that a tool call executed, and an incident report may confirm data exposure. A media article can identify public allegations but should not silently replace a primary technical source.

Confidence notes should remain attached to individual claims rather than applied to an entire case. A service outage may be confirmed while its cause remains under investigation, or an attack path may be documented while the number of affected users remains unknown. Update classifications when new evidence arrives and preserve a correction history. Early reports often change, so the record should show what was known at each stage.

![A four-layer evidence model links exposure, observed activity, system behavior, and confirmed impact to separate supporting sources.](../media/diagrams/ai-incident-evidence-chain.svg)

*Figure 2. A source may support one layer without proving the next. Credit: Wiki of Ohara Editorial. Provenance: original evidence-chain diagram synthesized from OECD (n.d.), NIST (2025), and the project’s incident-reporting requirements.*

## Classify three reports about the same assistant weakness

Consider a hypothetical assistant that reads documents and can send messages. Researchers place a malicious instruction in a local test document and show that the assistant prepares an unauthorized message. This is a controlled demonstration of a mechanism in the tested environment. It does not prove production exploitation, real data disclosure, or harm to actual users.

Next, the vendor publishes an advisory stating that a released version could follow instructions from retrieved documents and provides a fix. If the vendor reports no known exploitation, classify the record as a disclosed vulnerability with the vendor’s exploitation status. Do not convert could send data into did send data. Preserve the advisory identifier, affected versions, fixed versions, and source-check date.

Finally, suppose the vendor publishes an incident report showing that an attacker placed a document and the production assistant sent restricted data to an unauthorized recipient. That record supports a confirmed attack and incident, limited to the scope the report establishes. The after-action report should include the sourced timeline, affected architecture, control failures, impact, response, and recovery. The first demonstration and later incident belong to one reconciled history when they concern the same underlying event or identifier, not duplicate articles with renamed titles.

## Reconcile identifiers, dates, and changing classifications

Duplicate prevention starts with more than a normalized title. Record the organization, system, event date, affected version, advisory identifier, vulnerability identifier, campaign name, and stable incident ID when known. Compare the proposed scope and questions answered as well as aliases. Two reports about the same event remain duplicates even when a vendor changes the incident name.

A case can legitimately change category as evidence develops. A hazard may become a disclosed vulnerability after testing, and a vulnerability may later appear in a confirmed production incident. Preserve the earlier disclosure date and evidence while adding the later event. Do not rewrite history as if the final facts were known at the beginning.

The publication log and coverage inventory should use stable IDs and wiki paths to reconcile records. Source dates, event dates, disclosure dates, and publication dates must remain distinct. When the affected population, technical path, or recovery status is unavailable, record unknown. That discipline makes later corrections possible without inventing precision.

![A reconciliation diagram groups aliases, event dates, affected systems, and stable identifiers into one incident record while preserving evidence updates.](../media/diagrams/ai-incident-reconciliation.svg)

*Figure 3. Reconciliation prevents renamed disclosures and later updates from becoming duplicate incidents. Credit: Wiki of Ohara Editorial. Provenance: original editorial workflow diagram; the identifiers are generic examples rather than real cases.*

## Avoid over-attribution and unsupported impact claims

An unsafe model output does not automatically prove an attack. A system can fail without an adversary, a vulnerability can exist without exploitation, and a production incident can combine ordinary software faults with model behavior. Describe the architecture, actor-controlled surface, observed sequence, and control path. Avoid treating the phrase the AI did it as a sufficient causal account.

Impact should use the terms supported by evidence: data disclosed, unauthorized action executed, service unavailable, money transferred, physical harm, or another documented effect. A proof of concept that could expose a secret is not confirmed exfiltration. Conversely, observed exfiltration should not be softened into a theoretical concern. Separate potential consequence from measured outcome in every summary.

Independent review and automated checks provide different assurance. Link validation can confirm that a citation resolves, while a reviewer must determine whether the source supports the attached claim. A timeline generator can sort timestamps but cannot establish that an inferred cause occurred. This revision checked primary definitions, structure, metadata, links, and original diagrams; it did not conduct an incident investigation or validate a live registry entry.

## What's Next?

For every proposed AI incident entry, create a claim table before writing prose. Record the source, system, date, identifier, exposure, activity, behavior, impact, evidence status, and remaining unknowns. Assign labels only after the evidence fields are populated, and keep mechanism frameworks separate from proof about the case.

Then reconcile the candidate against existing pages and publication logs using identifiers, aliases, dates, affected systems, and scope. Continue with [AI threat modeling](ai-threat-modeling.md), [agent tool-output injection](agent-tool-output-injection.md), and [incident evidence preservation](incident-evidence-preservation.md) for the preventive, mechanism, and evidence-handling perspectives. Update the classification when new primary evidence changes what can be claimed.

## Related Articles

- [AI threat modeling](ai-threat-modeling.md)
- [Agent tool-output injection](agent-tool-output-injection.md)
- [Incident evidence preservation](incident-evidence-preservation.md)

## Sources and References

MITRE. (n.d.). *MITRE ATLAS*. https://atlas.mitre.org/

National Institute of Standards and Technology. (2025). *Adversarial machine learning: A taxonomy and terminology of attacks and mitigations* (NIST AI 100-2 E2025). https://doi.org/10.6028/NIST.AI.100-2e2025

Organisation for Economic Co-operation and Development. (n.d.). *Overview and methodology of the AI incidents and hazards monitor*. OECD.AI. https://oecd.ai/en/incidents-methodology

## About the Author

Wiki of Ohara Editorial develops practitioner references covering IT, infrastructure, cybersecurity, and AI. This revision follows the project’s documented source-checking and verification process. It claims no named independent reviewer, real-world incident investigation, or universal agreement on taxonomy labels.
