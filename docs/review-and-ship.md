# Review and ship

> **Last updated:** 2026-11-29 11:08 UTC

## Functional check

- Run the app from a fresh start and try the main user path.
- Try empty, invalid, and unusually large inputs where relevant.
- Confirm data survives a restart if persistence is promised.
- Run the project's existing tests, build, and formatting checks.

## Code and dependency check

- Read changed files and remove unrelated edits.
- Confirm dependencies are needed and come from trusted sources.
- Keep API keys, passwords, tokens, and private data out of Git.
- Check access controls and data handling for apps with users or private data.

## Release check

- Document how to install, run, and configure the app.
- State what you tested and what remains untested.
- Test the deployed version if deployment is part of the goal.
- Keep a working checkpoint so you can roll back.

For high impact software, add domain specific testing and human review. A successful build alone does not prove the product works.

## Review the actual change

Start with the repository diff, not the assistant's description. In **Git**, run `git status` to identify changed files and `git diff` to inspect the content. Check whether the change is limited to the requested behavior, whether dependencies or generated files were added, and whether the code is understandable to a maintainer. For a bug fix, locate the failing test or reproduction and verify that the patch addresses its cause. Read code that handles credentials, file paths, SQL, network requests, and user input especially carefully.

## Test behavior and failure

Run the project's existing build and tests and record command and exit status. Then exercise the user-facing path in the actual application. Test invalid input, an empty state, a restart, and a failure of an external dependency where relevant. A green test suite does not prove the deployed configuration works. If the application has permissions, test with both an allowed user and a denied user. If it calls an AI model, test missing evidence, unsupported claims, tool failures, and prompt injection through untrusted content. The [model evaluation](../articles/model-evaluation-practice.md) article gives a structured AI test protocol.

## Dependency and release evidence

Pin dependency versions according to the project's package manager and review licenses and advisories. Check that a new package is necessary for the feature. Keep secrets and private data outside Git. For deployment, record the artifact version, configuration, migration plan, and rollback procedure. Verify a representative request after release and monitor errors. A release note should distinguish completed checks from those that could not be run.

## Worked example

Suppose **Codex** proposes a change to a Python task tracker that adds deletion. Review the diff for a SQL `DELETE` statement using a parameterized task ID. Run the unit tests against a temporary SQLite database. Manually add two tasks, delete one, restart, and confirm the other remains. Then attempt to delete a nonexistent ID and verify the CLI reports that no task matched. Check that the development database is ignored by Git. Commit the verified change. This evidence supports the narrow deletion feature; it does not claim that every future use is safe.

## Security review before release

Identify the trust boundaries added by the change. Does it accept a new input, read a new data source, store private information, or call an external service? Verify authentication and authorization at the endpoint that performs the action. Check output handling for HTML, SQL, shell, or file paths as appropriate. A JSON schema validates structure but cannot decide whether a user may access the selected record. If an AI model proposed the change, inspect the actual code path rather than relying on its claim that security was considered.

For a web deployment, verify configuration, environment variables, TLS, logging, and backup or rollback. Test the deployed artifact, not only the local checkout. Use a small canary path and monitor after release. If a test was skipped because a service was unavailable, record that fact with the risk it leaves open and an owner for the follow-up. Shipping is a decision supported by evidence, not a reward for reaching a green build.

## External dependencies and advisories

When a release adds a package, service, or model runtime, document its publisher, version, license, update source, and security bulletin channel. A package with a similar name to a trusted project may be unrelated. Inspect its origin before installation. For an existing dependency, check whether the installed version falls within a published affected range and whether a distributor has backported a fix. A vulnerability scan is a useful input, but it can miss a misconfiguration or report a vulnerability that is not reachable in this deployment.

## Final communication

A release summary should state what changed, why, how it was tested, and what remains uncertain. Include a link to the artifact or commit and the exact run path. If a requested feature was not implemented, say so directly. This makes the work reviewable by a teammate who did not read the development chat. The same discipline applies to a wiki article: a timestamp, cited claims, and a clear scope let readers understand when its technical guidance was checked.

## References

Git Project. (n.d.). *Git documentation*. Retrieved November 29, 2026, from https://git-scm.com/doc

Python Software Foundation. (n.d.). *sqlite3: DB-API 2.0 interface for SQLite databases*. Retrieved November 29, 2026, from https://docs.python.org/3/library/sqlite3.html

[← Home](../README.md)
