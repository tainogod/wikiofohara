# A Working Loop for Reliable AI Assisted Software Changes

*Small changes become trustworthy through a repeated cycle of scope, inspection, execution, and evidence. This guide shows how to recover when a step fails.*

**By Wiki of Ohara Editorial · Published 2026-11-28T21:37:09-08:00**

![Development loop from scoped outcome through plan, edit, inspect, test, and checkpoint](../media/diagrams/working-loop-feature.svg)

*Figure 1. The working loop ends each slice with observed behavior and a checkpoint. Credit: Wiki of Ohara Editorial. Provenance: original schematic informed by Git Project (n.d.-c), Python Software Foundation (n.d.), and OWASP (n.d.); no third-party artwork incorporated.*

An AI coding assistant can propose changes faster than a person can safely understand and verify them. A working loop keeps the unit of progress small: define one outcome, inspect the environment, make one coherent change, run a check, and record the result. The loop applies whether the assistant edits a repository directly or only supplies a patch for a human to apply.

The loop is not a promise that every change will work on the first attempt. A failed test can be useful if it identifies the boundary that failed and preserves a reproducible case. The important distinction is between a proposed fix, a command that was actually run, and the observed behavior. A confident assistant summary should not collapse those categories.

This article follows one illustrative task-tracker defect through planning, patching, testing, and handoff. No task-tracker defect was reproduced for this article. The guidance is grounded in Git, Python, and OWASP documentation, while the specific scenario remains hypothetical.

## Define a narrow outcome and inspect the environment

Begin with the user's action and an observable result. “Make the app better” leaves the assistant to invent scope, while “a task added in the Python CLI remains after restart” defines a behavior that can be checked. Name the repository, relevant files, constraints, and what is outside scope. If the task changes, update the acceptance criterion before editing more code.

Confirm the working directory, branch, repository head, and available tools. A coding agent may be attached to an old checkout or may lack permission to run the application. Ask which files it inspected and which commands it can execute. The current files and command output are more reliable than a model's memory of an earlier session.

Read the relevant code and tests before proposing a patch. Identify data stores, external calls, dependencies, and the function that owns the behavior. If another contributor advances the branch, re-read affected files and reconcile before editing or pushing. A small patch against stale code can silently remove someone else's change.

Set a boundary for the assistant's authority. File edits, shell execution, package installation, and external actions are different permissions. OWASP's secure coding guidance recommends limiting coding agents' access and reviewing changes beyond the requested scope (OWASP, n.d.). An instruction to stay within one file communicates intent, but tool-level permissions and a diff review provide stronger control.

## Plan and implement one coherent slice

Ask for a short plan that names the files, intended behavior, dependencies, and verification command. The plan is a hypothesis about how to meet the acceptance criterion, not an approval of whatever code follows. Review whether it changes more than necessary or assumes an unavailable service. Resolve a missing requirement before implementation.

Build one slice that can run. For the task tracker, add-and-list can be verified before completion and deletion. A large generated scaffold can contain more moving parts than the first task needs. A coherent slice may touch implementation, tests, and documentation; “small” does not mean avoiding essential error handling.

Use stable checkpoints. Git records snapshots of tracked changes, allowing a maintainer to compare states and identify regressions (Git Project, n.d.-c). Commit after an observed working slice, with a message that describes the change. Do not commit a local database, token, or private record merely because it appears in the working directory.

Keep the assistant's proposed explanation beside the actual diff. If it says it fixed persistence, inspect where the database path is constructed and where a transaction commits. If it changed tests, inspect whether assertions still exercise the intended behavior. OWASP warns that AI-generated test modifications need human review rather than automatic acceptance (OWASP, n.d.).

![One-slice diagram showing requirement, small patch, testable behavior, and committed checkpoint](../media/diagrams/working-loop-slice.svg)

*Figure 2. A slice should produce a behavior someone can run and inspect. Credit: Wiki of Ohara Editorial. Provenance: original illustrative workflow; no project change or test result is represented.*

## Verify behavior in the environment that matters

Run the application's main path, then the project's relevant tests. Record the exact command, interpreter or runtime version, exit status, and observed result. Python's `unittest` module can discover and run tests from the command line, but a test report is only evidence for the cases it actually exercises (Python Software Foundation, n.d.). A green suite does not prove persistence if no restart case is present.

Check a failure path as well as success. Invalid input, an absent record, a service outage, or a denied user can expose different defects. For an AI application, include unsupported questions, retrieval permission failures, and tool errors where those paths exist. Choose checks from the product's actual risks rather than a universal list of fashionable tests.

Inspect the repository state again with `git status` and `git diff`. Git's manuals describe these commands as ways to identify changed paths and compare content (Git Project, n.d.-a, n.d.-b). Verify that the patch changes the intended behavior and that no unrelated dependency, test, or configuration change slipped in. A model's final message is not a substitute for this inspection.

If deployment is part of the goal, test the deployed artifact as well. Local tests cannot establish that production configuration, secrets, network access, or model routing are correct. Record the version promoted and a representative request after release. When the deployed route cannot be tested, state exactly which claim remains unsupported.

## Diagnose a failure before requesting another rewrite

Suppose an illustrative task tracker loses entries after restart. First repeat the failing sequence and record the command, working directory, database path, expected list, and actual list. Inspect whether the program opens a new database in a different directory rather than assuming that all persistence code is broken. That distinction may lead to a focused path fix.

Ask the assistant to trace the cause using the current repository and the observed error. A request to rewrite the whole storage layer before locating the failed boundary can destroy working behavior. If the cause is still uncertain, gather more evidence rather than accept a plausible patch. The user may need to supply a file or environment that the assistant cannot access.

After a change, rerun the original failing sequence and add a regression test using a temporary directory. Then run adjacent behavior: adding a second task, completing one ID, and checking that the other remains. The test should assert database state, not merely call the function. These are proposed checks for the hypothetical defect; they were not run against a task-tracker application here.

A stop condition is part of the loop. If the defect cannot be reproduced or the environment cannot be reached, report what was inspected and the exact missing evidence. An unresolved blocker is more useful than an invented success. Preserve the last known-good commit so another investigator can resume from a stable state.

![Failure diagnosis map distinguishing observed symptom, suspected layer, focused change, regression test, and unresolved limit](../media/diagrams/working-loop-failure.svg)

*Figure 3. A failed check should narrow the next question before more code is changed. Credit: Wiki of Ohara Editorial. Provenance: original diagnostic schematic based on the illustrative persistence scenario; no defect was reproduced.*

## Hand off a state another person can verify

At a session boundary, write a short state note with the goal, current branch and commit, verified behaviors, last command and result, open problems, and next small step. A future assistant should use the note as orientation, then inspect the current files before acting. The handoff should distinguish a planned test from a passed one.

Keep the repository, tests, and brief as the durable record. A long chat can help explain decisions, but it may omit changed files or become stale. Update acceptance criteria and tests when feedback changes the requirement. A reviewer should be able to reproduce one representative path without reconstructing every conversation turn.

For a release, connect the working loop to a broader review. The [review and ship](review-and-ship.md) entry covers dependency, security, deployment, and rollback evidence. A small verified slice is a good checkpoint, yet it does not by itself establish production readiness. The level of review should follow the effect of failure.

The loop also applies to non-code artifacts. A wiki article can move from scope and sources to a draft, link check, editorial review, and verified publication. A structural checker can confirm format while leaving substantive claims unreviewed. Record both the automated result and the remaining human review gap.

## What's Next?

Pick one behavior from a current project and write its acceptance test in plain language. Inspect the repository, ask for one coherent change, run the user path, review the diff, and save a checkpoint only after observing the result. Keep the exact command and output with the project record.

When the next step fails, capture the symptom and locate the responsible boundary before asking for a rewrite. This article's scenario is illustrative; no live task tracker or coding-agent workflow was tested for it. Independent technical and visual review remains pending, so the process should be judged by the evidence collected in a real project.

## Related Articles

- [First project](first-project.md)
- [Review and ship](review-and-ship.md)
- [Prompt patterns](prompt-patterns.md)

## Sources and References

Git Project. (n.d.-a). *git-diff documentation*. https://git-scm.com/docs/git-diff

Git Project. (n.d.-b). *git-status documentation*. https://git-scm.com/docs/git-status

Git Project. (n.d.-c). *Recording changes to the repository*. https://git-scm.com/book/en/v2/Git-Basics-Recording-Changes-to-the-Repository

OWASP. (n.d.). *Secure coding with AI cheat sheet*. https://cheatsheetseries.owasp.org/cheatsheets/Secure_Coding_with_AI_Cheat_Sheet.html

Python Software Foundation. (n.d.). *unittest—Unit testing framework*. https://docs.python.org/3/library/unittest.html

## About the Author

Wiki of Ohara Editorial is the editorial byline recorded for this revision. No individual author identity or professional credentials were established from the available page and repository history. Independent technical and visual review remains pending.
