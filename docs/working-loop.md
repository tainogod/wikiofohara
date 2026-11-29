# The working loop

> **Last updated:** 2026-11-29 08:34 UTC

1. **Describe the outcome.** Say who uses the feature and what they need to do.
2. **Set boundaries.** Name relevant files, constraints, and what is outside scope.
3. **Request a small change.** Ask for one behavior or bug fix at a time.
4. **Inspect the change.** Review the diff and ask about anything you cannot explain.
5. **Run a check.** Start the app, exercise the feature, and run relevant project checks.
6. **Report evidence.** Share exact errors, commands, and reproduction steps.
7. **Save a checkpoint.** Commit a verified state before a significant new change.

When something fails, give the assistant the command you ran, the relevant error, what you expected, and what happened. Ask it to trace the cause before rewriting large parts of the project. Recheck the original behavior after the fix.

When resuming a session, restate the goal, what works, the last verified command, and the next small step.

[← Home](../README.md) · [Next: Prompt patterns →](prompt-patterns.md)
