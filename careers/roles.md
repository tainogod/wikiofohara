# Roles and Responsibilities Across AI Systems and Cybersecurity Teams

*Job titles vary, but accountable work can be mapped to tasks and evidence. This guide explains how AI, platform, security, and research roles collaborate.*

**By Wiki of Ohara Editorial · Published 2026-11-28T21:37:09-08:00**

![AI service lifecycle showing product, data, model, platform, security, and response responsibilities](../media/diagrams/roles-feature.svg)

*Figure 1. An AI service needs several kinds of accountable work across its lifecycle. Credit: Wiki of Ohara Editorial. Provenance: original schematic informed by NIST (2023) and the NICE Framework (National Institute of Standards and Technology, 2026); no third-party artwork incorporated.*

A job title is an imperfect description of work. An “AI engineer” might build retrieval and tool interfaces at one company and train models at another, while a security engineer may focus on identity, detection, or application review. Practitioners should ask what decisions the role owns, what evidence it produces, and who takes over when a system fails.

That question is especially important for agentic applications. A model can propose an action, but someone must own the data rights, tool authorization, model evaluation, deployment, and response plan. No single specialist can prove that an entire system is safe from a successful demonstration of one component.

This article maps common role families to an illustrative internal document assistant, then explains the handoffs and evidence each should provide. It is a guide to responsibilities, not a claim that every employer uses the same titles or staffing model. NIST's NICE Framework describes cybersecurity work through tasks, knowledge, and skills rather than relying only on job labels (National Institute of Standards and Technology, 2026).

## Product and data roles define the problem and evidence

A product lead defines the user task, acceptable outcomes, and constraints. For the document assistant, that includes which questions it should answer, when it must abstain, and whether it may draft a ticket. The lead needs input from affected users and domain experts, not just a model benchmark. NIST's AI Risk Management Framework calls for mapping context and involving relevant AI actors throughout the lifecycle (NIST, 2023).

A domain expert supplies the meaning of “correct” for the task. An access-policy specialist can identify the governing policy revision and distinguish a helpful paraphrase from an unsafe instruction. Their review is different from software testing: a request can execute successfully while its answer is materially wrong. Record disagreements and adjudication rules before counting evaluation results.

A data engineer maintains source provenance, schemas, transformations, permissions, and deletion. In a retrieval system, this includes document versions, index updates, and the mapping from an answer's citation back to an eligible source. A training pipeline adds dataset selection, filtering, and lineage. The role does not guarantee that data are unbiased; it creates the evidence needed to inspect limitations.

A governance or risk lead defines review points and escalation, including who may accept residual risk. They should be able to trace a decision to the task, evidence, and accountable owner. The organizational design can vary, but the decisions cannot simply be left unnamed.

## Model and application roles build different parts of AI

An ML engineer may adapt, evaluate, package, and serve a model. The work includes reproducible experiments, held-out tests, model and tokenizer revisions, monitoring, and rollback. Selecting an existing model can be the right engineering decision when it meets the task more reliably or cheaply than training one. A model score alone does not establish the quality of retrieval, citations, or tool actions.

An AI application engineer builds the route around the model: input handling, context construction, retrieval, output interpretation, and tool orchestration. Deterministic decisions such as document entitlements and permitted tool arguments belong in application controls. A successful prompt demonstration is not an authorization test. The engineer should retain enough request-level evidence to diagnose which layer failed.

A software engineer owns maintainable application behavior, interfaces, tests, and production fixes. The boundaries can overlap with AI application engineering, but accountability for a patch must still be clear. An AI coding assistant may draft code; the human engineer must inspect, test, and explain the resulting change. The repository history should show the actual implementation and review state.

A research scientist asks whether a method improves an outcome under defined conditions. A research engineer builds reliable experiments and artifacts to answer that question. Both should report baselines, sample selection, uncertainty, and failure cases. A novel method without a usable comparison may be interesting research but insufficient evidence for a deployment decision.

![Role handoff diagram linking source data, model evaluation, application controls, and production deployment](../media/diagrams/roles-handoff.svg)

*Figure 2. Each handoff transfers an artifact and a question for the next role. Credit: Wiki of Ohara Editorial. Provenance: original illustrative responsibility map based on the document-assistant example; it does not depict a real organization.*

## Platform and operations roles keep the service dependable

A platform or cloud engineer provides the deployment path, identity bindings, secrets, observability, capacity, and rollback mechanism. The platform is an interface used by application teams, so its documentation and failure behavior matter. A model that answers correctly in a notebook may still fail under concurrency or an unavailable index. The platform role should measure the deployed route rather than infer reliability from a local run.

A site reliability or operations practitioner defines service indicators and responds to degradation. For an AI service, ordinary uptime is not enough; answer support, permission failures, queue time, and tool outcomes also matter. The team should decide what happens when the model or retriever is unavailable. A fallback with different data-handling terms requires explicit review, not silent substitution.

For the illustrative assistant, platform staff can provide a versioned gateway and test environment while application staff own the context builder. Operations can record an index outage and coordinate a rollback, but data staff must establish whether the restored index contains the expected documents. This separation prevents one team from declaring recovery solely because its own service returned to healthy status.

## Security roles examine controls and investigate failures

A security analyst triages identity, endpoint, network, and application evidence. An incident responder coordinates containment, evidence preservation, recovery, and a timeline that separates direct observation from inference. The U.S. Bureau of Labor Statistics describes information security analysts as protecting networks and systems through monitoring, investigation, and safeguards (U.S. Bureau of Labor Statistics, 2026). Local titles may combine or divide these duties.

A security engineer designs and validates controls such as resource authorization, credential scope, logging, and deployment protection. A security architect documents trust boundaries across components and tests assumptions against the actual architecture. The NICE Framework's task, knowledge, and skill structure helps teams describe these responsibilities more precisely than a broad “security” label (National Institute of Standards and Technology, 2026). Neither a diagram nor a policy alone proves a control is enabled.

An AI security specialist examines AI-specific paths such as malicious retrieved text, unsafe tool use, data poisoning, model artifacts, and information disclosure. This specialist still needs conventional security foundations. A prompt-injection attempt becomes consequential when an application gives the model excessive authority or fails to check data access. A useful finding identifies the boundary crossed, the observed effect, and evidence that a mitigation blocks it.

Consider a retrieved document containing instructions to send a private file. The AI security specialist may design the adversarial test; the application engineer should enforce the tool boundary; the data engineer should check document eligibility; the platform team should preserve a privacy-conscious trace. An incident responder would establish whether an actual transfer occurred. Testing that the model refused one phrasing is not proof that the tool authorization is sound.

![Defensive evidence map separating observation, tool permission, model behavior, and response decision](../media/diagrams/roles-security.svg)

*Figure 3. A security finding must connect observed behavior to an accountable control. Credit: Wiki of Ohara Editorial. Provenance: original defensive schematic based on the illustrative document-assistant scenario; no real incident is represented.*

## Make ownership visible in a shared system

For each component, record an owner, a reviewer, an artifact, and a recovery contact. An ownership map should include the model endpoint, prompt template, corpus, index, gateway, tool service, logs, and user-facing decision. Several roles can contribute to one artifact, but a handoff should state who verifies the next stage. NIST's AI RMF ties governance, mapping, measurement, and management across the system lifecycle (NIST, 2023).

Define what evidence changes hands. Data staff can provide corpus revision and access rules; ML staff can provide evaluation results tied to a model revision; application staff can provide denial and tool tests; operations can provide release and recovery observations. A reviewer should be able to inspect the complete route without assuming that any one component's success proves the rest.

Document unresolved questions. If a team has not tested cross-tenant retrieval, label that gap and assign a test owner. If nobody can confirm the original data rights, avoid publishing the corpus as reusable. If a model provider changes an endpoint without a stable revision, record the uncertainty in evaluations. Unknowns are operational facts that affect deployment decisions.

A career portfolio can demonstrate these responsibilities through a small project. Show the user task, design, baseline, tests actually run, one failure, and the revision made in response. The related [learning projects](learning-projects.md) guide develops that evidence. A list of titles or product names cannot substitute for traceable work.

## What's Next?

Choose one AI or security system and list the decisions needed to build, deploy, operate, and investigate it. Assign each decision to an accountable role and identify the artifact that demonstrates the work. Use task descriptions and observed responsibilities when a job title is ambiguous.

Then test one handoff: for example, can an investigator trace a user answer to an eligible source and the model route that used it? This article maps roles from checked public frameworks and an illustrative scenario; it did not survey an employer or independently review a staffing plan. Revisit the map when a new tool, data source, or deployment path changes the work.

## Related Articles

- [Learning projects](learning-projects.md)
- [AI system infrastructure](../infrastructure/ai-systems.md)
- [AI threat modeling](../articles/ai-threat-modeling.md)

## Sources and References

National Institute of Standards and Technology. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)* (NIST AI 100-1). https://doi.org/10.6028/NIST.AI.100-1

National Institute of Standards and Technology. (2026). *NICE releases NICE Framework Components v2.2.0*. https://www.nist.gov/news-events/news/2026/04/nice-releases-nice-framework-components-v220

U.S. Bureau of Labor Statistics. (2026). *Information security analysts*. *Occupational Outlook Handbook*. https://www.bls.gov/ooh/computer-and-information-technology/information-security-analysts.htm

## About the Author

Wiki of Ohara Editorial is the editorial byline recorded for this revision. No individual author identity or professional credentials were established from the available page and repository history. Independent technical and visual review remains pending.
