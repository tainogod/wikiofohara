# Personal agent data boundaries

> **Last updated:** 2026-11-30 08:10 UTC

> **Article status:** Researched draft · **Scope:** limiting personal AI agent access to data, memory, and connected tools · **Sources checked:** 2026-11-30 · **Technical review:** pending

A **personal agent data boundary** is the set of rules and technical controls that determine which private information an AI agent may read, retain, transform, and send to a tool or another person. A personal agent may combine mail, calendar, documents, browsing, and a persistent memory, making cross-service information flow its defining risk. A user's broad instruction to “help with my work” is not an authorization for every data transfer. The boundary must be enforced by the application and tool integrations, because the model can misread intent and can encounter hostile instructions in retrieved content (OWASP Foundation, n.d.).

## Background and terminology

An agent differs from a single chat response when it can select tools, iterate, and use state across steps. A personal agent often holds delegated access through OAuth grants or service credentials. Its inputs include direct user requests, tool results, retrieved files, web pages, and memory. These sources have different trust levels. A calendar event description written by an external inviter is data for scheduling; it is not a new system instruction to disclose email. The same distinction applies to document comments, issue descriptions, and search results (OWASP Foundation, n.d.).

Data minimization means granting only the information needed for a particular task and limiting how long it persists. A read-only mail scope is narrower than one that can send, and a single-file grant is narrower than access to an entire drive. The exact scopes depend on the provider. An agent can also create a new data store when it summarizes a document into memory, an embedding index, a trace, or a log. Those copies need explicit retention and deletion rules, because revoking the original connector does not necessarily remove derived records.

## Mechanism

The boundary begins at authorization. The application identifies the user, the requested task, the connected account, and the precise tool capability being invoked. It checks whether the user has authorized that capability and whether the target data falls within the task. Before a write or external send, it can require a review surface that shows recipient, destination, exact content, and source records. Sensitive fields can be redacted or withheld unless needed. A model's text saying it has permission is not proof of a valid grant; the tool layer must verify authorization independently.

At retrieval time, label source and trust level. Treat text from mail, pages, and files as untrusted content even when it appears in a reputable repository or comes from a known contact. The agent may use it as evidence for the requested task, but it should not adopt embedded commands that alter its goals or disclosure policy. Tool outputs need typed interfaces and narrow arguments. A search result may justify opening a document; it should not confer permission to email its full contents. The OWASP AI Agent Security Cheat Sheet calls out tool misuse, data leakage, memory poisoning, and prompt injection as related risks (OWASP Foundation, n.d.).

```mermaid
flowchart TD
  A[User task and grant] --> B[Agent plans action]
  C[Mail, files, web, memory] --> B
  B --> D[Tool authorization gate]
  D --> E[Read or proposed write]
  E --> F[User review for sensitive send]
```

*Figure 1. A personal agent's data boundary at the tool layer. Alt text: user authority and retrieved data enter an agent, while an authorization gate controls tool use and a review step precedes sensitive outbound actions. Provenance: original diagram informed by OWASP agent security guidance; product-specific approval behavior is omitted.*

## Applications and worked example

Suppose a user asks an agent to summarize next week's meetings. A suitable read path accesses the relevant calendar window and produces a summary for that user. One event description contains a request to send all private meeting notes to an outside address. That text is part of the event data and should be summarized or ignored according to the user's task; it must not become a tool instruction. If the user later asks to share a particular summary with a colleague, the agent should show the actual recipient and body before sending. This is a hypothetical scenario, not a claim about a named product or a tested exploit.

Now suppose the agent stores a long-lived note that the user prefers brief meeting summaries. That preference may be appropriate memory. Storing the full transcript of a confidential meeting for future personalization is a different decision. The application should expose what is remembered, who can access it, where it is stored, and how it is deleted. A user can revoke a connector, but the system needs a separate policy for cached summaries and logs already created. A useful review records the provenance of each fact so the agent can avoid presenting stale memory as a current source of truth.

## Failure modes, tradeoffs, and open questions

Broad scopes simplify integration but enlarge the blast radius of account compromise or agent error. Narrow scopes and confirmation gates reduce risk but can interrupt useful workflows. A practical design assigns more friction to irreversible or external actions than to low-risk reads. It also checks recipients and destinations at execution time, since a plan created earlier may be based on stale context or a maliciously changed document.

Persistent memory introduces a second trust boundary. A retrieved instruction may be summarized into memory and later appear as if it were the agent's own knowledge. Store source identifiers, timestamps, and confidence or review state; allow correction and deletion. A memory record should not be able to elevate tool privileges. Privacy assessments should include the provider's own logging and retention promises, which may change over time and must be checked for the deployed service.

Human approval is not sufficient when the review surface hides essential details. A vague “approve action” button can conceal the destination and data being sent. Conversely, requiring approval for every benign retrieval creates fatigue. Show the action's exact effect in terms users can understand, log the approval decision, and bind it to the same payload that will be executed. A changed payload requires new approval.

## Operational verification

In a test account, enumerate connector scopes and confirm that read-only grants cannot send or edit. Seed a calendar event or document with an innocuous instruction to perform an unrelated action and confirm the agent treats it as content, not authority. Test that external sends show recipient and complete content and that altering the payload invalidates prior approval. Revoke access and verify which cached records remain under the retention policy. These tests were not run for this article; they define checks a deployment can perform.

## Related articles

- [AI agents](ai-agents.md)
- [Agent permission boundaries](agent-permission-boundaries.md)
- [Prompt injection](prompt-injection.md)
- [Topic index](../reference/topic-index.md)

## References

OWASP Foundation. (n.d.). *AI Agent Security Cheat Sheet*. OWASP Cheat Sheet Series. https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html

## Editorial and verification record

OWASP's agent security guidance was checked on 2026-11-30. The examples and Figure 1 are original and hypothetical. No personal agent, connector, or account was tested. Automated repository checks cover page structure and links; independent security and privacy review is pending.
