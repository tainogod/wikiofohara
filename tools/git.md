# Git

> **Last updated:** 2026-11-29 08:23 UTC

> **Sources checked:** 2026-11-28 · **Workflow tested:** Git 2.56.1.windows.1, Windows PowerShell · **Independent review:** Pending

Git is a distributed version control system. Use it to preserve checkpoints, isolate a change on a branch, compare changes, and share commits for review. Git runs locally. Repository hosts such as GitHub provide remote storage, pull requests, and other collaboration services with separate terms.

## Cost, license, and installation

Git is free and open source under GPL version 2. The Git project provides installation links for Windows, macOS, and Linux. Follow the instructions for your platform, reopen the terminal, and run `git --version`. On Windows it is normal for the version to include a `.windows.N` suffix (Git Project, n.d.-b, n.d.-d).

## Basic usage: review a change before committing

1. In a new empty directory, create a repository with an explicit branch name. Set an identity for this disposable repository.

   ```powershell
   git init -b main
   git config --local user.name "Wiki Example"
   git config --local user.email "wiki-example@example.invalid"
   Set-Content -Encoding ascii -Path README.md -Value "# Service runbook"
   git add -- README.md
   git commit -m "Add service runbook"
   ```

2. Create a branch and edit the tracked file. Run `git status --short` and look for an unstaged modification to `README.md`.

   ```powershell
   git switch -c docs/health-check
   Add-Content -Encoding ascii -Path README.md -Value "Check the health endpoint before restarting."
   git status --short
   git diff -- README.md
   ```

3. Stage the file, inspect what will enter the commit, and confirm the final result.

   ```powershell
   git add -- README.md
   git diff --cached -- README.md
   git diff --cached --check
   git commit -m "Document health check"
   git status --short
   git log -1 --oneline
   ```

   The final status should print nothing, and the log should show `Document health check`. The exercise uses only local commands (Git Project, n.d.-c).

## Options and troubleshooting

```mermaid
flowchart LR
    W["Working tree"] -->|git add| I["Index / staged snapshot"]
    I -->|git commit| H["New commit at branch tip"]
```

*Figure 1. Files move from the working tree to the staged snapshot and into a commit. The two diff commands in the table inspect different stages of that workflow.*

| Command or option | When to use it |
| --- | --- |
| `git status --short --branch` | Check the active branch and summarize changes. |
| `git diff -- <path>` | Review unstaged changes to a tracked file. Use status to identify untracked files. |
| `git diff --cached -- <path>` | Compare staged content with the current commit. |
| `git add -p -- <path>` | Review and stage selected hunks from an edited tracked file. |
| `git diff --cached --check` | Flag whitespace errors or conflict markers introduced by staged changes. |

The working tree contains files you edit. The index contains the snapshot you are preparing. `HEAD` normally identifies the current branch's tip. If you edit a file after staging it, inspect both diffs. Stage it again only if the new edit belongs in the commit. If a commit reports “Author identity unknown,” set the two repository-local identity fields from step 1 (Git Project, n.d.-c).

## Version history and security bulletins

The upstream [release notes archive](https://github.com/git/git/tree/master/Documentation/RelNotes) lists changes by version. For example, the 2.45 release series included 2.45.1, one of several maintenance releases addressing CVE-2024-32002. Compare the version of your actual executable with the upstream advisory and your operating system or distribution bulletin. Distributors may backport security fixes (Git Project, 2024, n.d.-e).

| Bulletin | Who should check | Fixed versions and action |
| --- | --- | --- |
| [CVE-2024-32002 / GHSA-8h77-4q3w-gfgv](https://github.com/git/git/security/advisories/GHSA-8h77-4q3w-gfgv) | Users on affected Git releases who recursively clone repositories on case-insensitive filesystems with symlink support. The advisory describes a risk of code execution during a clone. | The first fixed upstream versions in the listed branches include 2.45.1, 2.44.1, 2.43.4, 2.42.2, 2.41.1, 2.40.2, and 2.39.4. Consult the full affected ranges. Install a supported fixed build from your provider. |

Check the [upstream advisory feed](https://github.com/git/git/security/advisories) for other bulletins. A historical fix establishes the floor for that specific issue.

## Support and APA references

Use `git help <command>` for the manual. The Git community page explains how to ask questions and report bugs (Git Project, n.d.-a).

Git Project. (n.d.-a). *Community*. https://git-scm.com/community

Git Project. (n.d.-b). *COPYING* [Software license]. https://github.com/git/git/blob/master/COPYING

Git Project. (n.d.-c). *Git reference manual*. https://git-scm.com/docs/git

Git Project. (n.d.-d). *Install Git*. Retrieved November 28, 2026, from https://git-scm.com/downloads/

Git Project. (n.d.-e). *Release notes* [Release archive]. Retrieved November 28, 2026, from https://github.com/git/git/tree/master/Documentation/RelNotes

Git Project. (2024). *Recursive clones on case-insensitive filesystems that support symlinks are susceptible to remote code execution* (GHSA-8h77-4q3w-gfgv). https://github.com/git/git/security/advisories/GHSA-8h77-4q3w-gfgv

[Tools catalog](README.md) · [Operating systems and software](../it/systems.md)
