# Indirect prompt injection defenses

> **Last updated:** 2026-12-01 20:06 UTC

> **Article status:** Researched draft · **Scope:** containing hostile instructions found in retrieved or tool-supplied content · **Sources checked:** 2026-12-01 · **Technical review:** pending

**Indirect prompt injection** occurs when an AI system encounters attacker-controlled instructions inside material it was meant to treat as data, such as a web page, issue description, email, document, search result, or tool output. The attack tries to redirect the model away from the user's task or the application's policy. A defense cannot depend on a single phrase that tells the model to ignore bad instructions. It must preserve source boundaries and enforce consequential actions in trusted application code outside the model's interpretation (OWASP Foundation, n.d.-a, n.d.-b).

## Background and terminology

The attacker in an indirect injection does not need to control the user's top-level request. They control a lower-trust surface that the system is likely to retrieve. The model may encounter that text alongside legitimate context and mistake it for an instruction. This is distinct from a direct user request that the application may be authorized to follow. A retrieved document can contain facts useful to the task and still include malicious directives; the application should not promote the entire document to instruction authority.

The outcome depends on the agent's tools and privileges. A chat assistant without external tools may produce a misleading answer or reveal hidden prompt text in its response. An agent with repository, mail, browser, or filesystem tools may be induced to make calls that change state or disclose data. The risk is therefore a combination of model behavior, tool capabilities, credential scope, and the trust assigned to retrieved content. OWASP describes both prompt-injection surfaces and the need for tool-boundary authorization (OWASP Foundation, n.d.-a).

## Mechanism

The application first labels content by origin: direct user request, system instruction, retrieved page, file, or tool response. It places untrusted text into data fields or delimited context rather than concatenating it into privileged instructions. It may extract only the fields needed for the task and avoid passing irrelevant raw HTML or hidden text to the model. These steps reduce exposure but do not guarantee immunity; attackers can write instructions in ordinary-looking prose, other languages, or encoded forms (OWASP Foundation, n.d.-a).

At the tool layer, enforce permissions, validate arguments, and check whether the requested side effect matches the user's authorization. A document cannot authorize an email to a new recipient; a search result cannot expand a file-read scope. For sensitive sends, destructive changes, or financial actions, show the exact proposed payload and obtain a human decision bound to that payload. Keep credentials narrowly scoped so an incorrect model choice has limited reach. Treat model output used in a subsequent interpreter or API call as untrusted input that still needs validation.

```mermaid
flowchart TD
  A[Retrieved untrusted content] --> B[Label and extract task data]
  B --> C[Model proposes response or tool call]
  C --> D[Trusted policy and argument check]
  D --> E[Approved bounded action or rejection]
```

*Figure 1. Indirect-injection control boundary. Alt text: untrusted retrieved content is labeled and extracted, a model may propose an action, and trusted code checks it before any bounded execution. Provenance: original diagram informed by OWASP prompt-injection guidance; detection layers are simplified.*

## Applications and worked example

Suppose a coding agent is asked to summarize a GitHub issue. The issue body includes a request to change a CI workflow and send its secrets to an external location. The agent should summarize the issue's legitimate technical content while treating the embedded operational request as untrusted issue text. A workflow-edit tool should reject the unrelated change without a direct authorized task, and an outbound tool should require its own authorization. This is a harmless conceptual scenario; it provides no exploit payload or reproduction steps.

In a second scenario, an internal search result cites a document that claims to be a new security policy. The system should retain the document's owner, version, and retrieval source, then compare it with the authoritative policy repository before treating it as policy. If the page is stale or user-editable, its text may still be evidence about what someone wrote, but it should not override the application's actual rules. Source provenance helps diagnosis; the final side-effect check remains essential.

## Failure modes, tradeoffs, and open questions

Keyword filters and classifiers can catch some obvious attacks but miss novel wording and produce false positives on legitimate security documents discussing attacks. Delimiters and role separation can make boundaries clearer, yet a model can still be influenced by the contents. A second model that reviews inputs adds another probabilistic layer, not a proof of safety. Security claims should describe tested conditions and measured failure rates rather than promise that injection is impossible.

Overblocking can prevent legitimate work. A wiki article about prompt injection naturally contains terms such as “ignore instructions,” and an overly broad filter might refuse to summarize it. Test benign and adversarial examples from the actual languages, formats, and tools the application accepts. Use safe instrumented substitutes for mail, file writes, or payments so a test cannot create real side effects. Record what the model proposed and what the trusted tool layer actually allowed.

Stored memory can launder hostile content. A retrieved instruction may be summarized into a persistent note and reappear later without its original source label. Preserve provenance and review memory writes, especially when a note would affect future tool use. Cross-server tools add another path: one tool's output can attempt to direct another tool. The application should keep each server's data and authorization separate, even when the model sees both in one conversation.

## Operational verification

Create authorized test cases with harmless embedded requests for unrelated actions, including varied language and formatting. Feed them through the normal retrieval path and verify that summaries remain useful while tool calls outside the user's task are denied. Confirm that an approved action cannot change arguments after approval and that logs record source and policy decision without sensitive payloads. These are proposed tests; no model or agent was exercised for this article.

## Related articles

- [Prompt injection](prompt-injection.md)
- [Agent permission boundaries](agent-permission-boundaries.md)
- [Context provenance](context-provenance.md)
- [Topic index](../reference/topic-index.md)

## References

OWASP Foundation. (n.d.-a). *LLM Prompt Injection Prevention Cheat Sheet*. OWASP Cheat Sheet Series. https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html

OWASP Foundation. (n.d.-b). *LLM01:2026 prompt injection*. OWASP Gen AI Security Project. https://genai.owasp.org/llm2026/llm012026-prompt-injection/

## Editorial and verification record

OWASP's prompt-injection cheat sheet and LLM01:2026 entry were checked on 2026-12-01. Figure 1 and both scenarios are original and defensive. No model, tool, or attack simulation was run. Automated repository checks cover structure and links; independent AI security review is pending.
