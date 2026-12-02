# Threat modeling with STRIDE

> **Last updated:** 2026-12-02 08:00 UTC
>
> **Article status:** Researched draft · **Scope:** Applying STRIDE categories to a system data-flow model · **Sources checked:** 2026-12-02 · **Technical review:** pending

**STRIDE** is a set of six threat categories used to ask systematic questions about a system design: spoofing, tampering, repudiation, information disclosure, denial of service, and elevation of privilege. In a design review, a team draws the system's components, data stores, flows, actors, and trust boundaries, then examines how each element might fail under those categories. STRIDE is a prompt for investigation, not a claim that every hypothetical threat is feasible or equally important. It is most useful when paired with an accurate description of the architecture and the assets at stake (Microsoft, n.d.-a, n.d.-b).

## Background and terminology

A threat model is a structured account of what needs protection, how a system works, who or what can interact with it, and what might go wrong. A data-flow diagram (DFD) is a practical starting point because it makes entry points and trust crossings visible. A trust boundary marks a change in the authority or assurance applied to an actor or data item. Crossing a boundary is not inherently a vulnerability; it is a place where authentication, validation, authorization, or other controls need to be explicit. Microsoft's threat modeling guidance uses DFDs and STRIDE to generate questions about a design (Microsoft, n.d.-a).

The six names have distinct meanings. **Spoofing** concerns pretending to be another identity. **Tampering** concerns unauthorized alteration of data or code. **Repudiation** concerns inability to establish responsibility for an action. **Information disclosure** concerns exposure to an unauthorized party. **Denial of service** concerns loss or degradation of availability. **Elevation of privilege** concerns gaining authority beyond what was granted. One scenario can fit more than one category; the labels organize analysis rather than partitioning reality perfectly (Microsoft, n.d.-b).

## Mechanism

Define the review boundary first. Record the system purpose, sensitive assets, users, external dependencies, and assumptions. Draw the significant flows, including administrative paths and background jobs, not only the happy-path user request. Identify where identity or trust changes: browser to API, API to database, service to third-party provider, and developer pipeline to production. For each flow and component, ask the six STRIDE questions and write concrete scenarios. “Tampering is possible” is too vague; “a client alters an account ID in a request and the API updates another user's record” is testable (Microsoft, n.d.-a).

```mermaid
flowchart TD
  A["Actor and assets"] --> B["Data-flow model"]
  B --> C["Trust boundaries"]
  C --> D["STRIDE scenarios"]
  D --> E["Controls and validation"]
```

*Figure 1. Original editorial STRIDE workflow. Alt text: identify actors and assets, map data flow, mark trust boundaries, generate STRIDE scenarios, then validate controls. Provenance: created for this article using Microsoft's threat modeling guidance; no external visual is reused.*

Each scenario should name the entry point, prerequisite, target asset, possible consequence, existing control, and evidence needed to decide whether the control works. Assign an owner and a disposition. A plausible severe scenario may require redesign; a low-impact scenario may be accepted with a documented rationale. The categories do not supply a risk score by themselves. Likelihood, exposure, impact, and uncertainty must be assessed in the actual deployment context. A diagram that has not been updated after an architecture change can generate a confident but irrelevant analysis.

## Applications and worked example

Consider a **hypothetical** issue-tracking service with a browser, an API, a database, and a background notification worker. The browser sends an authenticated request to update an issue. The API reads the current record, writes a change, and queues a notification. A trust boundary exists between the browser and API because the browser controls request content. Another exists between the API and database because the service account has broader database rights than the user. The example is for reasoning; no application was tested.

For spoofing, ask whether a stolen session or forged service identity could be accepted. For tampering, ask whether changing the issue ID in the request can update a record outside the user's project. For repudiation, ask whether the audit record ties a change to a verified actor and includes an unambiguous timestamp. For information disclosure, ask whether an error response or notification reveals a private issue title. For denial of service, ask whether a user can enqueue enough notifications to exhaust the worker. For elevation of privilege, ask whether an ordinary project member can invoke an administrative API action (Microsoft, n.d.-b).

The next step is to connect each question to a control and a test. The issue ID scenario needs object-level authorization at the API, not merely a disabled button in the browser. The notification scenario needs quota or queue controls appropriate to the workload. The audit scenario needs reliable event attribution and retention. A review should record whether each control was observed, specified but unimplemented, or unknown. Unknown is an honest status and can become a work item.

STRIDE can also be used for an AI-enabled application, but the model must include retrieval indexes, tool servers, prompt and tool-output flows, and human approval boundaries. “The model” is not one trusted component if it reads untrusted content and can call tools. The same information-disclosure and elevation-of-privilege questions apply, while prompt injection supplies a domain-specific route across a trust boundary. This extension is an analytical use of STRIDE, not a claim that the original category list fully captures every AI failure mode.

## Failure modes, tradeoffs, and open questions

A common failure is to list category names without concrete attack paths. Another is to model only components the review team owns, omitting an external identity provider or CI pipeline that changes the security posture. A third is to treat a checklist as proof of completeness. STRIDE helps coverage, but reviewers still need domain knowledge, architecture evidence, and attention to system-specific incentives and misuse. Some failures are operational or social rather than neatly represented as a DFD edge.

Threat models age. New APIs, integrations, roles, and data classifications can invalidate assumptions. Link the model to design changes and revisit high-risk flows when they change. Do not turn every theoretical possibility into a blocking requirement; prioritize with the system owner and record why. A useful model is a decision aid that lets a team test controls and explain residual risk, not an indefinitely growing inventory of unlabeled concerns.

## Related articles

- [AI threat modeling](ai-threat-modeling.md)
- [Attack surface inventory](attack-surface-inventory.md)
- [Threat modeling overview](../security/threat-modeling.md)

## References

Microsoft. (n.d.-a). *Getting started with the Microsoft Threat Modeling Tool*. Microsoft Learn. https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-getting-started

Microsoft. (n.d.-b). *Threats in the Microsoft Threat Modeling Tool*. Microsoft Learn. https://learn.microsoft.com/en-us/azure/security/develop/threat-modeling-tool-threats

Microsoft. (n.d.-c). *Threat modeling for drivers*. Microsoft Learn. https://learn.microsoft.com/en-us/windows-hardware/drivers/driversecurity/threat-modeling-for-drivers

## Editorial and verification record

The Microsoft primary documentation was checked on 2026-12-02 for STRIDE terms and DFD workflow. The hypothetical issue-tracker scenarios were reasoned through but not executed. The figure is original. No real system's controls were independently tested. Technical review remains pending; risk rankings must be established for a particular system rather than inferred from a category name.
