# Agent approval gates

> **Last updated:** 2026-12-01 08:07 UTC

> **Article status:** Researched draft · **Scope:** binding human approval to consequential AI agent actions · **Sources checked:** 2026-12-01 · **Technical review:** pending

An **agent approval gate** is a controlled pause before an AI agent performs an action that may change systems, disclose data, spend money, or cause other consequential effects. It presents the proposed operation to an authorized person and records a decision. The gate is useful only when the approved action is the action that actually executes. A model-generated statement that “the user approved” is not approval, and a generic confirmation cannot substitute for resource-level authorization (OWASP Foundation, n.d.).

## Background and terminology

Agents can select tools and build multi-step plans from direct instructions and retrieved content. A tool may read a document, edit a repository, send mail, deploy code, or purchase a service. These actions differ in reversibility and impact. Reading a private file can be sensitive even if no state changes; sending it externally can be irreversible. A policy should classify actions by effect, recipient, data sensitivity, and authority rather than by a simplistic “read versus write” flag. Approval is one part of a broader tool permission boundary.

The approver is a human or another independently authorized party, not the agent's own reasoning process. The approval interface should show the exact target, parameters, content, and expected consequence. For a GitHub push, that includes repository, branch, commit or diff, and whether protected files change. For an email, it includes recipients and the body. For a purchase, it includes merchant, item, quantity, currency, and total. If the displayed information omits material terms, the user cannot make an informed decision.

## Mechanism

The application classifies a proposed tool call before execution. It checks whether the caller has basic authorization for the resource, whether the action is permitted under policy, and whether human approval is required. If so, it stores an immutable proposal containing tool identity, arguments, target, data digest or exact payload, requester, expiry, and policy version. The approver sees that proposal through a trusted interface outside the model-generated conversation text. After approval, the execution component compares the call it is about to run with the approved proposal and rejects changes or replay.

Binding matters because an agent may prepare one action, receive approval, then change a recipient or argument after reading another tool result. The approval token should therefore be single-use or otherwise scoped to a specific operation and time. A batch approval can be appropriate for a fully enumerated set of actions, but it should not become open-ended authority to perform “similar” operations. The execution service must make the final check at the point of side effect, not rely on the model to remember the conditions (OWASP Foundation, n.d.).

```mermaid
flowchart TD
  A[Agent proposes action] --> B[Policy and authorization check]
  B --> C[Show exact proposal]
  C --> D[Human approves or denies]
  D --> E[Compare approved payload at execution]
  E --> F[Execute and record outcome]
```

*Figure 1. Approval bound to a specific agent action. Alt text: an agent proposal is checked, displayed, decided by a human, compared with the execution payload, and then recorded. Provenance: original diagram informed by the OWASP AI Agent Security Cheat Sheet; product-specific UI is omitted.*

## Applications and worked example

Imagine a personal agent asked to prepare a weekly report and email it to a colleague. The agent reads authorized project notes and drafts a message. Before sending, the interface shows the actual recipient, subject, complete body, and attachments or links. The user approves that exact version. If the agent later adds a confidential paragraph or changes the recipient, the old approval is invalid and a new decision is needed. This is a hypothetical workflow; no agent or mail system was tested for this article.

Consider a coding agent that proposes to update a public wiki. A review gate can show the commit diff and target branch, while repository permissions still enforce which files and refs the agent may change. If the branch advances after approval, the agent must rebase or rebuild its proposal and obtain approval for the new diff when the approved content changes. A successful approval event proves a person accepted a displayed proposal; it does not prove the article's technical correctness or the absence of malicious instructions in its sources.

## Failure modes, tradeoffs, and open questions

Approval fatigue is a serious design problem. If every harmless tool call triggers an identical dialog, users may click through without reading. Group low-risk read operations under narrow scopes and reserve explicit gates for sensitive reads, outbound transfers, destructive changes, elevated permissions, and financial commitments. Risk-based grouping needs limits: a sequence of individually small transfers can aggregate into a large disclosure. The policy should account for cumulative effects and concurrent actions.

An agent can also manipulate how an action is described. The trusted approval surface should derive target and arguments from structured tool input, not from the model's reassuring summary. Tool annotations such as “read-only” are hints, not enforcement, especially when supplied by an untrusted server. The application should independently classify the actual operation and validate arguments. A malicious retrieved page should not be able to cause a user-facing approval prompt to masquerade as a direct user request.

The gate's log should record requester, approver, timestamp, exact action identifier, policy version, decision, and execution result without unnecessarily exposing secrets. A denied action must not be retried under a different label to evade policy. If a system supports emergency delegation, define who can approve, how that authority expires, and how actions are audited afterward. Approval cannot remedy broad underlying credentials if a compromised tool can act outside the gate.

## Operational verification

In a controlled environment, propose an outbound message, approve it, then alter a recipient or body before execution and confirm rejection. Test expiry, replay, denial, simultaneous approvals, and an action that lacks basic resource authorization. Confirm the review screen shows material details and that execution logs link to the approval identifier. These are proposed tests; no approval service was operated for this article.

## Related articles

- [Agent permission boundaries](agent-permission-boundaries.md)
- [Personal agent data boundaries](personal-agent-data-boundaries.md)
- [MCP server trust model](mcp-server-trust-model.md)
- [Topic index](../reference/topic-index.md)

## References

OWASP Foundation. (n.d.). *AI Agent Security Cheat Sheet*. OWASP Cheat Sheet Series. https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html

## Editorial and verification record

The OWASP AI Agent Security Cheat Sheet was checked on 2026-12-01. Figure 1 and both agent scenarios are original. No approval UI, policy engine, or tool execution was tested. Automated repository checks cover structure and links; independent agent-security review is pending.
