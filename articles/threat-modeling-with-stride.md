# STRIDE Threat Modeling Turns System Diagrams Into Testable Security Questions

*Apply six threat categories to actual data flows and trust boundaries, then assign controls, evidence, owners, and residual-risk decisions.*

**By Wiki of Ohara Editorial · Published 2026-12-02T00:06:53-08:00**

![Actors, services, stores, and trust boundaries lead to concrete STRIDE scenarios and validation tasks](../media/diagrams/threat-modeling-with-stride-feature.svg)

*Figure 1. STRIDE organizes questions about a modeled system and its trust crossings. Credit: Wiki of Ohara Editorial, original diagram. Provenance: conceptual synthesis of Microsoft (n.d.-a, n.d.-b); no real system was assessed.*

STRIDE is a threat-modeling prompt built from six categories: spoofing, tampering, repudiation, information disclosure, denial of service, and elevation of privilege. A team applies these categories to a system design to find plausible ways an asset or security property could be harmed. The categories do not prove a threat is feasible, rank its risk, or guarantee that every important failure has been found. Their value comes from making design questions systematic and reviewable (Microsoft, n.d.-a).

A useful model starts with how the system actually exchanges data and authority. A browser, API, database, identity provider, queue, and administrative pipeline may all have different trust levels and owners. A line across a trust boundary is not automatically a vulnerability, but it is where the review should make authentication, validation, authorization, and monitoring assumptions explicit. Omitting a flow from the drawing can hide an entire class of questions.

This article explains the six categories, a data-flow review method, and a fictional issue-tracking application. It connects scenario statements to controls and tests, then considers where the method can mislead. Microsoft’s current primary guidance was checked, but no real architecture, threat-modeling tool, or defensive control was independently tested for this revision.

## Model Assets, Actors, Flows, and Trust Boundaries

Define the system purpose and review boundary before listing threats. Identify protected data, privileged functions, availability needs, users, service identities, and external dependencies. Draw significant data flows, including background workers, administrative interfaces, and the deployment pipeline rather than only the normal user request. Microsoft describes the threat-modeling cycle as diagramming the design, identifying threats, planning mitigations, and validating them (Microsoft, n.d.-b).

A data-flow diagram can show external entities, processes, data stores, and the paths between them. Mark where a request enters a service, where identity changes, and where a component gains broader authority. Microsoft’s architecture guidance identifies trust boundaries, protocols, and assets as useful elements in a security-focused DFD (Microsoft, n.d.-c). The diagram should be simple enough for the team to challenge but detailed enough to expose the relevant crossings.

Write assumptions beside the model. If an identity provider signs a token, identify who verifies it and which claims the API trusts. If a worker reads a queue, identify who can publish messages and whether the worker uses stronger credentials than the publisher. A diagram that labels a box “trusted” without naming the trust decision can conceal the very control the review should examine.

## Apply the Six Categories to Concrete Interactions

Spoofing asks whether one actor can impersonate another. Tampering asks whether data, code, or a message can be altered without authorization. Repudiation asks whether the system can reliably attribute an action later. Information disclosure asks whether data reaches someone who should not see it. Denial of service concerns loss or degradation of availability; elevation of privilege concerns authority beyond the actor’s grant (Microsoft, n.d.-a).

Apply each question to an interaction, not just to a list of components. At a browser-to-API boundary, ask how the API establishes the caller’s identity and whether it rechecks permission for the requested object. At an API-to-database boundary, ask whether malformed input can alter stored records or whether the database credential grants more authority than needed. At an API-to-queue boundary, ask whether untrusted callers can cause unbounded work.

One scenario may fit several categories. A forged administrative message can involve spoofing, tampering, and elevation of privilege at the same time. The categories organize a discussion; they need not form a mutually exclusive taxonomy. Microsoft's Threat Modeling Tool can generate candidate threats from diagram elements, but its guidance expects a reviewer to add context and choose relevant mitigations (Microsoft, n.d.-a).

![Six STRIDE categories are applied to one trust crossing, producing explicit questions rather than automatic risk scores](../media/diagrams/threat-modeling-with-stride-questions.svg)

*Figure 2. The same interaction can raise several distinct security questions. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original application of Microsoft’s STRIDE definitions to a conceptual trust crossing; no risk rating is implied.*

## Analyze a Fictional Issue-Tracking Service

Consider a fictional service with a browser, API, database, and notification worker. A user sends an authenticated request to change an issue. The API reads the current record, writes an update, and queues a notification. The browser-to-API crossing matters because the user controls request content; the worker-to-database crossing matters because service credentials may have broader rights than the user.

For spoofing, ask whether a stolen or forged session is accepted. For tampering, ask whether changing an issue identifier modifies another project’s record. For repudiation, ask whether the audit trail ties each update to a verified actor and an unambiguous time. For disclosure, ask whether an error or notification reveals a private issue title; for denial of service, ask whether one caller can saturate the queue; for elevation of privilege, ask whether an ordinary member can call an administrative update path.

Turn each question into a control claim and an evidence plan. The issue-identifier scenario calls for object-level authorization at the API, not merely a hidden browser button. The queue scenario calls for workload-appropriate limits and monitoring, while the audit scenario needs reliable attribution and retention. Record whether each control is implemented and tested, planned but untested, or unknown. This example is a reasoning exercise, not a report of a tested application or discovered vulnerability.

## Prioritize Scenarios Without Treating STRIDE as a Score

A threat statement should name an entry point, prerequisite, affected asset, possible consequence, existing control, and owner. “Tampering may occur” gives a team little to verify; “a user changes an issue ID and the API updates another tenant’s record” is a falsifiable claim. Estimate impact and likelihood using the actual deployment, exposure, and defensive evidence. A STRIDE label alone does not supply either quantity.

A common failure is to model only components the review team owns. External identity services, third-party APIs, build workflows, and recovery paths can change the system’s security properties. Another failure is to accept every generated threat as real without checking whether the modeled flow exists. Review with service owners and operators who understand these interfaces, and mark uncertain architecture facts as open questions.

Threat models age as systems gain roles, data stores, tools, and integrations. Link the model to design changes and revisit the highest-risk trust crossings when those changes occur. Do not expand every theoretical scenario into a blocking requirement; document accepted risk and its rationale. A concise model tied to validation work is more useful than an unowned catalog of category names.

![Disposition visual separates proposed scenario, control evidence, validation status, and residual-risk owner](../media/diagrams/threat-modeling-with-stride-decisions.svg)

*Figure 3. A scenario becomes operational when someone owns a control and its verification. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial workflow derived from Microsoft’s threat-modeling cycle; no control effectiveness is measured.*

## Extend the Model to AI-Enabled Applications Carefully

An AI application may add retrieval indexes, prompt assembly, model endpoints, tool servers, and human approval steps to the system diagram. Treat retrieved documents and tool outputs as lower-trust inputs, even if the model runs on a trusted host. If generated text can initiate actions, draw the separate authority boundary at the tool gateway. A model’s response is not itself an authorization decision.

STRIDE can frame questions about these flows. Spoofing may concern a forged tool identity; information disclosure may concern a retrieved private document included in an answer; elevation of privilege may concern a model-mediated action that bypasses the user’s rights. Prompt injection is a domain-specific route by which lower-trust content tries to influence behavior. The [AI threat modeling](ai-threat-modeling.md) article goes further into these AI-specific mechanisms.

Keep the model connected to deployment evidence. [Attack surface inventory](attack-surface-inventory.md) can reveal overlooked endpoints, while the [threat modeling overview](../security/threat-modeling.md) explains broader methods and review cadence. Revisit scenarios after a new tool permission, retrieval source, identity integration, or workflow changes. STRIDE is a useful organizing method, but system-specific knowledge and testing determine whether the proposed controls work.

## What's Next?

Choose one service workflow and draw the actors, data stores, processes, flows, and trust boundaries that actually handle it. Apply all six categories to the most consequential crossings, then write two or three concrete scenarios with prerequisites and affected assets. Mark architecture assumptions that still need an owner’s confirmation.

For each scenario, name a control and a test or observation that could validate it. Record the owner, disposition, and residual uncertainty, then revisit the diagram when the design changes. This article was checked against Microsoft’s guidance and repository structure, but no real system, tool output, or independent technical review was completed.

## Related Articles

- [AI threat modeling](ai-threat-modeling.md) — applying boundary analysis to model and tool flows.
- [Attack surface inventory](attack-surface-inventory.md) — finding exposed paths a model may omit.
- [Threat modeling overview](../security/threat-modeling.md) — the broader design-review practice.

## Sources and References

Microsoft. (n.d.-a). *Getting started with the Microsoft Threat Modeling Tool.* Microsoft Learn. https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-getting-started

Microsoft. (n.d.-b). *Microsoft threat modeling tools.* Microsoft Learn. https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool

Microsoft. (n.d.-c). *Create architecture design diagrams.* Azure Well-Architected Framework. https://learn.microsoft.com/azure/well-architected/architect-role/design-diagrams

## About the Author

Wiki of Ohara Editorial prepared this researched draft from the cited primary Microsoft guidance. No individual author, professional credential, or independent reviewer is asserted. Independent technical review remains pending.
