# Dependency Pinning Fixes Build Inputs While Preserving Update Responsibility

*Use lockfiles, commit identities, and image digests to control what runs, then verify provenance and maintain timely, reviewed updates.*

**By Wiki of Ohara Editorial · Published 2026-11-30T12:04:36-08:00**

![A declared dependency resolves to an exact artifact, is reviewed and locked, then receives monitored updates](../media/diagrams/dependency-pinning-feature.svg)

*Figure 1. A pin is one step in a continuing dependency control cycle. Credit: Wiki of Ohara Editorial, original diagram. Provenance: conceptual synthesis of GitHub Actions, npm, and Docker documentation, checked 2026-12-03; no build result is depicted.*

Dependency pinning fixes the identity of code or an artifact that a build, workflow, or deployment consumes. A package lockfile can record a resolved graph, a Git commit identifies a repository revision, and a container digest identifies image content. Each makes an unexpected change at a moving reference less likely. None establishes that the selected content is benign, correctly built, or still safe months later.

The distinction matters in GitHub-based operations because a workflow can execute third-party actions with repository permissions and access to configured secrets. A readable major-version tag may point to a different commit later. A package version range can resolve to a newer dependency without a manifest edit. Pinning moves these changes into an explicit update decision that reviewers can inspect.

This article explains the identities being pinned, how locks work in package and workflow ecosystems, and where they stop. It uses hypothetical change-review examples and proposes checks for a controlled repository. No package installation, container pull, or GitHub Actions run was performed for this revision. The exact behavior of a deployed toolchain should be verified there.

## Identify the Artifact Behind a Friendly Name

A manifest names direct dependencies, but a build also receives transitive packages selected through those dependencies. A version range describes acceptable releases rather than the single release installed today. A lockfile records a resolved graph for an ecosystem and may carry integrity values. The manifest and lock should be reviewed together so a transitive change is visible even when the direct declaration did not move.

Tags, branches, versions, commit SHAs, and content digests make different promises. A tag or branch is a repository reference that can move. A full Git commit SHA selects a specific revision of one repository, while a container digest selects particular image content in a registry. Docker documents image pulling by digest as a way to pin an immutable image identifier (Docker, n.d.).

An exact identifier still needs a trustworthy selection process. A digest copied from an untrusted source can faithfully select an unwanted artifact. Record the registry or repository identity, release context, and reason for the chosen value. Where signatures or attestations are available, evaluate them separately; matching a hash proves sameness to an expected value, not publisher legitimacy or code safety.

## Lock Package and Workflow Resolution

For npm, `npm ci` performs a frozen install from the lockfile and does not rewrite the manifest or package lock. The npm CLI 11 documentation states that it errors when the package manifest and lock disagree, and notes that install flags affecting the dependency tree may need to match those used to create the lock (npm, n.d.). This is more suitable for a controlled CI install than silently re-resolving a changed graph. Other package managers have their own locked modes and platform behavior.

GitHub Actions dependencies can be pinned to full-length commit SHAs. GitHub also documents workflow dependency lockfiles that record exact action commits and source-repository identities, including transitive action dependencies (GitHub, n.d.-a, n.d.-b). Its current documentation says lockfile coverage does not include dependencies of reusable workflow calls; the called repository needs its own lockfile for full coverage. Review that boundary rather than assuming one lock covers all invoked code.

A workflow file can remain readable while its lockfile fixes the resolved action identity. That convenience makes the lockfile itself a security-sensitive review artifact. Protect changes to it with ownership and review rules, and inspect the selected source repository and commit when updating. Permissions for `GITHUB_TOKEN` and access to secrets remain separate controls because pinned code can still behave harmfully.

![Package locks, action commits, workflow lockfiles, and container digests fix different portions of a build](../media/diagrams/dependency-pinning-identities.svg)

*Figure 2. Four common pin types and the inputs each fixes. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original comparison informed by npm, GitHub Actions, and Docker documentation, checked 2026-12-03; coverage is conceptual, not a product test.*

## Review a Change Before Updating the Pin

Imagine a workflow invoking a third-party build action by a major-version tag. The workflow text is unchanged between two runs, yet the tag can resolve to a newer upstream commit. Selecting a reviewed full commit SHA, or using a supported workflow lockfile, makes the action revision explicit. The team should retain the human-readable release and upstream repository alongside the hash for future maintainers.

Now imagine a package manifest accepting compatible minor releases while a lockfile resolves one version with an integrity value. A locked CI install should use that resolved graph. When a developer changes the manifest without updating the lock, the mismatch should fail rather than silently select a different package. This illustrates npm's documented behavior; no example repository was executed for this article.

Review an update as a code change. Check why it is needed, compare the direct and transitive dependency graph, inspect release notes and provenance, and run relevant tests. A bot can propose the patch but does not decide whether a new artifact is trusted. Record the owner, approval, test environment, and rollback considerations when the dependency affects production behavior.

## Understand What a Pin Cannot Guarantee

A compromised release can be pinned perfectly. An action fixed to a commit can download another script at runtime, and a container fixed by digest can fetch mutable content when it starts. Reproducibility also depends on compilers, base images, architecture, build flags, environment variables, and network inputs. Document which inputs remain outside the lock rather than calling a build fully reproducible on the strength of one hash.

Long-lived pins can preserve known vulnerabilities. Set a routine update cadence and an expedited path for important fixes, with tests and staged rollout appropriate to the service. The risk from a moving reference is different from the risk of never moving. A useful program controls both by making updates deliberate and timely.

Coverage varies across ecosystems and tool versions. A lockfile may capture one platform's optional packages but not another's, and a workflow lockfile has defined scope. GitHub's documentation specifically distinguishes action dependencies from dependencies of reusable workflow calls (GitHub, n.d.-b). Inspect the actual dependency graph and the tool's current rules before claiming complete coverage.

![Three independent questions ask whether selected bytes are stable, the source is trusted, and the pin is still current](../media/diagrams/dependency-pinning-checks.svg)

*Figure 3. Stability, provenance, and maintenance require separate evidence. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of GitHub, npm, and Docker guidance, checked 2026-12-03; no measured security result is implied.*

## Verify the Lock in a Controlled Repository

Start with a clean checkout and the package manager's documented locked-install mode. Record tool version, platform, manifest and lock hashes, and the resolved dependency identities. Repeat the install under the same conditions, then change a disposable manifest without updating the lock and observe whether the command rejects the mismatch. These steps are proposed checks, not tests performed for this article.

For workflows, inspect every external action reference and any workflow dependency lockfile. Verify the source repository, full commit identifier, lockfile scope, and separate reusable workflow references. Check workflow permissions and secret exposure independently. A source commit that is fixed but given excessive privileges can still create a serious failure.

For containers, inspect the image name and digest used by the deployment, then identify any later network downloads or mutable mounts. Test an update and rollback path with real service data before relying on it operationally. Log the exact commands and outcomes so a reviewer can distinguish observed stability from a design assumption. This revision checked sources and repository artifacts only; independent supply-chain review remains pending.

## What's Next?

Choose one high-privilege workflow or production build and list every external code source it can execute. Mark which sources are selected by a moving tag or range, which are locked, and which can fetch new content at runtime. Fix the most consequential gaps with a reviewed identity and reduced privileges.

Then schedule the next update rather than treating the pin as a permanent approval. Record how the artifact was selected, what changed, and which tests passed in the actual environment. A good pin makes change visible; ongoing review keeps that fixed choice fit for use.

## Related Articles

- [Software bill of materials](software-bill-of-materials.md)
- [Git](../tools/git.md)
- [Infrastructure as code review](infrastructure-as-code-review.md)

## Sources and References

Docker. (n.d.). *docker image pull*. Docker Docs. https://docs.docker.com/reference/cli/docker/image/pull/

GitHub. (n.d.-a). *Secure use reference*. GitHub Docs. https://docs.github.com/en/actions/reference/security/secure-use

GitHub. (n.d.-b). *Workflow dependency lockfiles*. GitHub Docs. https://docs.github.com/en/actions/concepts/security/workflow-dependency-lockfiles

npm. (n.d.). *npm-ci* (npm CLI Version 11). npm Docs. https://docs.npmjs.com/cli/v11/commands/npm-ci/

## About the Author

Wiki of Ohara Editorial prepared this article. No individual author, credential, or independent technical reviewer is attributed to this revision.
