# Dependency pinning

> **Last updated:** 2026-11-30 20:01 UTC

> **Article status:** Researched draft · **Scope:** fixing dependency identity and version in software builds and workflows · **Sources checked:** 2026-11-30 · **Technical review:** pending

**Dependency pinning** records a specific version or immutable artifact identity for code and tools a build consumes. It makes a later build less likely to receive different upstream content merely because a tag, branch, or version range moved. A pin can be a package version with a lockfile and integrity digest, a container digest, or a Git commit SHA. Pinning improves reproducibility and narrows one supply-chain attack path, but it does not prove that the pinned content is safe. Teams must verify provenance, review updates, and replace vulnerable pins when fixes arrive (GitHub, n.d.-a, n.d.-b).

## Background and terminology

A dependency can be direct, such as a library named in a manifest, or transitive, such as a library selected by another library. Version ranges let an installer choose an acceptable version at resolution time. A lockfile records a resolved graph for a particular package ecosystem and often includes hashes. A digest identifies artifact bytes, while a Git commit identifies a repository tree and history point. Each has different trust properties: a digest says the bytes match an expected value, but the team still needs to establish that the expected value came from the intended publisher.

CI workflows also depend on actions and reusable workflows. GitHub notes that action tags and branches can move. Its current guidance prefers workflow dependency lockfiles, which record exact commits and source-repository identity, for supported workflows; full-length commit SHA pinning remains an alternative when a lockfile is unavailable. A reusable workflow may need its own full SHA reference. The chosen mechanism should cover both visible and transitive action dependencies rather than relying on a readable tag alone (GitHub, n.d.-a, n.d.-b).

## Mechanism

At authoring time, declare the dependency and generate a lock or immutable reference using the ecosystem's supported tooling. Review the resolved package name, source, version, and integrity metadata. Commit the lockfile with the manifest so reviewers can see changes to transitive packages. In CI, use the locked install mode, which fails if the manifest and lock disagree, rather than silently resolving new versions. The equivalent for containers is to deploy by image digest while keeping a human-readable version label for context.

When updating, identify why the change is needed: security fix, compatibility, performance, or planned feature. Review release notes and provenance, compare the dependency graph before and after, run tests, and deploy through an appropriate rollout. Automated dependency-update bots can prepare changes, but their pull requests still need review. A security fix may be urgent; an old pin can preserve a known vulnerability indefinitely if nobody owns the update process.

For GitHub Actions, inspect the source repository and selected commit. A full SHA pin prevents a movable tag from silently changing the code selected by the workflow, but it does not stop harmful code already present at that commit, compromise of a different build input, or malicious behavior in a dependency fetched at runtime. A lockfile improves coverage of transitive action dependencies and source identity where supported. Separate workflow permissions and secret access still limit damage if an action misbehaves (GitHub, n.d.-a).

```mermaid
flowchart TD
  A[Declared dependency] --> B[Resolve exact artifact]
  B --> C[Lock version and digest]
  C --> D[Review source and changes]
  D --> E[Build and test]
  E --> F[Monitor and update]
```

*Figure 1. Dependency control cycle. Alt text: a dependency is resolved, locked, reviewed, tested, then monitored for updates. Provenance: original diagram informed by GitHub workflow dependency guidance; package-specific commands are omitted.*

## Applications and worked example

Consider a hypothetical GitHub Actions workflow that invokes a third-party build action by a major-version tag. A reviewer sees no workflow diff between Monday and Tuesday, yet the tag can resolve to a different commit. Changing the reference to a verified full commit SHA, or adopting a supported workflow dependency lockfile, makes the selected action code stable until a reviewed update. The team should also record the upstream release corresponding to the commit so future maintainers can understand why it was chosen. This example describes expected version-resolution behavior; it was not executed against a repository.

For a software package, imagine a manifest allowing all compatible minor releases while its lockfile resolves version 2.3.4 with an integrity digest. A locked CI install uses the recorded graph. If a developer updates the manifest but forgets the lockfile, CI should fail or flag the mismatch instead of choosing a new package silently. The specific command depends on the package manager. A lockfile generated on one platform may still leave platform-specific binaries or optional dependencies to consider, so test on the actual build environment.

## Failure modes, tradeoffs, and open questions

Pins can create false confidence. A compromised release can be pinned faithfully, and a malicious package can retain the same version in an untrusted mirror if integrity verification is absent. Confirm the registry or repository identity, expected digest, signatures or attestations where available, and maintain an audit trail for the approved artifact. A checksum copied from the same compromised download page does not provide an independent trust anchor.

Reproducibility extends beyond dependency names. Build tools, compiler flags, operating-system image, architecture, network downloads, and environment variables can change output. Pin the inputs that materially affect the result and document the remainder. Containers pinned by digest can still fetch content after startup; an image digest only fixes the image layers. Likewise, a GitHub Action pinned to a commit may download external scripts during its run.

Frequent updates have cost, but indefinite pins accumulate exposure. Maintain a cadence for routine updates and an expedited path for exploited flaws. Test the rollback plan, especially where a database schema or generated artifact cannot safely return to an older dependency. A dependency update should not be treated as a formatting-only change because transitive code executes with the application's privileges.

## Operational verification

In a controlled repository, run the package manager's locked installation twice from a clean environment and compare resolved package identities, then alter the manifest without updating the lock and confirm CI rejects the mismatch. For a workflow, inspect the lockfile or full SHA references and verify the source repositories. Review the permissions and network downloads used by each action. These are suggested checks; no package installation or workflow run was performed for this article.

## Related articles

- [Software bill of materials](software-bill-of-materials.md)
- [Git](../tools/git.md)
- [Infrastructure as code review](infrastructure-as-code-review.md)
- [Topic index](../reference/topic-index.md)

## References

GitHub. (n.d.-a). *Secure use reference for GitHub Actions*. GitHub Docs. https://docs.github.com/en/actions/reference/security/secure-use

GitHub. (n.d.-b). *Workflow dependency lockfiles*. GitHub Docs. https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles

## Editorial and verification record

Both GitHub documentation pages were checked on 2026-11-30. Figure 1 and the examples are original. No dependency graph, lockfile, or workflow was executed. Repository structure and internal links will be checked automatically; independent supply-chain review is pending.
