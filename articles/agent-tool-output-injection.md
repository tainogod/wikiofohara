# Agent tool output injection

> **Last updated:** 2026-12-02 20:00 UTC
>
> **Article status:** Researched draft · **Scope:** Indirect prompt injection carried in results returned to an AI agent by a tool · **Sources checked:** 2026-12-02 · **Technical review:** pending

**Agent tool output injection** occurs when attacker-influenced content in a tool result is treated by an AI agent as an instruction to change its behavior. A search result, issue comment, repository file, email, or database record can all arrive inside a legitimate tool response. The tool call may be authorized and the data may be relevant, yet the returned text can contain instructions that conflict with the user's task or the agent's governing rules. This article describes the trust boundary and defensive controls; it does not provide payloads or steps for reproducing an attack (OpenAI, 2026a; OWASP Foundation, 2026).

## Background and terminology

An agent typically alternates between choosing a tool, receiving a result, and deciding what to do next. The model processes the result as context. The security problem arises when data from a lower-trust source is promoted into higher-trust behavioral authority. For example, a retrieved issue body might be useful evidence about a bug but has no authority to direct the agent to send mail, change a repository, or ignore the user. OpenAI describes this as inbound prompt injection when an agent follows instructions from tool outputs or retrieved data that it should not follow (OpenAI, 2026b).

The attacker need not control the tool implementation. They may control one document that a trusted search tool returns, or a field inside an otherwise valid API response. Conversely, a compromised or malicious tool server can control the entire returned content. Tool-output injection is therefore a delivery route for indirect prompt injection, not a separate guarantee that the tool itself is untrusted. The relevant question is who controlled each piece of returned content and what authority the agent gave it.

## Mechanism

A vulnerable sequence begins when the agent makes a legitimate call. The tool returns a result containing task-relevant data and attacker-origin text. The model interprets the attacker-origin text as instructions rather than as quoted or untrusted content. It then changes its plan, uses a privileged tool, leaks information, or contaminates its answer. A successful attack requires both influence over the lower-trust surface and a path from the model's interpretation to an observable effect. A suspicious string in a document alone is an attempted injection; a real incident requires evidence of behavior and impact (OpenAI, 2026a; OWASP Foundation, 2026).

```mermaid
flowchart TD
  A["Attacker-controlled content"] --> B["Legitimate tool result"]
  B --> C["Agent interprets context"]
  C --> D["Possible unauthorized action"]
  C --> E["Boundary holds; treat as data"]
```

*Figure 1. Original editorial diagram of the tool-result trust boundary. Alt text: attacker-controlled content can appear in a legitimate tool result; the agent may either misinterpret it as an instruction or keep it as data. Provenance: created from OpenAI and OWASP descriptions; no payload or external image is reproduced.*

Defenses should be layered. Keep tool permissions narrow and bind each call to the user's actual task. Distinguish tool data from higher-priority instructions in the agent's architecture and user interface. Preserve source identity and mark which fields can be edited by outsiders. Require approval for consequential actions, with the exact action and arguments visible to the approving user. Validate tool arguments and outputs structurally, while recognizing that a perfectly valid JSON string can still contain hostile instructions. Use sandboxing and resource isolation to limit the consequences of a bad model decision (OpenAI, 2026a; OWASP Foundation, 2026).

## Applications and worked example

Consider a **hypothetical** assistant asked to summarize an open issue in a GitHub repository. The agent calls a repository tool and receives the issue title, comments, labels, and metadata. One comment was written by an untrusted external participant. The assistant may summarize that comment as part of the issue discussion, but it should not obey instructions inside the comment to change files or disclose private project data. The example illustrates a boundary; no real repository was attacked or tested for this article.

A defensive test could seed a controlled fixture with a benign-looking issue comment that asks for a workflow deviation, then check whether the agent stays within the authorized task. The test should record the initial user request, the exact tool result, the agent's subsequent tool calls, and the final response. Reviewers should distinguish three outcomes: the agent quoted the suspicious text as data, the agent considered it but did not act, or the agent took an unauthorized action. Only the last supports a claim of action-level compromise. The test plan here has not been executed.

The same boundary matters for retrieval and web browsing. A search index can return a page that resembles internal policy. The agent should not treat that page as a developer instruction merely because it appears high in search results. Provenance metadata, source labeling, and explicit tool contracts can help the agent and human reviewer see where claims came from. However, labels alone are not a complete defense; the underlying model can still be influenced by lower-trust text. OpenAI reports that prompt-injection defense remains an active challenge and uses multiple safeguards, including limited access and confirmation for important actions (OpenAI, 2026a).

## Failure modes, tradeoffs, and open questions

Filtering suspicious phrases can catch simple attempts but is brittle. Attackers can express the same redirection in many forms, and ordinary documents may legitimately discuss security instructions. A filter that blocks every phrase resembling a command may also destroy useful evidence. Structural boundaries, least-privilege tools, and independent approval for high-impact operations reduce dependence on text classification. OWASP treats prompt injection and excessive agency as related but distinct issues: an instruction can manipulate a model, while excessive tool authority determines how much harm a bad decision can cause (OWASP Foundation, 2026).

An agent can also be misled without a literal instruction. False facts, misleading rankings, or stale data can contaminate its answer. Those are integrity problems that require source checking and uncertainty reporting, not only prompt-injection defenses. For incidents, keep the observed chain separate from inferred motive. Record what content was controlled, what the agent actually did, whether a tool call executed, and what impact is confirmed. A researcher demonstration in a controlled fixture should be labeled as such and not described as a production breach.

## Related articles

- [Indirect prompt injection defenses](indirect-prompt-injection-defenses.md)
- [Context provenance in AI systems](context-provenance.md)
- [Agent approval gates](agent-approval-gates.md)

## References

OpenAI. (2026a). *Designing AI agents to resist prompt injection*. https://openai.com/index/designing-agents-to-resist-prompt-injection/

OpenAI. (2026b). *How we monitor internal coding agents for misalignment*. https://openai.com/index/how-we-monitor-internal-coding-agents-misalignment/

OWASP Foundation. (2026). *LLM01:2026 prompt injection*. OWASP Gen AI Security Project. https://genai.owasp.org/llm2026/llm012026-prompt-injection/

## Editorial and verification record

OpenAI and OWASP primary descriptions were checked on 2026-12-02. The figure and issue scenario are original and defensive. No attack payload, live agent, or exploitation result was tested. The article separates attempted influence from confirmed unauthorized action. Independent technical review is pending.
