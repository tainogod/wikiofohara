# AI incident taxonomy

> **Last updated:** 2026-12-02 20:00 UTC
>
> **Article status:** Researched draft · **Scope:** Classifying evidence for attacks, vulnerabilities, demonstrations, hazards, and confirmed AI incidents · **Sources checked:** 2026-12-02 · **Technical review:** pending

An **AI incident taxonomy** is a consistent way to describe what happened in or around an AI system and how much of that account is supported by evidence. A disclosed vulnerability, a controlled researcher demonstration, an attempted attack, and a confirmed production incident are different claims. Mixing them can inflate impact, obscure operational lessons, or cause defenders to ignore a real weakness because earlier reports were overstated. This article provides a practical evidence-oriented classification for wiki entries; it is not a new incident registry or a claim that all organizations use identical labels (OECD, n.d.; MITRE, n.d.).

## Background and terminology

The OECD distinguishes an **AI incident**, in which development or use of an AI system results in actual harm, from an **AI hazard**, in which harm is possible. That distinction helps reporting beyond cybersecurity, including safety and social effects (OECD, n.d.). For security analysis, a **vulnerability** is a weakness that could permit an unwanted outcome under stated conditions. A **demonstration** is a test, proof of concept, or red-team exercise showing a mechanism in a controlled setting. An **attack attempt** is adversarial activity against a target, whether or not it succeeds. A **confirmed attack** needs evidence that the adversary-induced behavior occurred. These labels answer different questions and may coexist in one case.

MITRE ATLAS includes both observations of real-world attacks and realistic demonstrations from red teams and security groups. Its techniques and case studies are useful for describing mechanisms, but the presence of a technique in a framework does not establish that it was used in a particular incident (MITRE, n.d.). NIST's adversarial machine-learning taxonomy organizes attack types and mitigation concepts across an AI system's lifecycle. A report should use such frameworks to clarify the mechanism while keeping its factual claims anchored to the specific source record (National Institute of Standards and Technology [NIST], 2025).

## Mechanism

Begin with the observed event and its source. Identify the system, organization, dates, version, and any stable advisory or incident identifier. Then separate four layers: **exposure** (what weakness or lower-trust surface existed), **activity** (what an actor tried), **behavior** (what the system actually did), and **impact** (what harm or unauthorized outcome is confirmed). If the source only proves a laboratory demonstration, do not infer production exploitation. If an advisory reports a vulnerability without observed abuse, do not call it a breach. If a vendor confirms an incident but withholds some technical details, record those details as unknown rather than filling gaps with a plausible narrative.

```mermaid
flowchart TD
  A["Source evidence"] --> B["Weakness or hazard"]
  A --> C["Observed activity"]
  C --> D["System behavior"]
  D --> E["Confirmed impact"]
```

*Figure 1. Original editorial evidence chain for AI security reporting. Alt text: source evidence supports claims about a weakness, observed activity, system behavior, and confirmed impact; each step needs its own proof. Provenance: created from OECD, NIST, and MITRE reporting distinctions; no external image is reused.*

Use a confidence or evidence note for each material claim. A vendor statement may directly establish that a service was taken offline, while the attacker's motive remains inferred. A researcher video may show a tool call in a test environment but not prove that real user data was exposed. A media report may identify victims but omit technical artifacts. The wiki should cite the primary statement for each claim, preserve uncertainty, and update the record if later evidence changes the conclusion. A correction history matters because early incident accounts are often incomplete.

## Applications and worked example

Consider three **hypothetical** reports about an AI assistant that reads documents and can send messages. In the first, researchers show in a local fixture that a malicious document can redirect the assistant. That is a demonstration of a possible weakness; no production impact has been established. In the second, a vendor issues an advisory saying that an affected version could be redirected but reports no known exploitation. That is a disclosed vulnerability, with exploitation status unknown or explicitly “none known” according to the vendor's wording. In the third, the vendor's incident report confirms that an attacker placed a document and the assistant sent an unauthorized message containing restricted data. That is a confirmed attack and incident, with scope limited to what the report establishes.

For each case, an after-action report should record a sourced timeline, affected architecture, entry surface, trust boundary crossed, controls that failed, response, recovery, and lessons. It should also state whether the event was a production attack, researcher demonstration, or vulnerability disclosure. A report may say that the attack pattern resembles indirect prompt injection, but that mechanism label is not a substitute for evidence about the actual sequence. If the number of affected users is unknown, mark it unknown. If the organization does not publish the exact tool permissions, do not invent them.

An audit can use a small classification table: evidence of attempted redirection, evidence of agent action, evidence of data access or external effect, and evidence of harm. A case can move between categories as facts arrive. A disclosed weakness later exploited in production should retain its original disclosure record and add the incident evidence, avoiding duplicate wiki pages about the same event. Stable identifiers, event dates, affected systems, and source links help prevent a renamed incident from being counted twice.

## Failure modes, tradeoffs, and open questions

Terminology is contested. Some registries use “incident” for a broader set of unexpected events, while others require documented harm. State the definition used and avoid implying universal agreement. For security publishing, the practical rule is to tie the label to evidence rather than rhetorical severity. A researcher demonstration can be important even without confirmed harm, and a confirmed harmful event can matter even when its technical cause remains unknown (OECD, n.d.).

Another failure is over-attribution. An AI model may produce an unsafe answer without an attacker; a system may have a vulnerability without any observed exploitation; and a production incident may involve ordinary software faults as well as model behavior. Report the architecture and control path instead of making “the AI” a single causal actor. Distinguish what was observed automatically from what an independent human reviewer verified. If the only source is a secondary retelling, seek the vendor advisory, research paper, or incident report before making precise claims.

Finally, impact should be measured in the terms supported by evidence: data disclosed, action executed, service unavailable, financial or physical harm, or another documented effect. A proof of concept that could have exposed a secret is not the same as confirmed exfiltration. Conversely, an observed exfiltration should not be softened as a mere theoretical weakness. Clear classifications help practitioners prioritize defensive work and compare cases without erasing their differences.

## Related articles

- [AI threat modeling](ai-threat-modeling.md)
- [Agent tool output injection](agent-tool-output-injection.md)
- [Incident evidence preservation](incident-evidence-preservation.md)

## References

MITRE. (n.d.). *MITRE ATLAS*. https://atlas.mitre.org/

National Institute of Standards and Technology. (2025). *Adversarial machine learning: A taxonomy and terminology of attacks and mitigations* (NIST AI 100-2 E2025). https://csrc.nist.gov/pubs/ai/100/2/e2025/final

OECD. (n.d.). *Overview and methodology of the AI incidents and hazards monitor*. OECD.AI. https://oecd.ai/en/incidents-methodology

## Editorial and verification record

OECD, NIST, and MITRE primary sources were checked on 2026-12-02. The three scenarios and figure are original illustrations, not real incidents. No incident investigation or independent case review was performed. The article proposes an evidence rubric for wiki reporting; independent technical review is pending.
