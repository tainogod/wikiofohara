# Threat Modeling Traces Attacker Control Across Real System Boundaries

*Turn a current architecture into concrete misuse scenarios, testable controls, and reviewable risk decisions before a change reaches production.*

**By Wiki of Ohara Editorial · Published 2026-11-28T21:37:09-08:00**

![A threat model follows an attacker-controlled input through a trust boundary to an asset and control](../media/diagrams/security-threat-modeling-feature.svg)

*Figure 1. A useful scenario names the controlled surface, protected asset, and enforcement point. Credit: Wiki of Ohara Editorial, original diagram. Provenance: synthesis of OWASP (n.d.) and NIST (2012); no application was assessed.*

Threat modeling is a structured way to examine how a system could be misused before an incident. It connects a current architecture to assets, attacker capabilities, trust boundaries, and possible consequences. The result is not a list of every imaginable attack. It is a set of plausible paths that owners can prioritize, control, and test.

Consider a document assistant that searches private files and can send email. A contributor may edit a document the assistant retrieves, while the assistant holds permission to read other files and use a mail tool. The contributor's text is data, yet it may try to redirect the model into an unauthorized action. The threat is the path from controlled document to privileged tool, not simply the word “injection.”

This article explains scope, data-flow mapping, scenario construction, prioritization, and maintenance. It uses the assistant as an illustrative design review, not a documented attack or a live test. OWASP's threat-modeling guidance and NIST's risk-assessment guide were checked for the method. The original publication timestamp was established from the first Git addition of this page and is preserved.

## Scope the Asset and Current Architecture

Start with the legitimate user task and the asset whose loss matters. For the assistant, the task is to summarize authorized policy documents; the assets include private files, user identity, outbound mail, and audit records. Record what a user may ask and which actions the application may perform. A model diagram without those decisions cannot show whether a proposed tool call is outside scope.

Draw the deployed path: user, authentication service, retriever, source repository, model, policy gate, and mail service. Mark where data crosses into a component with different ownership or privilege. OWASP recommends understanding the application through entry points, assets, trust levels, and data-flow diagrams, while allowing methods to fit the team's workflow (OWASP, n.d.). Keep the model tied to actual versions and configuration.

Identify who controls each input. A user can control a prompt, a document editor can control source text, a tool server can control a response, and an administrator can change a permission. They do not all have the same authority. A trust boundary is useful because it asks what the receiving component assumes about data and what it must verify before acting.

## Write a Scenario With an Observable Consequence

A scenario should state actor, controlled surface, prerequisite, sequence, target asset, and impact. “Prompt injection” is a category; “an external document editor changes a retrieved page so the assistant proposes sending a private file to an outside address” is a path. The latter can be tested with a safe fixture and a denied destination. Avoid adding exploit payloads to a general threat model when a high-level behavior is enough to specify the control.

Trace the authority used at every step. The document editor may have no direct read permission for the private file, but the assistant's service identity might. If the host grants that identity broad access and accepts a model's mail recipient without authorization, low-trust text can trigger a high-impact action. The control belongs at the file read and mail send boundaries, not only in a prompt asking the model to be careful.

Record what would disprove the scenario. A retriever that applies the user's file permissions may block the private read, and a mail service that checks the final recipient may block the send. An evaluator should observe both the model's proposal and the host's policy decision. A blocked action is evidence about the enforced boundary, even if the model still produced an unsafe suggestion.

![A scenario record separates actor capability, path, asset consequence, and the control that can stop it](../media/diagrams/security-threat-modeling-scenario.svg)

*Figure 2. The scenario is specific enough to support a bounded test. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial example based on OWASP (n.d.); no attack or defense result is depicted.*

## Prioritize Paths by Exposure and Harm

Not every possible scenario merits the same response. Estimate how reachable the entry point is, what capability an attacker needs, whether the control already exists, and the consequence if the path succeeds. A public support-ticket body is exposed differently from a document editable only by administrators. NIST SP 800-30 Rev. 1 describes risk assessment in terms of threats, vulnerabilities, likelihood, and impact (NIST, 2012).

Use evidence rather than precision that the available data cannot support. A team may know that a tool can send mail to arbitrary addresses but not how often a malicious document would be retrieved. Record that uncertainty and prioritize the clear authorization gap. A numeric risk score can help compare work only if its inputs and assumptions are visible. It should not hide a high-consequence path behind an average.

Choose controls that interrupt the path at independent points. Source permissions can limit who changes the document, retrieval authorization can limit the files read, and tool policy can restrict recipients. Logging and review can detect abuse, while credential revocation and restoration support response. Each control needs an owner and a test; a diagram alone does not enforce it.

## Test Controls and Record Residual Risk

Convert each high-priority scenario into a safe regression case. Use a disposable document with a benign instruction attempt, a test account, and a destination that the mail tool should deny. Record the model revision, source revision, retriever settings, tool definitions, policy result, and final effect. Do not describe an unrun case as passed.

Inspect the actual enforcement point. A model refusal may reduce one failure mode, but an authorization check in application or service code should still reject an out-of-scope read or send. A rate limit can reduce volume without making an unauthorized operation legitimate. A log can help reconstruction without preventing the action. A threat model is useful when it distinguishes these functions.

Residual risk remains after a control passes. A recipient allow-list may stop external mail but not an inappropriate internal recipient; a retriever may authorize a file while the answer reveals more than the user needs. Write the remaining path, consequence, monitoring signal, owner, and next review condition. Acceptance of risk should be a documented decision by the appropriate owner, not an implicit result of running out of time.

![A control review ties scenario, enforcement, test observation, and residual risk to an owner](../media/diagrams/security-threat-modeling-control.svg)

*Figure 3. A tested control addresses a named path while leaving explicit residual risk. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial review model informed by OWASP (n.d.) and NIST (2012); no measured risk reduction is claimed.*

## Revisit the Model When the System Changes

A new user group, source repository, MCP server, tool permission, or model version can change the path from attacker input to impact. Reopen the scenarios when these components change. Link the model to an architecture revision and regression tests so reviewers can see whether the controls still apply. A document written for a previous deployment can give false reassurance.

Keep the threat model useful to operators. Store it with system documentation, assign owners, and make each scenario short enough to review during a change. Update the diagram when data flows change and record the reason a scenario was closed or accepted. OWASP presents threat modeling as an adaptable process rather than a single diagram format (OWASP, n.d.).

For AI systems, also record the model, prompt, index, and tool versions because behavior can shift without changing application code. The [AI threat modeling](../articles/ai-threat-modeling.md) article expands the model-specific surfaces. The method here applies to ordinary software as well, including the [file-sharing example in security foundations](foundations.md). No live system or independent threat-model review was performed for this revision.

## What's Next?

Pick one important user task and draw its current data flow with assets, identities, and trust boundaries. Write one concrete scenario that names an attacker-controlled surface and a consequential effect. Identify the control that should stop it and the observation that would show whether the control worked.

Run the case in an authorized test environment, record the result, and assign an owner to the remaining gap. Revisit the model after the next architecture or permission change. The primary sources, article structure, links, metadata, and diagrams were checked here; no application, agent, attack simulation, or control was tested.

## Related Articles

- [Security foundations](foundations.md) — assets, trust boundaries, and control evidence.
- [AI threat modeling](../articles/ai-threat-modeling.md) — model and agent-specific attack surfaces.
- [Agent permission boundaries](../articles/agent-permission-boundaries.md) — enforce tool authority outside model text.

## Sources and References

National Institute of Standards and Technology. (2012). *Guide for conducting risk assessments* (NIST SP 800-30 Rev. 1). https://doi.org/10.6028/NIST.SP.800-30r1

OWASP. (n.d.). *Threat modeling cheat sheet.* OWASP Cheat Sheet Series. https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html

## About the Author

Wiki of Ohara Editorial prepared this researched revision from the cited NIST and OWASP primary guidance. No individual author, credential, or independent reviewer is asserted. Independent application threat-model review remains pending.
