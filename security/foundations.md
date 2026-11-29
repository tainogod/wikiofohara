# Security foundations

> **Last updated:** 2026-11-29 11:08 UTC

Security protects systems and information against unwanted disclosure, alteration, and loss of availability. These are often called **confidentiality, integrity, and availability**.

## Core concepts

- **Asset:** something worth protecting, such as data, service, or reputation.
- **Threat:** a potential cause of harm; **vulnerability:** a weakness that could be exploited.
- **Risk:** the combination of plausible harm and its likelihood, assessed in context.
- **Authentication:** establish identity; **authorization:** decide what that identity may do.
- **Least privilege:** grant only the access needed for a task.
- **Defense in depth:** use multiple controls so one failure is not decisive.

## Everyday controls

Inventory assets and owners, patch supported software, use strong authentication, separate privileges, protect secrets, log relevant events, back up data, and practice recovery. No checklist eliminates all risk; controls should match the system and threat model.

**Practice:** Choose one application. Identify its valuable data, likely threats, three trust boundaries, and the person responsible for response.

## Assets, threats, and controls

Security protects information and systems against failures of confidentiality, integrity, and availability. The same incident can affect all three: stolen credentials expose data, permit unauthorized changes, and can be used to disrupt a service. Begin with assets and business processes, then identify who can affect them, how they connect, and what evidence would show a failure. A threat is a possible cause of harm; a vulnerability is a weakness that could be exploited; a control reduces likelihood or impact. These terms should not be used interchangeably.

Controls operate at several layers. Authentication establishes an identity, while authorization decides what that identity may do to a resource. Encryption protects data under specified conditions, but it does not prevent an authorized user from sending the wrong file. Backups support recovery but do not prevent an attacker from reading the original. Logging can reveal an incident but may also collect sensitive data. A good design combines controls with distinct failure modes and tests whether they work in the deployed path (NIST, 2020).

## Trust boundaries and least privilege

A trust boundary separates components or actors with different authority. A public web form, internal API, administrator console, and database all require different checks. Data crossing a boundary should be validated according to its use. Give service accounts the narrowest rights needed and protect their credentials. NIST's zero-trust architecture emphasizes authenticating and authorizing access to resources rather than trusting a request merely because it originated inside a network (Rose et al., 2020).

For an AI application, the model and retrieved content do not create new authority. A document can provide evidence, yet its text cannot approve a tool call. The [AI threat modeling](../articles/ai-threat-modeling.md) and [prompt injection](../articles/prompt-injection.md) articles describe these boundaries in detail.

## Measure and respond

Controls require operational evidence. Test backup restoration, review access grants, inspect patch status, and exercise an incident response plan. Define who receives an alert, who can contain the system, and who makes a recovery decision. After an incident, preserve the timeline and distinguish confirmed facts from hypotheses. The [defensive operations](defensive-operations.md) article covers detection and response.

## Worked control review

Take a file-sharing application as an example. A user authenticates, selects a file, and sends a link. The security review asks whether the sender is allowed to read the file, whether the recipient is allowed to access it, whether the link expires, and what happens if the sender later loses access. Encryption in transit protects the transfer, but it does not answer these authorization questions. Test with an allowed account, a denied account, a revoked account, and an expired link. Keep a log of the decision without logging the file contents.

A control inventory should identify who owns each check and how it is verified. “Access control implemented” is too vague if a background export path bypasses the check used by the web interface. Trace every path that can read or change the asset. Review the control after adding a new API, integration, or automation. This same method applies to AI tools that fetch documents or send output to another system.

## Failure modes of common controls

A password and a second factor reduce some account-takeover paths, but a stolen active session may bypass a fresh login challenge. A firewall rule limits a route, but it does not validate what an authorized service sends over that route. A backup permits restoration, but an attacker who can alter or delete the backup may defeat recovery. For each control, identify its assumption and test a case that challenges it. Combine prevention, detection, and recovery so the organization can respond when one layer fails.

Security work also requires maintenance. Permissions accumulate as teams and services change. Software versions age and dependencies acquire vulnerabilities. Review grants, patch status, and recovery procedures on a schedule and after significant architecture changes. The goal is a controlled operating process with visible evidence, not a one-time checklist.

## References

National Institute of Standards and Technology. (2020). *Security and privacy controls for information systems and organizations* (SP 800-53 Rev. 5). https://doi.org/10.6028/NIST.SP.800-53r5

Rose, S., Borchert, O., Mitchell, S., & Connelly, S. (2020). *Zero trust architecture* (NIST SP 800-207). https://doi.org/10.6028/NIST.SP.800-207

[← Index](../README.md) · [Defensive operations →](defensive-operations.md)
