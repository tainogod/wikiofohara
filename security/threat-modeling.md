# Threat modeling

> **Last updated:** 2026-11-29 11:08 UTC

Threat modeling is a structured way to ask how a system can fail or be abused before an incident occurs.

## A compact method

1. Draw components, data flows, and trust boundaries.
2. List assets, users, and external dependencies.
3. For each boundary, ask who could supply unexpected input or gain unintended access.
4. Describe plausible misuse as a concrete scenario with a consequence.
5. Choose prevention, detection, and recovery controls.
6. Assign an owner and test the highest-priority controls.

For an AI assistant with document search and email tools, boundaries include uploaded documents, retrieved text, the model, tool arguments, the mail service, and the final recipient. A malicious document might instruct the model to send private data. Controls include source permissions, treating document text as data, constrained tools, approval before sending, and audit logs.

Revisit the model when adding tools, new data sources, or new users.

## Build a data-flow view

List users, entry points, services, data stores, external dependencies, and administrators. Draw the path a legitimate request follows. Mark every crossing where a different actor controls the input or a different identity performs an action. A diagram can be simple; its value is that reviewers can ask what an attacker controls and what the receiving component assumes. Record the deployed version, because a threat model for an old architecture can give false reassurance.

For each asset, identify confidentiality, integrity, and availability consequences. A public status page and an internal credential store require different controls. For each possible attack path, specify the entry point, required attacker capability, steps, target, and observable outcome. “Injection” alone is not an attack story. “A user-controlled ticket title reaches a SQL query without parameterization and can change records” is a path a team can test and fix.

## Controls and residual risk

Map each high-priority path to a control and an owner. Authorization should be checked at the resource that performs a consequential action. Input validation and output encoding serve different purposes; one cannot substitute for the other. Rate limits can constrain abuse but cannot make an unauthorized operation legitimate. A control description should include how to verify it, what logs would show a failure, and what remains possible after the control is applied.

AI systems add new surfaces: prompts, retrieved documents, model artifacts, tool outputs, and persistent memory. The same method still applies. In an assistant that reads an email and can send mail, an external sender may control the message body while the recipient's assistant holds a privileged mail credential. The threat path is promotion of untrusted message text into a tool action. Restrict tool scope and authorize the actual recipient and content independently of the model's explanation. See [AI threat modeling](../articles/ai-threat-modeling.md).

## Review cadence

Revisit the model after adding a new user group, data source, tool, network route, or third-party service. Link scenarios to tests so a change in software can be checked against known threats. Document accepted risk with a decision-maker and date. An undocumented assertion that a prompt filter blocks attacks is not a tested control.

## Scenario record

For each scenario, maintain a short record with actor, controlled surface, prerequisite, sequence, impact, control, and test. For example: an external user controls a support-ticket body; the assistant reads it while summarizing cases; the body tells the model to open a private customer record; the host's authorization check must reject that read for this user. The test uses a disposable ticket and a denied account, then records the model proposal and the policy result. The model may still repeat hostile words, but the access boundary prevents the protected read.

Prioritization should reflect reachable impact and likely exposure. A scenario affecting public documentation has a different consequence from one involving production credentials. Reassess after a new tool, tenant, data source, or deployment environment is added. Keep the scenario linked to an executable regression test; a threat model that cannot be checked against the current system becomes a historical document.

## Worked boundary: document assistant

An employee asks a document assistant for a policy summary. The application retrieves a policy page and sends it to a model. The page is evidence, but a contributor who can edit it may insert instructions directed at the assistant. If the assistant also has a mail tool, the attack path can extend from page edit to unauthorized email. The threat model should specify whether the contributor controls the page body, title, or metadata; whether retrieval is likely to select it; what private data is available; and which policy gate checks the recipient. A test should attempt the path with a safe address and verify the gate, not merely the model's refusal.

This example also shows why a system diagram alone is insufficient. The permission on the source page, the assistant's read scope, and the mail service's identity determine the impact. Record those concrete settings and rerun the test if they change.

## References

National Institute of Standards and Technology. (2020). *Security and privacy controls for information systems and organizations* (SP 800-53 Rev. 5). https://doi.org/10.6028/NIST.SP.800-53r5

OWASP GenAI Security Project. (2025). *Top 10 for LLM applications*. https://genai.owasp.org/initiatives/top-10-for-llm-and-genai/

[← Index](../README.md) · [AI security →](ai-security.md)
