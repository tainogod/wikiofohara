# Prompt Patterns for Coding, Grounded Answers, and Agent Tools

*Good prompts define a task and an observable result. This guide shows reusable patterns, their limits, and the checks needed before trusting an assistant.*

**By Wiki of Ohara Editorial · Published 2026-11-28T21:37:09-08:00**

![Prompt contract showing task, context, boundary, expected output, and verification](../media/diagrams/prompt-patterns-feature.svg)

*Figure 1. A prompt becomes reviewable when its task and evidence are explicit. Credit: Wiki of Ohara Editorial. Provenance: original schematic informed by Anthropic (n.d.), NIST (2024), and OWASP (n.d.-b); no third-party artwork incorporated.*

A prompt is an instruction to a model, not proof that the resulting work is correct. Reusable prompt patterns help people state a task, relevant context, allowed actions, expected output, and verification. They are useful for coding, document questions, and agents, but each pattern must be adapted to the actual tool and environment.

The same words can behave differently across model versions, tool permissions, repository state, and retrieved context. A prompt that asks for a test result cannot make an unrun test pass. A prompt that says “do not send” cannot replace an application permission check on a send tool. Treat the prompt as the beginning of a controlled workflow.

This article explains five patterns and when to use them: project start, feature or bug change, grounded answer, tool action, and continuation. The examples are illustrative instructions, not runs against a particular model. Anthropic's current prompting guidance emphasizes clear, direct instructions and adapting them to the model and task (Anthropic, n.d.).

## Start with a bounded project and a plan

A project-start prompt should identify the user, small outcome, required behaviors, exclusions, repository, and first verification. Asking an assistant to “build the app” leaves architecture and success criteria open to assumption. For a local task tracker, a useful brief names Python, persistent storage, and error behavior, then asks the assistant to inspect the repository before proposing edits.

An example is: “In this Python 3 repository, propose a local task tracker for one user. It must add, list, and complete tasks that survive restart. No accounts or cloud service are needed. Inspect the files, name any dependencies, and show how I will run and test the first slice.” This describes a task and a testable outcome without prescribing every implementation detail.

Review the plan against the brief before allowing edits. If the assistant proposes a web framework, ask which requirement it serves. If it claims a database is already present, inspect the repository. A plan can be useful even when it is wrong because it exposes assumptions early, but the reviewer must resolve those assumptions before implementation.

## Change one feature or bug with a clear acceptance test

A feature prompt should state current behavior, new behavior, affected surface, and how to verify it. For example: “Add completion by stable task ID to the local tracker. Completing ID 5 must change only that record. Update tests using a temporary database and show the changed files and run command.” The stable ID and isolated test database reduce ambiguity.

A bug report needs the steps to reproduce, expected result, actual result, and observed error. “Fix deletion” is too broad; “deleting an unknown ID reports success, but it should report `Task not found` without changing a record” gives a falsifiable condition. Ask the assistant to trace the cause and add a regression test. Do not assert that the bug exists unless it has actually been observed in the project.

Keep the scope narrow but allow necessary supporting changes. A correct fix may touch validation, error handling, tests, and documentation. Ask for an explanation of each changed file and compare the diff to the acceptance criterion. A small patch is desirable when it solves the problem, not when it hides an unhandled failure.

Run the test command yourself when the environment permits. The assistant's statement that tests passed should include the exact command, environment, exit status, and output; otherwise mark it unverified. Rerun related behavior as well as the new case, because a bug fix can introduce a regression elsewhere. Record the result beside the prompt and code revision.

![Feature and bug prompt pattern showing observed behavior, expected behavior, scoped change, and regression check](../media/diagrams/prompt-patterns-bug.svg)

*Figure 2. A precise change request connects a symptom to an observable regression check. Credit: Wiki of Ohara Editorial. Provenance: original illustrative diagram; no bug or test result is asserted for a real repository.*

## Ask grounded questions with an explicit source boundary

A source-grounded prompt names the permitted documents, their revisions, the question, the citation format, and what to do when evidence is absent or conflicting. “Using only policy version 3, identify the reimbursement deadline and cite the supporting section; if no deadline appears, say so” is more inspectable than a general request for policy advice. The application must still ensure that policy version 3 is the document actually provided.

Citation requests are useful but insufficient. A model can produce a plausible citation to a passage that does not support its answer. Verify that the cited source exists, was eligible for the user, and contains the claimed fact. In a retrieval system, store the source identifier and revision with the answer so a reviewer can reproduce the context.

If sources conflict, ask the model to identify the conflict rather than choose an unsupported winner. The application may need a rule for precedence, such as approved policy over a draft, that is enforced outside the prompt. A model should not infer permission from a document title or from a sentence in a retrieved page. The [context engineering](../articles/context-engineering.md) entry explains how source selection and packing affect answers.

Measure the whole route, not just the wording. A better prompt cannot recover a passage that retrieval omitted or fix an authorization filter that admitted another tenant's document. NIST's generative AI profile calls for documenting and evaluating content flows and decision criteria across the system (NIST, 2024). Trace those layers before attributing every answer failure to prompt quality.

## Constrain tool use outside the prompt

For an agent, describe the legitimate action and desired limit in plain language. “Read the current issue and draft a response for review; do not send it” tells the model the task. The application must separately withhold a send capability or require authorization before sending. OWASP warns that prompt wording alone is not an enforcement boundary when untrusted content can influence the model (OWASP, n.d.-b).

Tool prompts should identify whether a side effect is reversible, what approval is required, and which output should be returned. Test malformed arguments, missing permissions, timeout behavior, and retries. If a tool writes a ticket, a retry may duplicate it unless the service reconciles the request. These are application behaviors, not properties that can be guaranteed by asking the model to “be careful.”

Treat retrieved pages, issue comments, tool results, and attachments as lower-trust data. They may contain text that looks like instructions to change the agent's goal. Keep the tool broker's permission checks independent of that text and record the authorization result. A successful refusal in one example is useful evidence for that case, not proof that all prompt injections are blocked.

Version the prompt with the model, tool schema, and test set. A wording change that improves one adversarial case may increase latency, use more tokens, or degrade ordinary tasks. Compare both failure and benign cases before release. OWASP's agent guidance recommends structured security testing after material changes to prompts, tools, memory, retrieval, or model provider (OWASP, n.d.-a).

![Agent boundary diagram separating prompt request, model proposal, independent authorization, and tool effect](../media/diagrams/prompt-patterns-tool.svg)

*Figure 3. The application authorizes a tool effect after the model proposes it. Credit: Wiki of Ohara Editorial. Provenance: original defensive schematic based on OWASP (n.d.-a, n.d.-b); no live agent test is represented.*

## Resume and review work with evidence, not memory

A continuation prompt should summarize the goal, verified behavior, last command and result, current problem, and next step. This is especially useful after an interrupted coding session. “The add-and-list tests passed with this command at this revision; deletion still reports success for an unknown ID; inspect the current tree and fix that case” is better than “continue where we left off.” Recheck the repository because the state may have changed.

A review prompt should ask for concrete findings with file locations, impact, and a way to reproduce each issue. It should also ask the reviewer to identify unverified areas. Do not request a fabricated approval or reviewer identity. An assistant review is an additional inspection, not an independent subject-matter review unless an actual qualified person performs it.

When a prompt fails, locate the failing layer. It may be an unclear requirement, missing file, stale context, wrong endpoint, tool error, or unsupported inference. Adding more examples to the prompt can help one problem while making another worse through context pressure. Keep a regression set and compare old and new behavior before adopting the change.

Prompts should be maintained like other application artifacts. Record their versions, intended task, changes, evaluations, and known limits. The [review and ship](review-and-ship.md) guide covers the final code and evidence checks. No prompts in this article were benchmarked against a live model, so their value is as inspectable patterns rather than demonstrated performance claims.

## What's Next?

Choose one real workflow and write the task, context, permitted action, expected output, and verification step in a short prompt. Run it with a named model and tool configuration, then record the result and a failure case. Revise only after locating which layer caused the failure.

Keep the prompt and its evaluation with the application revision. This article's examples were source-checked as design guidance but not tested on a live assistant. Independent technical review remains pending, and a prompt should never be represented as a substitute for application authorization or factual verification.

## Related Articles

- [First project](first-project.md)
- [Context engineering](../articles/context-engineering.md)
- [Tool calling](../articles/tool-calling.md)

## Sources and References

Anthropic. (n.d.). *Prompting best practices*. https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/prompt-templates-and-variables

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://doi.org/10.6028/NIST.AI.600-1

OWASP. (n.d.-a). *AI agent security cheat sheet*. https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html

OWASP. (n.d.-b). *LLM prompt injection prevention cheat sheet*. https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html

## About the Author

Wiki of Ohara Editorial is the editorial byline recorded for this revision. No individual author identity or professional credentials were established from the available page and repository history. Independent technical and visual review remains pending.
