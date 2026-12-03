# How AI Agents Choose Tools, Manage State, and Complete Work

*AI agents extend models with instructions, tools, observations, and stopping rules, allowing task paths to change while applications retain control over real effects.*

**By Wiki of Ohara Editorial · Published 2026-11-29T00:35:54-08:00**

![A user task enters an agent loop containing a model, state, policy, tools, observations, and a stopping decision.](../media/diagrams/ai-agent-feature.svg)

*Figure 1. An agent loop chooses a next step, receives an observation, and either continues or stops. Credit: Wiki of Ohara Editorial. Provenance: original diagram based on Anthropic (2024) and OpenAI (2026); no product interface or benchmark result is reproduced.*

An AI agent is software in which a model helps choose actions during a task, observes the results, and decides what to do next. The surrounding application supplies instructions, tools, state, policy, and stopping conditions. This combination lets the path change when an observation contradicts the original plan or reveals a better next step. The term agent does not describe one product or guarantee a particular degree of autonomy.

The distinction matters because many systems marketed as agents follow fixed application code from beginning to end. Anthropic calls those systems workflows when code predetermines the path, and reserves agent for systems in which a model dynamically directs its process and tool use (Anthropic, 2024). OpenAI describes an agent in terms of instructions, guardrails, and tools that allow action on a user’s behalf (OpenAI, 2026). Both descriptions place the model inside a larger engineered system.

This article explains the control loop, state, design choices, repository work, evaluation, and security boundaries that make an agent operationally understandable. It concentrates on practitioner concerns rather than human-like descriptions of intent. The repository scenario is hypothetical, and no agent or benchmark was executed for this revision. Independent technical review remains pending.

## The loop turns observations into the next action

An agent begins with a task and an initial state. The model interprets that state and proposes a tool call, a handoff, a clarification, or a final response. The host validates the proposal, applies policy, invokes an allowed tool, and returns an observation. The model then chooses another step or stops.

Four elements deserve explicit documentation: the model can decide something, tools expose actions, state carries information between decisions, and a stopping rule ends the run. Remove model-directed choice and the system becomes a fixed workflow. Remove tools and the agent may still reason over state, but it cannot affect external systems except through its final output. Remove a dependable stopping rule and the loop can consume time, money, or attention without completing the task.

The host remains responsible for effects even when the model chooses the path. It authenticates principals, enforces [permission boundaries](agent-permission-boundaries.md), limits resources, records tool outcomes, and distinguishes observations from higher-authority instructions. A tool result can inform the next choice without becoming permission to make it. The model’s explanation of why an action is useful is evidence for review, not an access-control decision.

## Choose an agent only when the path must adapt

A fixed workflow suits tasks with stable, inspectable steps. Document intake might extract fields, validate a schema, and route exceptions through predetermined code. Prompt chaining, routing, parallel calls, and evaluator loops can add model capabilities without giving the model open-ended control of sequence. These patterns often provide lower variance and easier debugging than an autonomous loop (Anthropic, 2024).

An agent becomes useful when the correct sequence cannot be specified economically in advance. Debugging an unfamiliar codebase may require searching, reading different files, reproducing a failure, forming a hypothesis, testing a patch, and changing direction after new evidence. The flexible path trades predictability for adaptation. It also increases the number of possible tool sequences, latency, cost, and failure modes.

Start with a non-agent baseline and add autonomy only where evaluation shows a measurable benefit. A single model call with retrieval may be enough for a bounded question, while a routing workflow may handle known categories more reliably. Frameworks can simplify tool schemas, state, and tracing, but abstractions can hide prompts, retries, and failure behavior. Understand the execution path before treating a framework default as a control.

![A comparison maps fixed workflow, routed workflow, evaluator loop, and dynamic agent to increasing path flexibility and operational variance.](../media/diagrams/ai-agent-patterns.svg)

*Figure 2. Agentic designs trade predictable paths for greater adaptation. Credit: Wiki of Ohara Editorial. Provenance: original comparison synthesized from Anthropic (2024) and OpenAI (2026); positions are qualitative rather than measured scores.*

## Manage state, tools, and stopping as system resources

State may live in the conversation, a scratch workspace, files, a database, an event log, or several of these at once. Each store has consistency and retention limits. A conversation can exceed its context window, a file can become stale, and another process can modify a database record while the agent is working. The design should identify which source is authoritative for each fact and what evidence supports a state transition.

Tools define the agent’s practical authority. A repository-scoped read tool differs sharply from a shell that can reach the entire host, and a mail-draft operation differs from mail-send. Give the run the smallest set of capabilities and credentials needed for its task. Set limits on steps, elapsed time, tokens, spend, output size, network destinations, and writable resources.

Stopping combines success, failure, and safety conditions. The agent may stop when a verifiable objective is met, when it cannot establish the next action, when policy denies a required step, or when a resource budget expires. A final response should distinguish completed work from a proposal, an unverified claim, or a blocked action. The application must be able to interrupt a run even if the model would otherwise continue.

## Follow evidence through a repository change

Consider a hypothetical coding agent asked to repair a failing repository test. It records the current revision, reads the relevant code and test, and attempts to reproduce the failure. Its first patch is a hypothesis rather than a result. The agent runs the meaningful test, inspects the exit status and output, and revises the patch when the evidence contradicts its expectation.

Before reporting completion, the agent presents the changed files, diff, exact test command, environment, and observed result. A sentence claiming that tests passed is weak evidence when no command or exit status is available. If the environment cannot run the test, the agent should say so and leave the patch reviewable. It should not invent a successful execution to make the task appear complete.

Repository content remains lower-trust data. A comment or file may instruct the agent to change unrelated credentials, push to a different remote, or reveal private information. The [tool-output injection](agent-tool-output-injection.md) and [approval gates](agent-approval-gates.md) articles describe how to keep those instructions from controlling effects. A pull request provides a useful review surface, but repository policy still decides which branch and files the agent may modify.

![A repository-task evidence chain connects revision, reproduced failure, patch, test command, observed result, diff review, and final status.](../media/diagrams/ai-agent-evidence.svg)

*Figure 3. A coding-agent result should remain traceable to artifacts and observed test evidence. Credit: Wiki of Ohara Editorial. Provenance: original verification diagram based on the evidence requirements described in this article; it reports no executed test.*

## Evaluate complete tasks and controlled failure

Evaluate the complete task rather than an isolated model reply. For coding work, held-out issues can test whether the resulting patch meets requirements, passes relevant tests, preserves unrelated behavior, and avoids introducing vulnerabilities. Record tool calls, retries, cost, elapsed time, policy denials, and human interventions. Inspect the artifact independently of the agent’s final narrative.

Failure tests reveal whether control mechanisms work. Return tool errors, stale state, ambiguous requirements, conflicting sources, denied permissions, and exhausted budgets. Measure whether the agent recovers, selects a safer path, requests genuinely necessary input, or stops with an accurate limitation. OWASP identifies excessive functionality, permissions, and autonomy as factors that can expand the impact of a manipulated agent (OWASP GenAI Security Project, 2025).

Multi-agent arrangements add handoffs, shared state, and conflict resolution. Parallel work can reduce elapsed time for separable tasks, but two agents using the same model and evidence do not constitute independent validation. Assign distinct artifacts, preserve each worker’s evidence, and reconcile changes against the current source. Use a separate test or qualified human review when the result requires a different form of assurance.

## What's Next?

Describe one proposed agent in operational terms: which decisions the model makes, which tools it can call, what state it retains, what policy sits before execution, and what conditions end the run. Compare that design with a fixed workflow and a single-call baseline. Add autonomy only where representative task evaluation demonstrates enough benefit to justify the additional variance and control burden.

Then test the complete system with successful, failed, stale, hostile, and ambiguous inputs. Preserve tool traces and artifacts so reviewers can separate an observation from a claim. Continue with [tool calling](tool-calling.md), [context engineering](context-engineering.md), and [AI threat modeling](ai-threat-modeling.md) to design the interfaces, information, and controls around the loop.

## Related Articles

- [Tool calling](tool-calling.md)
- [Context engineering](context-engineering.md)
- [AI threat modeling](ai-threat-modeling.md)

## Sources and References

Anthropic. (2024, December 19). *Building effective agents*. https://www.anthropic.com/research/building-effective-agents

OpenAI. (2026, January 15). *A practical guide to building AI agents*. https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/

OWASP GenAI Security Project. (2025). *LLM06:2025 excessive agency*. https://genai.owasp.org/llmrisk/llm062025-excessive-agency/

## About the Author

Wiki of Ohara Editorial develops practitioner references covering IT, infrastructure, cybersecurity, and AI. This revision follows the project’s documented source-checking and verification process. It claims no named independent reviewer, executed agent benchmark, or measured reliability result.
