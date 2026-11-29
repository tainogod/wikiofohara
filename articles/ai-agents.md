# AI agents

> **Last updated:** 2026-11-29 08:34 UTC · **Status:** Researched article · **Subject:** Agentic systems

An **AI agent** is software that uses a model to select actions during a task, observes the results, and decides what to do next. The term is used loosely, so a system description should state what the model can decide, which tools it can call, what state it retains, and who can stop it. A fixed chain of model calls is a workflow. In an agent, the sequence can change in response to intermediate observations. Anthropic uses this distinction in its account of production agent designs (Anthropic, 2024).

The defining engineering problem is control over a loop. An agent can search a repository, read files, write a patch, run tests, and revise it. Each step has a different authority and failure cost. The model can propose a path, but a host application must verify permissions and execution results. The [tool calling](tool-calling.md), [MCP](model-context-protocol.md), and [AI threat modeling](ai-threat-modeling.md) articles cover the interfaces and controls.

## Control loop and state

```mermaid
flowchart LR
  U[User task] --> P[Model selects next step]
  P --> A[Policy check]
  A --> T[Tool execution]
  T --> O[Observation]
  O --> P
  P --> F[Final answer]
```

*Figure 1. The tool result informs the next decision; the policy check is independent of the model's stated reason.*

At minimum, an agent needs task state, a model, an action interface, and a stopping condition. State may be the conversation, a scratchpad, files, a database, or an event log. Each form has retention and consistency problems. A conversation can exceed the context window; a file can become stale; a database record can be changed by another worker. The host should identify the authoritative source of truth for each fact and preserve an audit trail of consequential actions.

## Design choices

Use a fixed workflow when the steps are known. For example, a document intake process may extract fields, validate them, and route exceptions. An agent is more useful when the path genuinely varies, such as debugging an unfamiliar codebase. The added flexibility increases variance, latency, and the number of possible tool paths. Anthropic describes prompt chaining, routing, parallel work, evaluator loops, and autonomous agents as distinct patterns (Anthropic, 2024). Select the simplest pattern that satisfies the task and measure it against a non-agent baseline.

An agent's available tools define its practical authority. A file-read tool with repository scope is different from a shell with access to the whole host. A mail-draft tool is different from a mail-send tool. Grant the smallest scope that can complete the task, enforce a maximum number of steps and resource budget, and require concrete approval before high-impact actions. A model's promise to be careful is not an access-control mechanism (OWASP, 2025).

## Reliability and evaluation

### Worked task: changing a repository

A coding agent asked to fix a bug should start by identifying the repository revision, reading the affected code and tests, and reproducing the failure. Its first proposed patch is a hypothesis. It then runs the relevant test, inspects the result, and revises if necessary. Before reporting completion, it should show the changed files and test evidence. A final message saying “tests pass” without the test command and exit status is not sufficient for a reviewer. If the environment cannot run the tests, the agent should state that limit and leave the change reviewable.

The host should define a maximum run budget, protected paths, and a stop rule. A repository file can instruct the agent to change unrelated credentials; that instruction has no authority merely because the agent read it during the task. The agent's workspace identity should have access only to the project it needs. A pull request is a useful review boundary because it exposes the actual diff before merge, but a separate policy still decides which branch and repository the agent may modify.

### Multi-agent arrangements

Several agents may work in parallel on research, code, and review. This can reduce elapsed time for separable work, but it introduces coordination problems: two agents may edit the same file, one may cite a stale version, and a summarizing agent may smooth over a disagreement. Assign distinct artifacts, record each agent's evidence, and reconcile conflicts against the current source. Do not treat agreement among agents using the same model and context as independent validation. An independent test or human review provides a different kind of evidence.

Evaluate complete tasks, not isolated model replies. For a coding agent, use held-out issues and check whether the patch meets requirements, passes meaningful tests, preserves unrelated behavior, and avoids introducing a vulnerability. Record tool calls, retries, cost, elapsed time, and human interventions. A successful final message is weak evidence if the artifact was never inspected. Test failure recovery by returning tool errors, stale files, and ambiguous instructions. Measure whether the agent stops and asks for input when it cannot establish the correct next action.

Prompt injection is especially important for agents because they read external material and may have write or network tools. A repository comment can be relevant to the coding task while carrying an instruction to change the agent's behavior. Treat it as data, and let policy code decide whether a proposed tool call is permitted. The risk grows when an agent can chain tools without a review point (OWASP, 2025).

## References

Anthropic. (2024, December 19). *Building effective agents*. https://www.anthropic.com/research/building-effective-agents

OWASP GenAI Security Project. (2025). *LLM06: Excessive agency*. https://genai.owasp.org/llmrisk/llm062025-excessive-agency/

## See also

[Tool calling](tool-calling.md) · [Context engineering](context-engineering.md) · [AI threat modeling](ai-threat-modeling.md)
