# Review and ship

> **Last updated:** 2026-11-29 08:23 UTC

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

[← Home](../README.md)
