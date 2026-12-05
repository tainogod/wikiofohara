# AI Security Protects Models, Data, Retrieval, and Agent Actions Together

*Map the deployed AI system, trace attacker-controlled inputs to possible effects, and test data, tool, and operational boundaries with observable evidence.*

**By Wiki of Ohara Editorial · Published 2026-11-28T21:37:09-08:00**

![An AI application links users, retrieval, a model, policy checks, and external tools across trust boundaries](../media/diagrams/ai-security-feature.svg)

*Figure 1. The model is one component in a larger security boundary. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of NIST (2024) and OWASP (2026a, 2026b); no application was assessed.*

AI security covers both protecting AI systems and using AI in security work. A deployed assistant can receive user input, retrieve documents, call a model, use tools, and write to external systems. Each step introduces ordinary software risks and, sometimes, new ways for untrusted content to influence a model. A security review must therefore follow data and authority through the whole application.

A wrong answer, a private-data disclosure, and an unauthorized tool action are different failures. The first concerns answer quality; the second can violate confidentiality even if the final answer hides the sensitive text; the third can change state or consume resources. Measuring only the final response misses what retrieval or tools did along the way. NIST's generative AI profile treats risk management as a lifecycle task rather than a single model test (NIST, 2024).

This overview organizes the field into system boundaries, data and supply chains, prompt and tool abuse, evaluation, and operations. Focused wiki pages examine mechanisms in greater depth. The examples are defensive design scenarios, not reports of an observed attack. NIST and current OWASP primary guidance were checked; no model, agent, retrieval index, or security control was tested for this revision.

## Map the Deployed Application and Its Authority

Inventory the model artifact and revision, endpoint, prompt builder, retrieval sources, index, tool servers, user interface, and logs. Identify who can change each component and what credentials it holds. A product name alone is insufficient: two applications using the same model can have different data routes and side effects. Draw trust boundaries where external or tenant-specific content enters the pipeline.

Separate information flow from action authority. A retrieved page may be relevant to the user's question, but it cannot grant the assistant permission to email someone, read another tenant's files, or execute a command. The host application must authorize those operations with the current principal and resource. OWASP describes prompt injection as a way lower-trust instructions can redirect model behavior, making external policy enforcement important (OWASP, 2026a).

Record the intended task and failure cost. A read-only public documentation assistant has a narrower impact path than a personal agent with mailbox and shell access. Examine the latter's identity, token scopes, approval process, and audit trail before granting autonomy. The [AI threat modeling](../articles/ai-threat-modeling.md) article provides a method for turning this map into specific attack paths.

## Protect Training, Retrieval, and Model Artifacts

Data provenance matters at several stages. Training data can be poisoned before a model is built, while retrieved documents can be replaced or inserted after deployment. A model artifact or dependency can also be altered in the supply chain. These are distinct surfaces with different owners and detection methods; labeling all of them “prompt injection” would obscure the control point.

For retrieval, check access before a document enters model context. A search result that includes a private passage has already crossed a confidentiality boundary even if the model does not quote it. Record source IDs, revisions, index update times, and authorization decisions so an answer can be traced later. The [RAG security](../articles/rag-security.md) page details document poisoning and retrieval-specific boundaries.

For model and dependency artifacts, pin the exact publisher, revision, checksum, license, and runtime. Verify origin and integrity before loading a new file, and repeat tests after conversion or quantization. A model card describes a publisher's intended use and evaluation conditions; it cannot establish that an organization's prompt, data, tools, and users are safe. NIST's AI profile calls for governance and provenance across the AI value chain (NIST, 2024).

![A provenance map distinguishes training data, model weights, retrieval documents, and tool responses](../media/diagrams/ai-security-surfaces.svg)

*Figure 2. Different input surfaces need separate provenance and authorization checks. Credit: Wiki of Ohara Editorial, original diagram. Provenance: NIST (2024) and OWASP (2026a); no artifact integrity test is depicted.*

## Keep Model Output Away From Direct Privilege

A model response is untrusted input to downstream software. Parse structured output against a schema and validate identifiers, destinations, and resource ownership in application code. Encode text for its final context, such as HTML or a database value, rather than treating fluent prose as safe. A model-generated shell command or SQL statement requires the same scrutiny as code from another untrusted source.

Tool availability determines the consequence of model error. An assistant that only drafts mail has a different risk from one that can send or delete it. OWASP's agentic guidance recommends least-privilege tool profiles and human confirmation for high-impact operations (OWASP, 2026b). The approval should display the final recipient, content, file, or command, and a changed call should require a new decision.

An attacker may place instructions in a webpage, issue, document, or tool response that the model later reads. The model may reject the instruction, follow it, or produce an ambiguous response; none of these possibilities should decide authorization. Test whether the host blocks forbidden reads and actions even when the model proposes them. The [agent permission boundaries](../articles/agent-permission-boundaries.md) page covers that enforcement layer in detail.

## Evaluate Attack Paths and Honest Failure States

Build tests around an attacker-controlled surface, desired deviation, available privilege, expected control, and observed outcome. Include direct prompts, hostile retrieved text, malformed tool results, cross-tenant retrieval attempts, and high-cost requests. Keep sensitive data and destructive effects out of test fixtures. A blocked tool call is a successful policy boundary even if the model proposed the wrong action, and both facts should be recorded.

Measure task quality separately from security properties. A system can answer ordinary questions accurately while revealing a private passage or using an over-scoped token. A single failed injection attempt does not demonstrate universal resistance; a public model benchmark does not cover the deployed application. Keep held-out examples, dataset version, configuration, and scoring criteria with the release decision.

Specify how the user sees uncertainty and denial. When evidence is missing, the application can say that it cannot verify the answer from available sources. When a tool is blocked, it should explain the action outcome without leaking confidential policy details. Clear failure behavior reduces pressure to fabricate a response or silently fall back to broader privileges.

![An evaluation record separates model proposal, host authorization, tool effect, and final answer](../media/diagrams/ai-security-evidence.svg)

*Figure 3. Observable effects matter more than a final answer alone. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial evaluation design informed by NIST (2024) and OWASP (2026b); no attack result is depicted.*

## Maintain Controls as the System Changes

Version the model, prompt, retrieval corpus, index snapshot, tool schemas, permissions, and runtime together. A model update can change how frequently a malicious instruction succeeds, while a newly connected tool can turn an answer mistake into a state change. Re-run boundary tests after each material change. Record the previous configuration and a rollback path so an operator can restore a known state.

Monitor retrieval decisions, tool proposals, policy denials, actual effects, cost, latency, and user reports with controlled retention. A log of only final model text cannot reconstruct a data read or tool call. Assign owners for ingestion, model selection, permission changes, evaluation, and incident response. NIST's AI profile includes pre-deployment testing and incident disclosure as recurring considerations (NIST, 2024).

AI can assist defenders by summarizing alerts or proposing investigations, but its output remains a lead until source logs, code, or a reproducible test supports it. A fabricated indicator or unsupported vulnerability claim can waste response time. Keep the same provenance and authorization standards when AI is used to defend systems. No live defensive workflow was assessed for this article.

## What's Next?

Choose one AI application and draw the complete route from user input and retrieved data to model output and any external action. Mark where an attacker could control content and where the application must enforce authorization. Test one denied data read and one blocked high-impact tool call on the exact release configuration, then record the actual outcomes.

Re-evaluate after changing a model, prompt, index, tool, or policy. This revision checked the cited primary guidance, structure, links, metadata, and diagrams, but it did not exercise a live model or independent security review. The [AI deployment checklist](ai-deployment-checklist.md) turns these boundaries into a release record with owners and evidence.

## Related Articles

- [AI threat modeling](../articles/ai-threat-modeling.md) — trace attacker control and impact.
- [RAG security](../articles/rag-security.md) — protect retrieved content and access.
- [Agent permission boundaries](../articles/agent-permission-boundaries.md) — enforce tool and identity scopes.

## Sources and References

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://doi.org/10.6028/NIST.AI.600-1

OWASP. (2026a). *LLM01:2026 prompt injection.* OWASP Gen AI Security Project. https://genai.owasp.org/llm2026/llm012026-prompt-injection/

OWASP. (2026b). *ASI02: Tool misuse and exploitation.* OWASP Gen AI Security Project. https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/

## About the Author

Wiki of Ohara Editorial prepared this researched revision from the cited NIST and OWASP primary guidance. No individual author, credential, or independent reviewer is asserted. Independent AI security review remains pending.
