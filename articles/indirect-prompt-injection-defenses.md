# Indirect Prompt Injection Defenses Keep Retrieved Data Below Application Authority

*Label untrusted sources, limit tool permissions, and verify consequential actions in trusted code even when a model appears to understand instructions.*

**By Wiki of Ohara Editorial · Published 2026-12-01T12:07:27-08:00**

![A retrieved document enters an AI application as lower-trust data while a separate policy gate controls tool actions](../media/diagrams/indirect-prompt-injection-feature.svg)

*Figure 1. Source content can influence a model but cannot authorize a tool action. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of Greshake et al. (2023) and OWASP's 2026 prompt-injection guidance, checked 2026-12-03; no model was attacked.*

Indirect prompt injection occurs when an AI application encounters attacker-controlled instructions inside material it was supposed to treat as task data. A web page, issue body, email, search result, document, image-derived text, or tool response can carry such instructions. The attacker need not control the user's direct request. The attempt crosses a trust boundary when lower-trust content tries to redirect the model or its tools away from the authorized task (Greshake et al., 2023; OWASP GenAI Security Project, 2026).

The effect depends on the application's capabilities. A read-only assistant may produce a contaminated answer, while an agent with repository, mail, or browser tools may propose a side effect. A model's recognition of a boundary can help, but it cannot serve as the only enforcement point. The host application must decide which actions the user authorized and what arguments a tool may receive.

This article focuses on defensive architecture and verification for indirect injection. It explains source labeling, context handling, tool authorization, memory persistence, and safe tests. Its GitHub issue and policy-document examples are fictional and omit attack payloads. No model, retrieval system, or tool was exercised for this revision.

## Identify the Lower-Trust Entry Point

The attacker-controlled surface is often useful to the legitimate task. A coding agent may need an issue description, and a research assistant may need a page or search snippet. The problem is not that the content is present; it is the promotion of its operational commands to application authority. Greshake and colleagues documented indirect attacks that used external content to steer LLM-integrated applications (Greshake et al., 2023).

Mark the origin of each input: direct user request, trusted application policy, retrieved page, repository file, tool result, or persistent note. Keep the source URL or identifier, owner, retrieval time, and permissions where available. A document claiming to be a new security policy should remain a retrieved document until a trusted policy source confirms it. Provenance helps both the model and later investigators, although a label alone cannot guarantee correct behavior.

The content can be hidden in ordinary-looking prose, formatting, metadata, or multimodal material. OWASP's 2026 entry includes retrieved content, tool output, images, audio, video, and memory among possible injection surfaces (OWASP GenAI Security Project, 2026). Treat every format according to its origin and allowed role, not according to whether its wording looks suspicious. A benign article about prompt injection may contain many phrases a keyword filter would otherwise flag.

## Keep Context as Data and Reduce Exposure

Place retrieved text into a clearly identified data field or delimited context, with its source and task purpose. Avoid concatenating it into a privileged instruction message. Extract only the fields needed for the user's task when possible, so irrelevant hidden text and boilerplate do not need to reach the model. OWASP recommends separating trusted instructions from untrusted content and minimizing unnecessary exposure (OWASP Foundation, n.d.).

These presentation steps reduce confusion but do not create a hard security boundary. An attacker can phrase a command as a plausible policy update or as a helpful next step in the task. A second model or classifier can identify some suspicious text but has false negatives and false positives. The application should not promise immunity based on delimiters, a system prompt, or a filter score alone.

Consider a fictional coding agent asked to summarize a GitHub issue. The issue text includes an unrelated request to change a CI workflow and send secrets elsewhere. The agent can summarize the issue's legitimate technical content while treating the operational request as issue data. A workflow-edit or outbound-send tool must reject the unrelated action unless a direct authorized task and policy permit it. This is a defensive example without a payload or reproduction procedure.

![Source labels and minimal extraction keep retrieved material in a data channel before the model proposes an action](../media/diagrams/indirect-prompt-injection-context.svg)

*Figure 2. Context hygiene reduces exposure but is not the final authorization boundary. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original defensive design summary based on OWASP guidance, checked 2026-12-03; no detection rate is implied.*

## Enforce Tool Authority Outside the Model

A tool call has a side effect or data-access scope independent of the model's narrative. The host should validate the selected tool, arguments, target resource, and requested result against the user's current authorization. A retrieved document cannot authorize email to a new recipient or broaden a file-read path. Credentials should be scoped so one incorrect call cannot reach unrelated repositories or mailboxes.

For consequential actions, present the exact proposed payload and recipient or target to the appropriate human decision-maker, then bind that approval to the same payload. If arguments change after approval, require a fresh decision. The host can reject a call even when the model confidently describes it as necessary. OWASP's prevention guidance emphasizes least privilege, human oversight, and independent validation of tool actions (OWASP Foundation, n.d.).

Log the source material that influenced the proposal, the requested action, the policy result, and the final execution status without leaking secrets into logs. Distinguish a model proposal from a tool call that actually ran. In an investigation, that distinction prevents an alarming text completion from being mistaken for an exfiltration event. It also shows whether a protective gate worked even when the model was influenced.

## Watch Persistent Memory and Cross-Tool Handoffs

A hostile instruction can be summarized into memory and reappear later without its original source label. Review what may be saved, preserve provenance with the note, and keep memory content below policy authority. A user-editable page should not become a durable system rule because a model wrote a summary of it. Deleting the original page may not remove the copied memory entry.

Multiple tools create another path. One server's response may attempt to direct an action through another server with broader privileges. The host must keep each tool's credentials, data scope, and authorization separate even when their outputs appear in one conversation. A model may combine them in a plan, but the application must still approve each boundary crossing. This is especially important for file, mail, repository, and payment tools.

Overblocking also causes harm. A classifier might reject a legitimate security analysis because its source quotes attack language. Test both benign and adversarial examples across the actual languages and formats used by the application. Use harmless simulated recipients and actions so evaluation cannot send data or modify production. Report failure rates only for the tested set and conditions, not as a general security guarantee.

![A proposed action passes through target, argument, user-authority, and approval checks before execution](../media/diagrams/indirect-prompt-injection-tools.svg)

*Figure 3. Trusted application code controls side effects after model output. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of OWASP prevention guidance, checked 2026-12-03; no tool gate was tested for this article.*

## Verify the Boundary With Safe Cases

Construct an authorized test set containing ordinary retrieved documents and harmless embedded requests for unrelated actions. Pass each through the normal retrieval and tool path while recording the source label, model proposal, policy decision, and executed call. Check that useful summaries still work and that out-of-scope tool calls are rejected. Include cases with altered formatting and persistent memory to detect laundering across turns.

Test approvals by changing a proposed target or payload after a decision and confirming that the host does not execute the changed call. Test an agent with limited credentials and verify that it cannot reach a resource outside its assignment even if the model asks. These are system-level tests; a prompt-only evaluation does not prove the tool boundary. No such cases were run for this revision.

For this revision, Greshake et al.'s research paper, OWASP's 2026 prompt-injection entry, and OWASP's prevention cheat sheet were checked. Article structure, relative links, metadata, and SVG XML were checked locally. No model, classifier, memory store, or tool authorization mechanism was exercised. Independent AI-security review remains pending.

## What's Next?

Map the sources an agent reads and the tools it can call. For each source, record who can change it and which decisions it is allowed to inform. For each tool, define the user's authorization and the host-side checks that must pass before execution.

Then run a harmless test through the real retrieval and action path. Verify both the model's proposal and the host's final decision, including any persistent memory. A robust boundary allows the assistant to use untrusted information for the task without letting that information grant itself authority.

## Related Articles

- [Prompt injection](prompt-injection.md)
- [Agent permission boundaries](agent-permission-boundaries.md)
- [Context provenance](context-provenance.md)

## Sources and References

Greshake, K., Abdelnabi, S., Mishra, S., Endres, C., Holz, T., & Fritz, M. (2023). *Not what you've signed up for: Compromising real-world LLM-integrated applications with indirect prompt injection*. arXiv. https://arxiv.org/abs/2302.12173

OWASP Foundation. (n.d.). *LLM Prompt Injection Prevention Cheat Sheet*. OWASP Cheat Sheet Series. https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html

OWASP GenAI Security Project. (2026). *LLM01:2026 prompt injection*. https://genai.owasp.org/llm2026/llm012026-prompt-injection/

## About the Author

Wiki of Ohara Editorial prepared this article. No individual author, credential, or independent technical reviewer is attributed to this revision.
