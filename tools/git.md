# Git Records Reviewable Changes Through a Local Repository and Staging Area

*Learn how to install Git, inspect a staged change, commit on a branch, and check version and security guidance before sharing work.*

**By Wiki of Ohara Editorial · Published 2026-11-28T21:50:28-08:00**

![A working tree change enters Git's staging area and then a branch commit after review](../media/diagrams/git-feature.svg)

*Figure 1. A reviewed change moves from the working tree to the index and a commit. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Git Project (n.d.-b, n.d.-c); a local Git 2.56.1 workflow was checked on Linux for this revision.*

Git is a distributed version control system that records snapshots in a local repository. Practitioners use it to isolate a change, compare states, preserve a commit history, and exchange work with collaborators. The core Git commands run without a hosting service; GitHub and other hosts add separate remote storage and review features. This profile covers a small local workflow and the evidence needed to know what a commit actually contains.

The central distinction is between edited files, the staging area (also called the index), and the current commit. A file can contain a new edit that is absent from the staged snapshot. A commit records the snapshot prepared in the index, not every byte visible in the working directory (Git Project, n.d.-b). Reviewing both differences prevents an unintended omission or addition before sharing work.

The example uses a disposable repository and a fictitious runbook. It was executed on Linux with Git 2.56.1 for this revision; the older page recorded a Windows PowerShell test on Git 2.56.1.windows.1 on November 28, 2026, but that Windows environment was not rerun. The article explains costs, installation, branching, troubleshooting, and one documented security advisory without claiming every Git distribution behaves identically.

## Establish the Source, License, and Installed Binary

Git is free, open-source software distributed under the project's GPL version 2 license text (Git Project, n.d.-a). The project provides platform download links for Windows, macOS, and Linux. A team may use an operating-system package or managed distribution instead, so record the source that supplied its actual executable. Hosting plans, commercial support, and organization policy are separate from Git's license and local command behavior.

Install from the official project link or an approved package provider, then run `git --version`. On Windows, a build may append a `.windows.N` suffix; on another platform the text may differ. The version command identifies the executable selected by the current shell, but it does not prove the binary's origin or whether a distributor backported a fix. Record the path and provider when a security bulletin matters (Git Project, n.d.-d).

Choose a disposable directory for a first exercise. Set a repository-local name and email so the test cannot accidentally rely on a personal global identity. These values become commit metadata, not proof that the named person reviewed the work. Do not place credentials in the example repository. A local Git commit does not require a network connection or a remote account.

## Create a Branch and Inspect the Two Differences

The commands below are for a POSIX shell on Linux or macOS. They were executed with Git 2.56.1 in a temporary directory on December 5, 2026. On Windows PowerShell, use the existing profile's prior `Set-Content` and `Add-Content` file-writing syntax or an equivalent editor; the Git subcommands have the same purpose. The run creates only local files and commits.

```sh
mkdir git-runbook-example && cd git-runbook-example
git init -b main
git config --local user.name "Wiki Example"
git config --local user.email "wiki-example@example.invalid"
printf '# Service runbook\n' > README.md
git add -- README.md
git commit -m "Add service runbook"
git switch -c docs/health-check
printf 'Check the health endpoint before restarting.\n' >> README.md
git status --short
git diff -- README.md
git add -- README.md
git diff --cached -- README.md
git diff --cached --check
git commit -m "Document health check"
git status --short
git log -1 --format='%s'
```

The example names its branch explicitly so the exercise does not depend on a machine-wide default. Repository-local identity values keep the demonstration separate from a real contributor profile. The `--` before a path tells Git that the following argument is a filename rather than an option.

The unstaged diff should show the appended line before `git add`; the staged diff should show it afterward. In this revision's local test, `git diff --cached --check` returned successfully, the final short status was empty, and the last subject was `Document health check`. Those observations apply to the temporary Linux run, not an untested Windows host. Git's official `git-add` and `git-diff` manuals support the index and comparison behavior (Git Project, n.d.-b, n.d.-c).

![Git diff inspects working-tree edits while git diff --cached inspects the snapshot prepared for a commit](../media/diagrams/git-diffs.svg)

*Figure 2. Two diff views answer different questions before a commit. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Git Project (n.d.-b, n.d.-c) and the local workflow; diagram values are conceptual, not measured.*

## Diagnose a Missing Change Before Committing

If `git status --short` shows a modified file after a commit, the working tree still differs from the recorded snapshot. Run `git diff -- <path>` to inspect edits that were not staged. If a file was edited after an earlier `git add`, repeat the staged review before committing again. Git's documentation notes that `git add` captures file content at the time it runs; later edits are not automatically placed in the index (Git Project, n.d.-b).

If `git diff --cached -- <path>` is empty while the working-tree diff shows a change, the change has not been staged. If both show changes, the staged snapshot and working file differ. Use `git status --short --branch` to confirm the active branch before deciding which state belongs in the next commit. `git add -p` can stage selected hunks, but partial staging increases the need to review the resulting snapshot.

An “Author identity unknown” message means Git lacks the configured identity needed for the commit. The two `git config --local` lines in the example set it only for that disposable repository. A merge conflict or failed hook is a separate condition; do not respond by blindly retrying the commit. Read Git's message, inspect the index and working tree, and rerun relevant tests after resolving the actual cause.

## Check Releases and Security Advisories by Build

The Git project publishes release notes and security advisories. A dated example is GHSA-8h77-4q3w-gfgv, published May 14, 2024, concerning recursive clones on case-insensitive filesystems with symlink support (Git Project, 2024). Its advisory lists affected versions and patched upstream releases, including 2.45.1, 2.44.1, 2.43.4, 2.42.2, 2.41.1, 2.40.2, and 2.39.4. Those are fixes for that advisory, not a timeless list of all secure Git versions.

Compare the actual executable and provider bulletin with the advisory's full affected ranges. A Linux distribution or vendor build may backport a correction without adopting the upstream version number. Conversely, a version check alone does not establish that a locally installed binary was built from the claimed source. Follow the upstream advisory feed and the distributor's maintenance channel for the platform in use.

The referenced advisory describes a clone-time risk under specific filesystem and symlink conditions; it does not mean every local commit is affected. Keep that boundary clear when reporting exposure. The earlier page's Windows PowerShell test and this revision's Linux test establish only their recorded workflows. Neither is an independent security evaluation of the Git binary or a proof that all repository content is safe.

![A Git security review compares installed build and provider against advisory affected and patched ranges](../media/diagrams/git-advisory-check.svg)

*Figure 3. Advisory applicability requires build and environment context. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Git Project (2024) and official release documentation; no exploit or binary inspection was performed.*

## Use the Commit as Evidence With Defined Limits

Before sharing a change, inspect `git status`, the staged diff, and the checks relevant to the modified files. The commit identifies a repository snapshot and its parents. It does not establish that a source citation is true, a test was meaningful, or a human reviewer approved the work. Record those separate results in a review or release process.

A branch isolates the work while it is being prepared. When another contributor changes the remote branch, fetch its current state and reconcile before pushing. Do not force-update a shared branch to hide a conflict. The [software tools catalog](README.md) distinguishes Git from other workflow tools, and [secure software development lifecycle](../articles/secure-software-development-lifecycle.md) covers wider review and release practices.

Keep local tests and environment notes attached to consequential examples. The POSIX workflow here is small enough to rerun, but its observed result does not cover different shells, hooks, repository settings, or server policy. Version and security claims should be refreshed against the upstream project and the build provider when a team deploys or updates Git. Independent technical review of this profile remains pending.

## What's Next?

Run the example in a disposable directory, then deliberately edit `README.md` after staging and compare the two diff views. Confirm which content reaches the next commit. Record the Git version, shell, final status, and commit subject so the observation is tied to an environment.

For a real project, add the team's test and review checks before publishing the branch. Check current release notes and applicable advisories for the exact build being used. This revision's Linux workflow was run locally, but no Windows retest, remote push, binary provenance inspection, or independent review was performed.

## Related Articles

- [Software tools catalog](README.md) — selecting a tool by its workflow.
- [Secure software development lifecycle](../articles/secure-software-development-lifecycle.md) — review and release controls around commits.
- [Dependency pinning](../articles/dependency-pinning.md) — recording software versions used by a project.

## Sources and References

Git Project. (n.d.-a). *COPYING* [Software license]. GitHub. https://github.com/git/git/blob/master/COPYING

Git Project. (n.d.-b). *git-add documentation.* https://git-scm.com/docs/git-add

Git Project. (n.d.-c). *git-diff documentation.* https://git-scm.com/docs/git-diff

Git Project. (n.d.-d). *Install Git.* https://git-scm.com/downloads/

Git Project. (2024, May 14). *Recursive clones on case-insensitive filesystems that support symlinks are susceptible to remote code execution* (GHSA-8h77-4q3w-gfgv). GitHub. https://github.com/git/git/security/advisories/GHSA-8h77-4q3w-gfgv

## About the Author

Wiki of Ohara Editorial prepared this researched tool profile from the cited Git project sources and a recorded local example. No individual author, credential, or independent reviewer is asserted. Independent review remains pending.
