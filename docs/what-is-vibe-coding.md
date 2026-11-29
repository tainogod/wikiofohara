# What is vibe coding?

> **Last updated:** 2026-11-29 11:08 UTC

Vibe coding is an informal way to describe making software by explaining desired behavior to an AI coding assistant, trying what it produces, and steering the next change through conversation.

The assistant can draft code, explain unfamiliar parts, trace errors, and propose fixes. The human chooses the problem, checks the behavior, and decides what is safe to use or release.

## Where it helps

- Exploring an idea with a small prototype.
- Learning a framework by building something concrete.
- Automating a repetitive personal task.
- Drafting tests, documentation, and routine code.

## Where to slow down

Give more attention to software that handles credentials, money, private data, account access, or important decisions. Generated code can look plausible while being wrong. Define requirements, inspect dependencies, test failure cases, and get appropriate review before release.

Treat every AI response as a proposed change. Ask: **What changed? Why should it work? How can I check?**

## A working method

The user defines a small outcome and acceptance criteria. The assistant inspects the repository, proposes a change, and may edit files or run checks if its environment allows that. The user or a reviewer reads the diff and tests the resulting behavior. This loop can be fast because natural language makes it easy to explore alternatives. It is also easy to accumulate code nobody understands if each plausible response is accepted without inspection.

The term “vibe coding” is informal and covers several arrangements. In **ChatGPT web chat**, the assistant may provide code for a person to copy. In **Codex** or **Claude Code** connected to a repository, the assistant can inspect and modify project files through its available tools. A locally hosted model through **Ollama** or **LM Studio** may be used by a coding client, but the client and model are separate components. A claim about what a model can do should name the exact product, version, permissions, and tools being used.

## Where the method helps

A prototype is a good place to learn an unfamiliar API or test an idea. Ask for a narrow feature, run it, and use the result to refine the requirement. The assistant can explain a stack trace, propose a test, or compare designs. The human remains responsible for deciding whether the result meets the need. For a production service, add ordinary engineering controls: version control, code review, automated and manual tests, dependency maintenance, monitoring, and rollback.

## Failure modes

Generated code can call a nonexistent API, omit error handling, mishandle state, or introduce a security flaw. A model may confidently report that it ran a test when no executable test was performed in the environment. A dependency recommendation can be outdated or unlicensed for the intended use. A patch can solve the visible example while breaking an adjacent case. These risks call for concrete checks: inspect the changed files, run the exact command, test edge cases, and compare behavior with the original requirement.

For software that handles money, credentials, private data, or safety-relevant decisions, additional domain review is necessary. A prompt saying “be secure” cannot enforce authorization. Put checks in code and test them with an identity that should be denied. See [prompt injection](../articles/prompt-injection.md) for the risk of following instructions embedded in project files or retrieved pages.

## Evidence of completion

Keep a short project brief, a readable diff, test output, and a run command. Record known limitations. A working artifact and a reproducible demonstration are stronger than a long chat transcript. The [first project](first-project.md) article walks through a local Python and SQLite example.

## Project boundaries

Before using an assistant on a repository, know which files it can read, which files it can edit, whether it can run a shell, and whether it can reach external services. These are properties of the coding environment and its permissions, not of the model's prose. A local model can still be connected to a client with broad filesystem access. A hosted model can be used in a read-only chat. Define the task and boundary explicitly, then inspect the actual tool calls and diff. A small prototype can be informal; publishing a service requires a named owner and verification record.

## Learning value

The method is most useful when the user can explain the intended behavior and learn from the result. Ask the assistant to justify a dependency, trace a bug to a failing line, and explain a test. If every change is accepted without understanding, the project can grow faster than the maintainer's ability to diagnose it. A reviewable sequence of small commits makes it possible to revert or isolate a mistake. The [working loop](working-loop.md) turns that practice into repeatable steps.

## Collaboration and attribution

AI-assisted work can include substantial human direction, testing, and editing. A repository should still identify its actual license and source provenance. Do not paste copyrighted material from documentation or a model response into the project without checking rights. When a code sample is adapted from a source, cite it in the documentation or commit context as appropriate. For a wiki, original explanation and properly attributed sources matter more than a claim that text “sounds human.” The writing should be specific, technically checkable, and free of invented citations.

The person publishing the work is responsible for its accuracy. A useful review asks whether a reader can repeat an instruction with the named tool, whether a diagram matches the architecture, and whether a citation supports the sentence attached to it. These checks are more reliable than trying to infer authorship from style alone.

## References

Git Project. (n.d.). *Git documentation*. Retrieved November 29, 2026, from https://git-scm.com/doc

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://doi.org/10.6028/NIST.AI.600-1

[← Home](../README.md) · [Next: Your first project →](first-project.md)
