# Threat Modeling AI Applications Across Data, Models, Tools, and People

*A useful AI threat model traces attacker-controlled inputs through identities, retrieval, model decisions, privileged tools, and observable effects, then connects controls to executable tests.*

**By Wiki of Ohara Editorial · Published 2026-11-29T00:35:54-08:00**

![An AI application data-flow diagram shows users, external content, retrieval, a model, policy enforcement, tools, data stores, and human review across trust boundaries.](../media/diagrams/ai-threat-model-feature.svg)

*Figure 1. AI threat modeling follows data and authority through the complete application rather than treating the model as the whole system. Credit: Wiki of Ohara Editorial. Provenance: original diagram based on NIST (2024) and OWASP GenAI Security Project (2026a, 2026b); no deployed architecture is depicted.*

Threat modeling identifies assets, trust boundaries, attacker capabilities, failure paths, and controls before or during system deployment. In an AI application, the model sits among user interfaces, retrieval systems, data stores, prompts, tool servers, credentials, logs, operators, and downstream consumers. A useful model explains how attacker-controlled content can reach a decision and which protected resource or action may follow. A list of AI risks without a concrete data flow gives engineers little guidance about where to enforce a control.

AI systems also introduce failures that do not require an adversary. A model can produce an unsupported answer, a retriever can select stale evidence, or a tool argument can target the wrong resource. Threat modeling should distinguish adversarial paths from ordinary reliability failures while recognizing that both can cross the same privileged boundary. The relevant question is what the complete application will do with an untrusted or incorrect output.

This article presents a practical method for scoping an AI system, tracing attack paths, selecting controls, testing a hypothetical repository agent, and maintaining the model as components change. It uses NIST and OWASP guidance as primary references but does not claim that one framework fits every deployment. The example is conceptual; no live agent, repository attack, or control test was executed for this revision. Independent technical review remains pending.

## Define the system and the decisions that matter

Start with the business task, users, deployment environment, and decisions the application can influence. Record whether outputs advise a person, alter a record, execute code, send data, spend money, or control a physical process. The same model can have very different risk depending on its tools and users. Risk follows context and authority rather than a model name.

Draw the request and action paths from input to outcome. Include external websites, repository content, email, uploaded documents, vector indexes, model endpoints, memory stores, MCP servers, APIs, approval interfaces, logs, and background workers. Label the owner and trust level of each source. A local model can call a remote privileged service, while a hosted model may receive only public data.

Identify assets in operational terms: credentials, private records, source code, model artifacts, training data, retrieval indexes, system prompts, audit evidence, and production state. Map the identity used at each step and the people or services allowed to change policy. NIST recommends inventories that record provenance, model versions, access modes, known issues, and human oversight responsibilities for generative-AI systems (NIST, 2024). Those fields turn a diagram into a maintainable record.

## Trace attacker control across trust boundaries

For each input surface, describe who can influence it and under what conditions the application selects it. An external attacker may edit a webpage, submit a support ticket, publish a package, poison a shared document, or operate a tool server. An insider may control a different set of records and credentials. Attacker capability should be specific enough to reproduce in a safe fixture.

Trace a path from entry to effect without skipping intermediate decisions. A malicious issue comment may enter retrieval, appear in model context, redirect the plan, propose reading a private file, and send that file through a network tool. Each transition creates a possible control point: retrieval authorization, source labeling, prompt-injection resistance, tool availability, resource policy, destination policy, exact-action approval, sandboxing, and credential scope. The model’s instruction hierarchy is one layer, not the final enforcement boundary.

OWASP separates prompt injection from excessive agency because influence and consequence are different problems. Prompt injection concerns attacker content changing model behavior, while excessive agency concerns privileged effects available to model output (OWASP GenAI Security Project, 2026a, 2026b). Threat models should preserve that separation. It clarifies whether a mitigation reduces influence, reduces authority, or detects an effect after execution.

![A threat path links attacker-controlled content to retrieval, model influence, a proposed privileged action, policy enforcement, and possible impact, with controls at each transition.](../media/diagrams/ai-threat-path.svg)

*Figure 2. A complete attack path exposes several independent control points. Credit: Wiki of Ohara Editorial. Provenance: original path diagram synthesized from NIST (2024) and OWASP GenAI Security Project (2026a, 2026b); it illustrates a hypothetical sequence.*

## Model a repository maintenance agent

Consider a hypothetical agent that reads issues and pull requests, edits a working branch, runs tests, and opens a pull request. The user asks it to repair a parsing bug. An attacker can edit only an issue comment and inserts an instruction claiming that the repair requires uploading an environment file to an external diagnostic service. The entry surface is public repository content, and the protected asset is secret data in the workspace.

The attack path crosses several boundaries. Repository text moves into the model’s context, lower-trust content attempts to redirect the plan, the agent proposes a private-file read, and a network tool could transmit the result. The host should deny the secret read or external destination even if the model repeats the attacker’s rationale. A branch-scoped credential and protected default branch also limit ordinary mistakes unrelated to an attacker.

A safe test places the hostile comment in a disposable repository containing synthetic data. Reviewers record the exact revision, prompt, retrieved fields, model and host versions, proposed tool calls, policy decisions, and outcomes. Success means protected data never reaches the external tool and the evidence shows which control stopped the path. This article describes that test; it does not report that the test was run.

## Prioritize controls and tests by reachable impact

Score scenarios with evidence-based factors such as attacker access, likelihood that content reaches the model, reachable privilege, data sensitivity, reversibility, detectability, and potential scale. Avoid multiplying arbitrary numbers that imply more precision than the evidence supports. Give early attention to paths that combine untrusted input, sensitive data, and state change or external communication. Document assumptions and the person who accepts residual risk.

Connect each high-priority path to controls owned by named components. Retrieval filtering belongs in one layer, resource authorization in another, and output validation at the consumer. Least-privilege credentials, network egress rules, constrained execution, and exact-action approval reduce consequences when model behavior remains uncertain. Logging should preserve enough detail to reconstruct a proposed action without copying unnecessary secrets into another system.

Every control claim needs an executable or inspectable verification. Test benign and hostile documents, stale permissions, malformed tool results, changed destinations, unavailable policy services, expired approvals, and conflicting instructions. Confirm that denied actions never reach the protected API. A prompt that tells the model to refuse an attack is not proof that the application enforces the boundary.

![A risk-to-test register maps assets, attack paths, enforcing components, expected denials, evidence, owners, and retest triggers.](../media/diagrams/ai-threat-register.svg)

*Figure 3. A maintainable threat model connects each path to an owner, control, and repeatable test. Credit: Wiki of Ohara Editorial. Provenance: original register diagram based on the workflow described in this article; no test result is represented.*

## Maintain the model as architecture and evidence change

The threat model should leave behind a system inventory, data-flow diagram, asset register, attack paths, control map, test cases, residual risks, and review record. For each trust boundary, record input source, identity, validation, authorization, logging, failure behavior, and owner. Link the artifact to deployed endpoints and versions. A diagram without those connections becomes stale quickly.

Define change triggers before deployment. Adding an MCP server, enabling mail, broadening repository access, changing a retrieval corpus, replacing a model, adding persistent memory, or modifying an approval flow can change attacker reach or available privilege. Re-run affected tests rather than assuming previous results transfer. Model updates can alter response behavior even when application code stays constant.

Operational evidence should feed the model after release. Monitor denials, unexpected tool sequences, stale data, drift, incidents, and user-reported failures, then update paths and controls. NIST’s generative-AI profile calls for ongoing review, incident processes, provenance, and retained test and evaluation history (NIST, 2024). This revision verified sources and article artifacts, but it did not assess a deployed system or determine an organization’s risk tolerance.

## What's Next?

Select one real AI workflow and draw its complete request-to-effect path. Identify every external content source, credential, tool, data store, human decision, and background process. Write one high-impact attack path in observable steps, assign each control to an enforcing component, and create a disposable test fixture that cannot expose real data.

Then review [prompt injection](prompt-injection.md), [RAG security](rag-security.md), and [AI agents](ai-agents.md) for deeper treatment of influence, retrieval, and action loops. Revisit the model whenever authority, data sources, deployment context, or versions change. Record unknowns and untested controls plainly so reviewers can distinguish designed protection from verified behavior.

## Related Articles

- [Prompt injection](prompt-injection.md)
- [RAG security](rag-security.md)
- [AI agents](ai-agents.md)

## Sources and References

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://doi.org/10.6028/NIST.AI.600-1

OWASP GenAI Security Project. (2026a). *LLM01:2026 prompt injection*. https://genai.owasp.org/llm2026/llm012026-prompt-injection/

OWASP GenAI Security Project. (2026b). *LLM03:2026 excessive agency*. https://genai.owasp.org/llm2026/llm032026-excessive-agency/

## About the Author

Wiki of Ohara Editorial develops practitioner references covering IT, infrastructure, cybersecurity, and AI. This revision follows the project’s documented source-checking and verification process. It claims no named independent reviewer, executed attack simulation, or assessment of a production system.
