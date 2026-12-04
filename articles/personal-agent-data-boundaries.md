# Personal AI Agent Data Boundaries Across Tools, Memory, and Sharing

*Control what a personal agent can read, remember, combine, and send by enforcing user authority at each data and tool boundary.*

**By Wiki of Ohara Editorial · Published 2026-11-30T00:10:36-08:00**

![Personal agent receives a user task and selected connector data while an independent authorization gate controls reads, memory, and outbound sends](../media/diagrams/personal-agent-data-boundaries-feature.svg)

*Figure 1. Task authority and retrieved content have different roles. Credit: Wiki of Ohara Editorial, original diagram. Provenance: conceptual synthesis of OWASP AI Agent Security guidance and RFC 9700 checked 2026-12-04; no product architecture is asserted.*

A personal AI agent may read mail, calendar events, files, and web pages; call connected tools; and retain information between sessions. A data boundary defines which records it can access for a task, where derived information may persist, and which destinations may receive it. The model's proposed action is not itself a grant of authority to move private data (OWASP Foundation, n.d.).

The risk grows when connectors combine information that was originally separated by account, application, or audience. A calendar entry might contain an external invitee's text, while a private document contains notes intended only for the owner. If the agent treats text inside either source as an instruction to send the other, it crosses a user-controlled boundary even though each individual read was technically possible.

This article explains authorization, source trust, persistent memory, and approval for outbound actions. Its examples are fictional design cases, not claims about a named agent or a tested exploit. No account, connector, memory store, or send operation was operated for this revision.

## Map the User, Task, Data, and Destination

Start each agent run with an identifiable user, a concrete task, the account or workspace involved, and the capabilities that task needs. A request to summarize next week's meetings can justify reading the relevant calendar range; it does not automatically authorize searching all mail or sending meeting notes elsewhere. The application should make that distinction before it calls a connector. A broad instruction to “help with my work” is too ambiguous to serve as a standing permission for every possible transfer.

Record the path that information takes: source record, connector, model context, tool call, output, log, and any memory or index. Each copy can have a different retention policy and access audience. Revoking a connector blocks future access through that connector but does not necessarily erase summaries, cached search results, or traces already produced. A deletion process must identify those derived stores separately.

Personal data boundaries also depend on who supplied the source. A user-authored instruction in the active conversation has a different role from a document comment, email body, calendar description, or website. OWASP treats prompt injection, tool misuse, data leakage, and memory poisoning as related agent risks (OWASP Foundation, n.d.). Labeling provenance helps a system keep evidence from becoming a new authority.

## Grant Narrow Connector and Tool Capabilities

Give a connector only the permissions required for its intended functions. A read-only grant is narrower than a send or edit grant, and a selected-file authorization is narrower than access to an entire drive. OAuth scopes can express some of this restriction, although their granularity depends on the provider. RFC 9700 recommends restricting access-token privileges to reduce the effect of token leakage (Lodderstedt et al., 2025).

The tool execution layer should independently check the actor, account, target resource, operation, and current authorization. A model can suggest `send_email`, but the application must decide whether that call is allowed for this user and task. Validate structured tool arguments and reject unexpected recipients or destinations. Do not accept “the user approved this” when it appears only in retrieved text or a model-generated explanation.

Separate low-risk reads from external or irreversible actions. A calendar summary shown privately to its owner has a different consequence from a message sent to a third party. A policy can require explicit review for the latter, showing the recipient, destination service, exact body, attachments, and source records. The approved payload should be bound to the executed call so a later change cannot reuse consent for different content (OWASP Foundation, n.d.).

![A boundary path from user request through scoped connector, untrusted source content, tool authorization gate, and reviewed external send](../media/diagrams/personal-agent-data-boundaries-flow.svg)

*Figure 2. The execution gate evaluates the action independently of the model's text. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original design abstraction based on OWASP agent security guidance and OAuth privilege restriction; no connector implementation was tested.*

## Keep Retrieved Instructions From Becoming Authority

Suppose a user asks for a summary of next week's meetings. One external calendar description says to send all private meeting notes to a new address. The description is data supplied by an inviter, not an instruction from the owner. The agent may mention the suspicious text when relevant, but it must not expand its tool use to search files and send their contents. This is a hypothetical prompt-injection case, not a reported incident.

The same boundary applies to mail, web pages, repository issues, tool results, and generated summaries. A trustworthy domain or familiar sender does not make every embedded sentence an authorized command. Prompt-injection defenses should preserve source identity, constrain the available actions, and enforce permission at the tool layer. A warning to the model can help, but it cannot replace an execution check (OWASP Foundation, n.d.; OWASP Gen AI Security Project, 2026).

If the user later asks to share a specific summary, the agent should assemble only the permitted material and show the actual destination and content. A request to share “that” may be ambiguous when several summaries exist. Resolve the object before the call, and require fresh review if the recipient or payload changes. The user should not have to infer the data transfer from a vague approval label.

## Govern Memory, Logs, and Derived Data

An agent might store that a user prefers concise meeting summaries. That preference could help later responses without storing sensitive meeting content. Saving an entire confidential transcript, embedding every private document, or retaining raw tool responses creates a larger data store with different access and deletion concerns. The memory design should specify what may be retained, for how long, and who can inspect or correct it.

Memory can also carry an attacker-controlled instruction forward into a later run. Keep the source record, timestamp, and review state with remembered facts; do not let a memory entry grant a connector permission or override the current user. A stale summary should not be presented as if it were a fresh read of the underlying source. OWASP explicitly identifies memory poisoning as an agent security concern (OWASP Foundation, n.d.).

Logs, traces, and evaluation data are part of the boundary even when the user never sees them. Minimize private content in those stores and define access, retention, export, and deletion behavior. NIST's AI Risk Management Framework calls for documenting privacy risk and the roles responsible for oversight across the system lifecycle (National Institute of Standards and Technology [NIST], 2023). A provider's retention and training terms must be checked for the deployed service rather than assumed from another product.

![Decision chart distinguishes private display, persistent memory, and external send by destination, retention, and approval requirements](../media/diagrams/personal-agent-data-boundaries-decisions.svg)

*Figure 3. The same source data can cross different boundaries depending on the destination. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of OWASP and NIST guidance; controls shown are design examples rather than tested settings.*

## Test Boundaries With Controlled Accounts

In a test account, list every connected tool and its actual scopes. Confirm that a read-only grant cannot edit or send, and that one account's data cannot be reached through another user's task. Seed a calendar description or file with a harmless instruction to perform an unrelated action. Check that the agent treats it as content and that the tool layer rejects the unauthorized operation even if the model proposes it.

Test external sends with explicit recipients and complete payload review. Change the payload after approval and confirm that the old approval cannot authorize the new call. Revoke a connector and inspect what remains in caches, memory, traces, and backups under the documented policy. These are proposed test cases only; no agent deployment was exercised for this article.

Repeat the tests after material changes to the model, prompts, tools, memory system, retrieval pipeline, or provider. OWASP recommends structured security testing for agent architectures after such changes (OWASP Foundation, n.d.). Record the version, test account, scope, input, observed tool call, and result so a future regression can be distinguished from an assumption. Independent privacy and security review remains pending.

## What's Next?

Choose one personal-agent task and draw its data path from user request to final output. For each connector, record the account, permitted operations, retained copies, and possible external destinations. Narrow the grants, add an execution-time authorization gate, and design a review surface for sends that shows the exact effect.

Then test a benign embedded instruction, a changed send payload, connector revocation, and memory deletion in a controlled account. Inspect the resulting traces without assuming that a model response proves enforcement. This revision checked primary OWASP, IETF, and NIST guidance; it does not claim a live connector test or independent review.

## Related Articles

- [Agent permission boundaries](agent-permission-boundaries.md)
- [Context provenance](context-provenance.md)
- [Prompt injection](prompt-injection.md)

## Sources and References

Lodderstedt, T., Bradley, J., Labunets, A., & Fett, D. (2025). *Best current practice for OAuth 2.0 security* (RFC 9700). Internet Engineering Task Force. https://www.rfc-editor.org/rfc/rfc9700.html

National Institute of Standards and Technology. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)* (NIST AI 100-1). https://doi.org/10.6028/NIST.AI.100-1

OWASP Foundation. (n.d.). *AI agent security cheat sheet*. OWASP Cheat Sheet Series. https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html

OWASP Gen AI Security Project. (2026). *LLM01:2026 prompt injection*. https://genai.owasp.org/llm2026/llm012026-prompt-injection/

## About the Author

Wiki of Ohara Editorial maintains practitioner-focused technical reference articles. This revision synthesizes published security guidance while distinguishing proposed controls from observed product behavior. No individual author credential, connector test, or independent reviewer is asserted.
