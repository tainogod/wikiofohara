# The working loop

> **Last updated:** 2026-11-29 11:08 UTC

1. **Describe the outcome.** Say who uses the feature and what they need to do.
2. **Set boundaries.** Name relevant files, constraints, and what is outside scope.
3. **Request a small change.** Ask for one behavior or bug fix at a time.
4. **Inspect the change.** Review the diff and ask about anything you cannot explain.
5. **Run a check.** Start the app, exercise the feature, and run relevant project checks.
6. **Report evidence.** Share exact errors, commands, and reproduction steps.
7. **Save a checkpoint.** Commit a verified state before a significant new change.

When something fails, give the assistant the command you ran, the relevant error, what you expected, and what happened. Ask it to trace the cause before rewriting large parts of the project. Recheck the original behavior after the fix.

When resuming a session, restate the goal, what works, the last verified command, and the next small step.

## Start with an observable requirement

Write what a user does, what the system returns, and how you will know the result is correct. “Make the app better” leaves the assistant to invent scope. “When I add a task in the Python CLI, it appears after restart” gives a testable behavior. Name the tool and repository: a request to **Codex** working in a Git repository differs from asking **ChatGPT web chat** for an illustrative code sample. If the assistant has filesystem or shell access, define where it may work and which commands constitute verification.

## Inspect before changing

Ask the assistant to read relevant files and tests before proposing a patch. Review its plan for assumptions about dependencies, data, and operating system. Work in a branch when the project uses Git. Use `git status` and `git diff` to see what changed. A model can misread a repository or remember a stale file; the current checkout and test output are authoritative. If another contributor changes a file during the task, re-read it before editing.

## Verify in the actual environment

Run the application and tests where the product will operate. A test suite may pass while a user flow fails, and a successful build does not establish that data persists or access control works. For a bug fix, reproduce the failure first, make the smallest coherent change, rerun the failing case, and check adjacent behavior. Record the command, exit status, and observed result. If a check cannot run, report exactly why. Do not let an assistant's summary stand in for evidence.

## Handle failure and handoff

When a change fails, capture the exact command and error, then trace which component produced it. Avoid replacing large parts of a working project without a causal explanation. Preserve a known-good commit. At a session boundary, write a short state note with goal, completed work, current branch, last verified command, open problems, and next step. A future assistant can use that note, but it should still inspect current files before acting. See [first project](first-project.md) and [review and ship](review-and-ship.md) for a complete example.

## Example: one bug from report to commit

A user says the Python task tracker loses entries after restart. Ask the coding assistant to reproduce the behavior in the current repository and identify the storage path. It should inspect the code and tests before editing. If the program accidentally creates a new SQLite database in the current working directory, the fix may be to resolve a stable configured path, not to rewrite persistence. Run the old failing sequence, add a regression test using a temporary directory, and repeat the user path. Review `git diff` for unrelated edits, then commit the verified change. Record any environment where the fix was not tested.

The loop also needs a stop condition. If the assistant cannot access the reported environment or reproduce the failure, it should gather the missing command, path, and error rather than claiming a fix. An unresolved blocker is a valid outcome when the evidence does not support a code change.

## Verify the assistant's environment

Before asking for an edit, confirm the working directory, branch, and available tools. A coding agent may be attached to a different checkout or may have read-only access. Ask it to identify the files it inspected and the commands it ran. When it reports a test result, preserve the command, exit code, and relevant output. If it could not run the app because a dependency was missing, installing that dependency is a separate decision with its own version and source. Do not treat the assistant's ability to produce code as proof that the environment can execute it.

## Review rhythm

A useful cycle ends at a verified checkpoint. Large tasks can be divided by behavior: data model, one user action, persistence, error handling, then deployment. Review each slice before the next. When feedback changes the requirement, update the brief and tests so the repository records the new decision. This prevents a long chat from becoming the only source of truth about what the software is supposed to do.

## References

Git Project. (n.d.). *Git documentation*. Retrieved November 29, 2026, from https://git-scm.com/doc

Python Software Foundation. (n.d.). *unittest: Unit testing framework*. Retrieved November 29, 2026, from https://docs.python.org/3/library/unittest.html

[← Home](../README.md) · [Next: Prompt patterns →](prompt-patterns.md)
