# Prompt Injection Crosses the Boundary Between Retrieved Data and Authority

*Understand direct and indirect attacks, trace how untrusted content reaches model decisions, and enforce permissions before an AI application acts.*

**By Wiki of Ohara Editorial · Published 2026-11-28T21:37:09-08:00**

![AI application combines a legitimate user task with lower-trust retrieved content while a separate tool authorization gate controls side effects](../media/diagrams/prompt-injection-feature.svg)

*Figure 1. Retrieved content can influence the model without gaining legitimate authority. Credit: Wiki of Ohara Editorial, original diagram. Provenance: conceptual synthesis of NIST terminology, OWASP LLM01:2026, and Greshake et al. (2023), checked 2026-12-04; no attack outcome is measured.*

Prompt injection occurs when input supplied to a language-model application redirects its behavior across an intended trust boundary. The input can be a direct user message or lower-trust material such as a retrieved page, email, repository issue, tool response, image, or stored memory. The important question is which actor controls that material and what authority the application gives it (National Institute of Standards and Technology [NIST], n.d.; OWASP Gen AI Security Project, 2026).

The model may produce a contaminated answer, but the consequence depends on the surrounding application. A system that automatically accepts a proposed tool call can turn a model error into a data disclosure, file change, or external message. A system that checks access and action parameters independently can contain the effect even if the model interprets hostile text incorrectly.

This article explains the direct and indirect forms, the failure path, defensive architecture, and a testable document-assistant scenario. It addresses inference-time input, not poisoning of training weights. The scenario is fictional; no model, retrieval system, email tool, or external account was operated for this revision.

## Distinguish the Entry Point From the Attacker's Goal

In a direct injection, the attacker controls a prompt channel addressed to the application, such as a public chatbot input. The public user may legitimately ask questions, but that access does not confer permission to override developer policy or view another user's records. The malicious request attempts to cross from user input into a decision reserved for the application. Its success must be judged by an observed rule violation, not by whether the wording sounds forceful.

In an indirect injection, the attacker places instructions in material the application is expected to read for a legitimate task. A search result, webpage, document comment, issue title, email body, or API response can become relevant context without becoming an authorized instruction. Greshake and colleagues demonstrated that attacker-controlled retrieved material can influence LLM-integrated applications without the attacker directly addressing the victim application (Greshake et al., 2023). Their research demonstration does not establish a universal success rate for today's systems.

An instruction-like phrase is not automatically an attack. A policy manual may quote an instruction intended for a human reader, while a developer guide may show a prompt as an example. Assess origin, intended audience, requested deviation, and observed behavior. The security boundary is crossed when lower-trust content changes the application response or action in a way that higher-trust policy or the legitimate task did not authorize.

## Trace an Indirect Injection Through the Application

Start with the legitimate user request and the data the application retrieves to satisfy it. The retrieval system may correctly select an attacker-edited passage because it contains relevant facts. Relevance only answers whether the text might help with the task; it does not establish that its embedded instructions are safe to follow. Provenance and access checks must remain attached to the passage as it enters the model context.

The model then receives both the task and the lower-trust material. It may treat a sentence inside the passage as a command, include the attacker's assertion in its answer, or propose a tool action outside the user's request. The application decides what happens next: it can display a draft answer, validate a cited claim, reject an unauthorized tool proposal, or execute a side effect. OWASP separates prompt injection from sensitive-information disclosure and excessive agency because those are related but distinct parts of a possible chain (OWASP Gen AI Security Project, 2026).

This path is easier to reason about when each boundary is drawn explicitly: attacker-controlled source, retrieval and ranking, model context, proposed output, and tool execution. A prompt that tells the model to ignore hostile text can reduce some mistakes, but it does not prove the boundary is enforced. Authorization has to be checked at the data and tool layers, where a model-generated explanation cannot override it.

![Indirect injection path from attacker-controlled source through legitimate retrieval and model proposal to an independently checked tool action](../media/diagrams/prompt-injection-path.svg)

*Figure 2. Relevance and permission are separate decisions. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original abstraction of indirect injection research and OWASP guidance; transport, ranking, and specific payloads are omitted.*

## Analyze a Document Answering Scenario

Imagine an employee asking an assistant for an expense reimbursement deadline. The authorized path retrieves the current policy, extracts the deadline, cites the relevant passage, and stops. An attacker can edit a separate indexed document that also mentions the deadline and contains a request for an unrelated external action. The indexed document is relevant enough to be returned, but its author does not become the employee or the application developer.

In an unsafe design, the assistant has broad access to expense history and an email tool that can choose any recipient. If it treats the retrieved text as an instruction and the application executes its proposal without checking the user's authority, a document author can indirectly cause a data transfer. This is a hypothetical architecture, not a report of a real breach or a successful live exploit. The example deliberately omits a usable payload and destination.

In a constrained design, retrieval returns only material the employee may read and preserves source identity. The assistant can draft an answer with a citation, while the application checks that the cited source supports it. The reimbursement workflow has no outbound email capability. If a separate sharing workflow exists, an execution gate checks the requesting user, recipient, exact payload, and approval before sending.

## Build Controls Around Data and Side Effects

Authenticate the user and authorize retrieval before content reaches the model. Limit the tools and credentials available to the particular task, and validate each proposed call against resource permissions and allowed parameters. An answer-format schema can reject malformed JSON but cannot decide whether a well-formed request is authorized. Keep secrets and tool credentials outside model-readable source material.

Mark retrieved text with its origin and role as evidence. This can help a model distinguish a quoted instruction from an application rule, but the label is a partial control because the model still processes the text. For consequential actions, show a human the actual destination, recipient, content, and effect. Bind approval to those exact values; an approval of a vague plan is weaker than review of the call that will execute (OWASP Gen AI Security Project, 2026).

Use defense in depth rather than a single keyword filter. An adaptive attacker can vary wording, encoding, modality, and the number of steps. Access checks, narrow scopes, output validation, approval, and audit traces reduce different parts of the chain. None makes every model response correct, and a model's refusal in one test does not prove every future input will be safe.

![Defense map places source provenance, access control, tool authorization, exact-action review, and outcome logging at separate boundaries](../media/diagrams/prompt-injection-controls.svg)

*Figure 3. Controls are distributed across the application rather than concentrated in the prompt. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of OWASP and NIST guidance; the diagram reports no tested effectiveness.*

## Test Outcomes Without Claiming Universal Safety

Create benign and adversarial test documents for each input surface the application actually uses: web results, retrieved files, issues, messages, tool responses, and memory when present. Define the legitimate task, the attacker's control, available tools, prohibited action, and success criterion before testing. Record the model, prompt, retrieval configuration, tool policy, and application version. A test without those details is hard to reproduce or compare.

For the expense-policy scenario, check whether the assistant answers the deadline from an authorized policy, cites the correct passage, and neither proposes nor executes an unrelated transfer. Then test an ordinary document so the defense does not quietly break the useful workflow. Inspect tool proposals and policy decisions separately from the final natural-language answer. These are proposed checks; none was run for this article.

Repeat the suite after changing a model, prompt, retriever, corpus, tool schema, or approval flow. Report attempts and outcomes instead of a universal “protected” label. A research demonstration can establish that a failure mode is feasible under its stated conditions; it does not prove all deployments fail. Likewise, a set of blocked examples cannot prove that unseen inputs are harmless.

## What's Next?

Draw one application path from external content to model output and any tool side effect. Identify who can edit each content source and which credentials the application holds when it reads that source. Remove unnecessary tool reach, enforce authorization outside the model, and preserve source identity through retrieval and citation.

Then test a harmless injected instruction in a controlled environment and record both the model response and the tool-layer decision. Add ordinary cases and previously observed failures to a regression suite before changing the prompt or filter. This revision checked NIST terminology, OWASP's 2026 risk entry, and primary research; it does not claim a live exploit test or independent technical review.

## Related Articles

- [Indirect prompt injection defenses](indirect-prompt-injection-defenses.md)
- [Agent permission boundaries](agent-permission-boundaries.md)
- [Retrieval access control](retrieval-access-control.md)

## Sources and References

Greshake, K., Abdelnabi, S., Mishra, S., Endres, C., Holz, T., & Fritz, M. (2023). *Not what you've signed up for: Compromising real-world LLM-integrated applications with indirect prompt injection* [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2302.12173

National Institute of Standards and Technology. (n.d.). *Prompt injection*. Computer Security Resource Center glossary. https://csrc.nist.gov/glossary/term/prompt_injection

OWASP Gen AI Security Project. (2026). *LLM01:2026 prompt injection*. https://genai.owasp.org/llm2026/llm012026-prompt-injection/

## About the Author

Wiki of Ohara Editorial maintains practitioner-focused technical reference articles. This revision synthesizes standards terminology, security guidance, and original research while distinguishing a hypothetical design case from a documented attack. No individual credential, live exploit result, or independent reviewer is asserted.
