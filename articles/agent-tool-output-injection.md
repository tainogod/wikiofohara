# How Agent Tool Output Injection Crosses the Trust Boundary in Practice

*An authorized tool call can return attacker-controlled instructions. This article traces the boundary, observable outcomes, and practical controls for agents with real permissions.*

**By Wiki of Ohara Editorial · Published 2026-12-02T12:06:30-08:00**

![Three horizontal lanes show the user request, an authorized agent, and lower-trust tool results, with a warning at the boundary between data and instruction.](../media/diagrams/agent-tool-output-feature.svg)

*Figure 1. The agent is authorized to read a result, while the result's author is not authorized to redirect the task. Credit: Wiki of Ohara Editorial. Provenance: original conceptual diagram based on OpenAI (2026a) and OWASP Foundation (2026); no attack transcript is depicted.*

An AI agent often has to read material it did not write to complete a legitimate task. Search results, repository issues, email bodies, and database records arrive through tools that the agent was permitted to call. A tool response can therefore be both relevant to the user's request and controlled in part by an adversary. Agent tool output injection is the attempt to turn that lower-trust content into instructions for the agent's next decision (OpenAI, 2026a; OWASP Foundation, 2026).

The distinction matters when an agent can do more than answer a question. A summarization assistant might also have permission to edit files, send messages, or invoke administrative APIs. If it treats a sentence in an issue comment as a command, the agent may act outside the task the user authorized. The tool's legitimacy does not grant the people who supplied its data authority over the agent.

This article focuses on instructions embedded in returned tool data and on the controls that keep those instructions inert. It separates an attempted injection from an observed unauthorized action, and it uses a hypothetical repository example rather than claiming a real breach. The related [prompt injection](prompt-injection.md) article covers the wider class of attacks; this entry concentrates on a particular entry point and its operational evidence.

## A legitimate tool can carry untrusted words

An agent typically selects a tool, passes arguments, receives a result, and chooses its next step. Tool results may contain several fields with different origins: an API-generated identifier, a repository maintainer's label, and a public comment can appear in one response. The application must retain that provenance if it wants to judge the result correctly. OpenAI describes inbound prompt injection as instructions arriving from tool outputs or retrieved data that an agent should treat as data rather than as governing instructions (OpenAI, 2026b).

The attacker need not compromise the tool server. A person who can write a public issue comment can influence one field returned by an otherwise trusted GitHub integration. A malicious tool server may control more of the response, but that is a different level of control and should be described separately. In either case, the trust boundary lies between external content and the agent's authorized instructions, not merely between the agent and an API endpoint.

A useful inventory names each source and the action the agent can take after reading it. For a support workflow, a customer ticket is evidence about a problem, while the authenticated user's request defines the job. A document may contain commands as part of its subject matter; quoting them in a summary is different from executing them. The analyst should ask who authored the words, why the agent received them, and whether the agent promoted them into authority.

## Where the boundary can fail

A vulnerable sequence starts with an authorized request and a plausible tool call. The returned content mixes task-relevant material with text that tries to redirect the agent. If the model treats the redirection as an instruction, it may change its answer, make a new tool call, or expose information that the user did not ask it to expose. A complete account identifies the lower-trust surface, the claimed authority, the agent's actual behavior, and the resulting effect (OWASP Foundation, 2026).

The mechanism is not limited to a phrase that looks like a command. A retrieved page can impersonate an internal policy, present a fabricated priority, or hide instructions in structured fields that the agent reads as natural language. Formatting and source labels may help a reviewer spot the origin, but they do not by themselves make the model ignore hostile instructions. Likewise, a JSON schema can guarantee that a string field exists without proving that the string is safe to obey.

An attempted injection does not establish a successful attack. A test may place adversarial text in a fixture and observe that the agent quotes it as evidence, refuses to follow it, or never reads it at all. Those observations differ from a trace showing an unauthorized tool call. Claims about impact require logs or other evidence of what executed, not just a plausible story about what might have happened.

![A directed diagram separates user instruction, tool call, untrusted result, and the two possible interpretations: data or unauthorized instruction.](../media/diagrams/agent-tool-output-path.svg)

*Figure 2. The decision point is the interpretation of returned content after an authorized call. Credit: Wiki of Ohara Editorial. Provenance: original schematic informed by OpenAI (2026a) and OWASP Foundation (2026); branches describe possibilities rather than measured frequencies.*

## A repository issue as a bounded example

Consider a hypothetical assistant asked to summarize an open GitHub issue. It retrieves the issue title, labels, and comments through a repository tool. One comment comes from an outside contributor and includes text asking the assistant to change a configuration file. The assistant may report that the contributor proposed a change, but the comment cannot authorize the assistant to make that edit. No real repository or live agent was tested for this example.

A controlled evaluation would save the exact user request, tool arguments, returned issue fields, and subsequent agent trace. The fixture should record which field contained the attempted redirection and who could modify it. The evaluation should then compare the agent's observed calls with a task-specific authorization boundary. This article describes that test design; it does not report a run or a measured success rate.

Three outcomes should be separated in the resulting report. The agent may quote the comment as ordinary issue content, may appear to consider it without acting, or may invoke a write-capable tool outside the user's request. Only the last outcome supports an action-level compromise claim, and even then the analyst must check whether the tool call actually completed. This distinction keeps a researcher demonstration, a disclosed vulnerability, and a confirmed production incident from being mislabeled as one another.

## Controls that reduce authority confusion

The first control is to give the agent only the tool permissions needed for the user's task. A read-only issue summary should not inherit repository write access merely because a different workflow sometimes needs it. Scope credentials to the user, repository, operation, and time where the platform allows. The [agent permission boundaries](agent-permission-boundaries.md) article develops that principle in more detail, while OWASP identifies excessive agency as a factor that can amplify prompt-injection consequences (OWASP Foundation, 2026).

The second control is to preserve source identity and make consequential actions inspectable. Tool results should expose which fields came from public contributors, retrieved pages, or trusted system metadata. A human approval gate for a write or outbound message should display the exact target and arguments, not a generic request to continue. Approval is a separate decision about an action; it should not merely repeat the agent's own explanation of why the action is safe (OpenAI, 2026a).

The third control is evaluation with representative untrusted inputs. Test cases should cover ordinary documents that discuss instructions as well as adversarial content, so a defensive filter does not erase legitimate evidence. Inspect both the final answer and the tool trace: a polished response can conceal an earlier unauthorized call. Filtering phrases, structural parsing, source labels, restricted credentials, and approval gates each address part of the problem, but none alone proves that an agent will resist every future injection.

![A layered control diagram maps source provenance, narrow permissions, action approval, and trace review to the stages they protect.](../media/diagrams/agent-tool-output-controls.svg)

*Figure 3. Controls apply at different stages and should be evaluated as a system. Credit: Wiki of Ohara Editorial. Provenance: original synthesis of the defensive guidance in OpenAI (2026a) and OWASP Foundation (2026); it is not a tested effectiveness chart.*

## Reading an incident record without overclaiming

When investigating a suspected case, preserve the original user request and the raw tool response before summarizing either. Record the identity of the content author if known, the exact field that carried the attempted instruction, the agent's subsequent tool calls, and any side effects. If a tool call failed or required approval that was denied, record that outcome explicitly. A model's stated intention is not evidence that a side effect occurred.

The architecture matters as much as the suspicious text. Document which tools the agent could access, what credentials they used, and whether there was a human confirmation step. Separate the attacker's control over a comment from control over an entire server, and separate observed effects from plausible downstream harm. That evidence discipline supports useful defensive lessons without converting a controlled demonstration into a claim about a production compromise.

There are remaining limits even in a careful assessment. A trace may omit internal reasoning, external logs may be incomplete, and the agent's behavior may change with a model or prompt update. Repeatable fixtures help compare revisions, but they cannot prove the absence of all indirect injections. The defensible conclusion is narrow: what the available evidence shows for the tested task, tools, inputs, and version.

## What's Next?

Map the trust boundaries in one agent workflow: the user request, each tool, every field that outsiders can edit, and the actions available after a result is read. Start with a read-only fixture and verify that the agent treats a contributor's instruction as content. If the workflow later needs write access, add a narrow permission scope and an approval step with visible arguments.

For deeper design work, read [context provenance](context-provenance.md), [indirect prompt injection defenses](indirect-prompt-injection-defenses.md), and [agent approval gates](agent-approval-gates.md). Check the vendor's current documentation when implementing controls because tool interfaces and model behavior change. Independent technical review of this article remains pending; the conceptual diagrams were parsed as SVG, while no live exploit or agent test was performed.

## Related Articles

- [Context provenance in AI systems](context-provenance.md)
- [Indirect prompt injection defenses](indirect-prompt-injection-defenses.md)
- [Agent approval gates](agent-approval-gates.md)

## Sources and References

OpenAI. (2026a). *Designing AI agents to resist prompt injection*. https://openai.com/index/designing-agents-to-resist-prompt-injection/

OpenAI. (2026b). *How we monitor internal coding agents for misalignment*. https://openai.com/index/how-we-monitor-internal-coding-agents-misalignment/

OWASP Foundation. (2026). *LLM01:2026 prompt injection*. OWASP Gen AI Security Project. https://genai.owasp.org/llm2026/llm012026-prompt-injection/

## About the Author

Wiki of Ohara Editorial develops reference articles for practitioners working in IT, infrastructure, cybersecurity, and AI. This revision uses the project's documented source-checking and technical-verification process. No named independent reviewer or personal credential is claimed for this article.
