# Prompt patterns

> **Last updated:** 2026-11-29 11:08 UTC

Replace bracketed text with details from your project.

## Start a project

> Build [small outcome] for [user]. The first version must [three behaviors]. It does not need [excluded features]. Inspect the repository, propose a short plan, and explain how I will run and verify the first version.

## Add a feature

> Add [behavior] to [app]. A user should be able to [action] and see [result]. Keep the change within [area]. Show the files changed and how to test it.

## Fix a bug

> When I [steps], I expect [result], but I get [actual result]. Here is the error: [exact error]. Trace the cause, make the smallest sensible fix, and verify that [related behavior] still works.

## Review code

> Review this change for correctness, security, and missed edge cases. Give concrete findings with file locations and a way to reproduce each one. State what remains unverified.

## Resume work

> Goal: [goal]. Working now: [verified behaviors]. Last check: [command and result]. Current problem: [problem]. Continue with [next step], then report what you verified.

## Make a prompt testable

Each pattern above should name the application, repository, language, tool, expected behavior, and verification command. “Use AI to fix it” is underspecified. “In this Python 3 repository, change `tasks.py` so `delete 5` removes only task ID 5; run `python -m unittest` and show the diff” gives a coding assistant a bounded task and the reviewer an observable result. The assistant may still choose a wrong implementation, so the prompt is the start of an engineering loop rather than a guarantee.

For **Codex** working in a repository, the user can ask it to inspect files, edit code, run project checks, and report evidence if those tools are available in the session. For **ChatGPT web chat** without repository access, ask for an example or an explanation and apply it yourself. For **Claude Code** or **Gemini CLI**, name those products and follow their current permission and repository setup. A prompt copied between products needs retesting because the model, system instructions, tools, and working directory may differ.

## Source-grounded answers

When using a model to answer from documents, identify the source and require the answer to cite a specific passage. Include behavior for absent or conflicting evidence. Example: “Using only the attached version 3 policy, state the reimbursement deadline and cite the section. If the deadline is absent, say so.” The application should verify that the citation exists and supports the claim. A prompt can request citations, but it cannot make a fabricated citation valid. The [context engineering](../articles/context-engineering.md) article covers retrieval and source packing.

## Tool-use prompts and boundaries

When an assistant can call tools, describe the legitimate action and its limits. Example: “Read the current issue and draft a response; do not send it.” The application, not the prompt, must enforce the difference between draft and send. Test tool errors, missing permissions, and untrusted material that tells the assistant to change its task. Record the exact tool schema and model version with evaluation results. See [tool calling](../articles/tool-calling.md) and [prompt injection](../articles/prompt-injection.md).

## Debugging a prompt failure

If an assistant returns the wrong result, first identify whether the problem is an unclear requirement, missing context, wrong model or endpoint, tool failure, or unsupported assumption. A longer prompt may not solve a retrieval miss or an authorization bug. Rewrite the prompt only after locating the failure layer. Keep an example that exposed the problem in a held-out set, then compare old and new prompts on that set and on ordinary cases. Record token use and latency; added examples can improve one edge case while making the workflow slower or truncating source material.

For a source-grounded assistant, use a schema only when the calling application validates it. For a coding assistant, ask for a diff and a run command. For a research assistant, require source links and distinguish reported facts from inference. These are different output contracts for different tools. The exact product and model revision belong in the evaluation record so the result can be reproduced.

## Example: a precise bug report

For the Python task tracker in [first project](first-project.md), a useful prompt is: “In this Git repository, running `python tasks.py complete 999` reports success even though task 999 does not exist. Inspect `tasks.py` and its tests. Change the command so it reports `Task not found` without changing another task. Add a regression test using a temporary SQLite database. Run `python -m unittest` and show the diff.” This prompt supplies the actual tool, input, expected behavior, scope, and verification. The reviewer must still run the command and inspect the result.

An instruction to “make the smallest fix” should not forbid necessary changes to error handling or tests. A good assistant can explain why a change spans multiple files. Keep the acceptance criterion stable while allowing implementation judgment. If the assistant cannot access the repository or run Python, it should state that limit and provide a reviewable patch or request the missing environment information.

## References

Anthropic. (2024, December 19). *Building effective agents*. https://www.anthropic.com/research/building-effective-agents

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://doi.org/10.6028/NIST.AI.600-1

[← Home](../README.md) · [Next: Review and ship →](review-and-ship.md)
