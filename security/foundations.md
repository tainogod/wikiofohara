# Security Foundations Connect Assets, Trust Boundaries, Controls, and Recovery

*Use a concrete service to distinguish threats from vulnerabilities, place controls where authority changes, and verify protection with operational evidence.*

**By Wiki of Ohara Editorial · Published 2026-11-28T21:37:09-08:00**

![An asset is protected by identity, authorization, detection, and recovery controls across trust boundaries](../media/diagrams/security-foundations-feature.svg)

*Figure 1. Controls address different paths to confidentiality, integrity, and availability loss. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of Pascoe et al. (2024) and Joint Task Force (2020); no system was assessed.*

Security protects information and services against unwanted disclosure, alteration, and loss of availability. These outcomes are often called confidentiality, integrity, and availability. An asset is something whose loss matters, such as a patient record, credential, production service, or recovery copy. The practical starting point is to identify that asset and the task it supports.

A threat is a possible source of harm, while a vulnerability is a weakness that may allow the harm to occur. A control reduces the likelihood or consequence of a specific path, but it has assumptions and failure modes of its own. For example, encryption can protect data in transit without deciding whether a recipient should receive it. A backup can support recovery without preventing the initial disclosure.

This article uses a file-sharing service to explain assets, trust boundaries, identity, layered controls, verification, and response. The scenario is illustrative, not an observed incident or product assessment. NIST's Cybersecurity Framework 2.0 and control publications were checked for the concepts below. No application, network, backup, or access policy was tested for this revision.

## Begin With Assets and Harm, Not Product Labels

Describe the file-sharing workflow before listing security tools. A user signs in, selects a file, grants access to another person, and later revokes the link. The assets include file contents, sharing permissions, audit records, and availability of the service. A breach of confidentiality could expose the file; an integrity failure could change its contents; an availability failure could prevent legitimate access.

Identify who can influence each step. A legitimate user, administrator, external recipient, service integration, or attacker with a stolen session has different capabilities. The same threat label can produce different risk when the data or permission path changes. Risk decisions therefore need the asset's importance, plausible access path, existing controls, and consequence, not merely a vulnerability score.

NIST CSF 2.0 organizes cybersecurity outcomes under Govern, Identify, Protect, Detect, Respond, and Recover (Pascoe et al., 2024). These functions are a useful map for deciding whether a control has an owner and an operating process. They are not a product checklist or proof that every asset has been secured. Translate each outcome into the specific file-sharing system and evidence that would demonstrate it.

## Put Checks at the Boundary Where Authority Changes

Authentication establishes an identity; authorization decides what that identity may do with a resource. When a user opens a shared link, the service should check the recipient, file, link state, and current policy. A successful login alone does not permit every file read. NIST SP 800-207 emphasizes access decisions at the resource boundary rather than automatic trust from a network location (Rose et al., 2020).

The public web interface, internal API, background export job, and database are separate paths to the same asset. If only the web page checks permission, an export worker may bypass it. Trace every path that can read, change, or transmit the file. Validate data according to its destination, and give each service identity only the rights needed for its task.

A link expiry or revocation is a state change that must reach every enforcement point. Test a valid recipient, a denied recipient, an expired link, and a formerly authorized recipient after revocation. Record the effective decision without logging the file contents. The test should use the deployed route, not just a unit-test mock that cannot observe a bypass in another component.

![A file-share decision checks sender, recipient, file, link state, and the current access policy](../media/diagrams/security-foundations-boundary.svg)

*Figure 2. A shared link is a request to evaluate current authority, not a permanent grant. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial authorization example informed by NIST SP 800-207; no access test was performed.*

## Combine Controls With Different Failure Modes

Strong authentication can reduce some account-takeover paths, yet a stolen active session may avoid a new login. A firewall can narrow network reachability, yet it does not validate the contents of an authorized request. Encryption protects a channel, yet a user can still send the wrong file to an allowed endpoint. Layered controls are useful when they interrupt different stages of a plausible attack.

Detection and recovery serve distinct purposes. An audit event may reveal an unexpected share, but it cannot undo a disclosure. A backup may restore deleted files, but it may contain the same unauthorized changes or be unavailable when needed. NIST SP 800-53 Rev. 5 provides families of access, audit, configuration, contingency, and incident-response controls for organizations to tailor (Joint Task Force, 2020).

Document the assumption behind each control. A backup depends on intact storage and a working restore process; a permission check depends on current identity and policy data; a detection depends on collected and reviewed events. Test at least one case that challenges each assumption. A control that exists in a design document but has not been exercised remains unverified in the deployed system.

## Measure Outcomes and Prepare a Response

Define what normal behavior looks like for the service and which events warrant investigation. For a shared file, useful audit fields include actor, file identifier, recipient, action, time, policy decision, and request ID. Retain enough context to investigate while limiting personal content in logs. A spike in shares is a lead, not proof of compromise, so a responder should compare the account, device, and expected work.

Assign owners for alerts, containment, and recovery before an event. If an account appears compromised, the responder may need to revoke sessions, disable links, preserve audit records, and assess whether files were accessed. Each action has a cost and should be recorded with the observation that justified it. Recovery includes verifying legitimate access after the suspicious path is closed.

Use exercises to test the plan. A tabletop can expose missing owners, while a controlled technical exercise can show whether a revoked link truly stops access and whether a backup can be restored. Record actual results, dates, and limitations. Do not claim that a service meets a security objective based on an unrun checklist or a vendor description.

![A security review ties each asset and attack path to control evidence, owner, and remaining gap](../media/diagrams/security-foundations-evidence.svg)

*Figure 3. Evidence connects policy language to observed system behavior. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial control-review model based on NIST CSF 2.0 and SP 800-53 Rev. 5; no measurement is depicted.*

## Revisit the Model as Systems and People Change

Permissions accumulate when teams, integrations, and service identities change. New APIs can create paths that did not exist in the original review. Recheck the asset map after a deployment, new sharing feature, provider change, or incident. A scheduled review is useful, but a material architecture change should trigger one immediately.

Security also applies to AI features attached to the service. A retrieval system that can read files needs the same current authorization checks as a normal application path. Instructions inside a retrieved document cannot grant the model authority to send it elsewhere. The [AI threat modeling](../articles/ai-threat-modeling.md) article traces those paths; the [defensive operations](defensive-operations.md) article covers detection and response.

Keep claims as narrow as the evidence. A tested denied-file read supports that route and configuration, not every endpoint or future version. A restored backup supports a particular data set and procedure, not guaranteed recovery from all failures. This article explains the method but reports no local security-control result or independent review.

## What's Next?

Choose one application and identify its most important data and user task. Draw three trust boundaries, list every path that can read or change the asset, and name an owner for each check. Test one allowed and one denied operation through the real deployed path, then record what happened.

Add a recovery check and a response owner for an unexpected access event. Review the result after the next significant application change. The primary NIST sources, article structure, internal links, metadata, and diagrams were checked for this revision; no application, policy, or backup was tested.

## Related Articles

- [Least privilege](../articles/least-privilege.md) — narrow access for users and services.
- [Zero trust architecture](../articles/zero-trust-architecture.md) — resource-level access decisions.
- [Defensive operations](defensive-operations.md) — investigate and respond to suspicious activity.

## Sources and References

Joint Task Force. (2020). *Security and privacy controls for information systems and organizations* (NIST SP 800-53 Rev. 5). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-53r5

Pascoe, C., Quinn, S., & Scarfone, K. (2024). *The NIST Cybersecurity Framework (CSF) 2.0* (NIST CSWP 29). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.CSWP.29

Rose, S., Borchert, O., Mitchell, S., & Connelly, S. (2020). *Zero trust architecture* (NIST SP 800-207). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-207

## About the Author

Wiki of Ohara Editorial prepared this researched revision from the cited NIST primary publications. No individual author, credential, or independent reviewer is asserted. Independent application security review remains pending.
