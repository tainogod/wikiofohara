# Git Commit Signing Proves a Key Signed Specific Commit Bytes

*A valid signature strengthens provenance only when key ownership, repository policy, review, and the final merged commit are checked together.*

**By Wiki of Ohara Editorial · Published 2026-12-06T00:19:55-08:00**

![A signer creates a commit and signature, a verifier checks bytes and key, then policy decides whether the result is trusted](../media/diagrams/git-commit-signing-feature.svg)

*Figure 1. Cryptographic verification and organizational trust are different decisions. Credit: Wiki of Ohara Editorial, original diagram. Provenance: synthesized from Git and GitHub documentation; no private key or real signature is represented.*

Git commit signing attaches a cryptographic signature to a commit object. A verifier can check whether the signed bytes match the commit and whether the signature corresponds to a known public key. Git supports verification of signed commits, while GitHub displays verification status for supported GPG, SSH, and S/MIME signatures (Git, n.d.-a; GitHub, n.d.-a). The signature is about a particular commit object, not a general approval of everything later built from it.

This distinction matters in collaborative repositories. A developer might sign a reviewed commit, but a merge, rebase, or automated rewrite can create a different commit with a new hash. A green badge on one earlier commit does not prove that a release artifact contains the same tree. Connect the signed object to branch protection, change review, build provenance, and the final deployed artifact.

Signing also depends on identity management. A valid key can belong to the wrong person, an unattended service, or an account whose credentials were compromised. GitHub's verified status reflects its checks and account configuration; it does not independently certify the author's intent or code quality (GitHub, n.d.-a). This article explains the mechanism, operational choices, and limits without claiming that a live repository was signed for this entry.

## Understand the Signed Object and Verification Result

A Git commit object records its tree, parents, author and committer information, message, and other headers. Signing binds a signature to the object content; changing the tree, parent, message, or metadata creates a different object and requires a new signature. This is why history rewriting changes commit identifiers even when the visible file edit looks similar. The signature protects integrity of the named object, not the reliability of its contents.

Git's `verify-commit` operation checks a signed commit, and Git configuration controls signing format and whether commits are signed by default (Git, n.d.-a, n.d.-b). A local verification result depends on available trust material and configuration. GitHub separately evaluates a pushed signature against keys associated with accounts and displays statuses such as Verified or Unverified (GitHub, n.d.-a). Record which verifier produced a status; a screenshot alone is weak audit evidence.

Signoff is a different mechanism. A `Signed-off-by` trailer is text in a commit message that can express a contribution attestation under a project's policy, but it is not a cryptographic signature. A cryptographic signature can coexist with that trailer, and either may be required by a repository. Do not use the words interchangeably in a policy or audit report. State whether the requirement concerns provenance, contribution terms, or both.

## Select and Protect a Signing Method

GitHub supports GPG, SSH, and S/MIME commit signatures and describes different account and key-management behavior for each (GitHub, n.d.-a). SSH can reuse familiar key infrastructure, while GPG supports its own expiry and revocation features. S/MIME is often managed in organizational certificate systems. The best choice depends on issuance, recovery, hardware protection, and how developers verify signatures locally and on the hosting platform.

Git can be configured with `gpg.format` for SSH signing and `commit.gpgSign` for default signing, among other settings (Git, n.d.-b). Those settings do not prove the selected private key is protected or that a commit was actually signed. Test with a harmless repository, inspect the resulting commit, and verify it from a separate checkout. Keep authentication and signing keys distinct when policy requires separation, even if the platform permits reuse.

Protect private keys with operating-system controls or hardware-backed storage where available. Plan for lost devices, departed staff, and key rotation before enforcing a mandatory-signature rule. A compromised signing key can produce valid-looking signatures until its use is detected and trust is revised. Keep an inventory of key fingerprints, owners, creation and retirement dates, and the policy that says which signatures count.

![Trust table separates signature validity, key ownership, contributor authority, and code review](../media/diagrams/git-commit-signing-trust.svg)

*Figure 2. A valid signature answers only one part of a release-trust question. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial interpretation of GitHub's verification documentation; statuses are illustrative.*

## Connect Signatures to Review and Branch Policy

For a pull request, inspect the signed commits and the final commit that reaches the protected branch. Merge strategies can generate a new merge or squash commit, so the repository should define whose signature must cover the final object. GitHub documents persistent verification records and special behavior for different commit and bot cases (GitHub, n.d.-a). Policy should be based on the actual branch history, not the assumption that every merge preserves a contributor's original commit unchanged.

Review remains essential. A properly signed malicious or mistaken change is still malicious or mistaken. Require independent review, status checks, and least-privilege workflows where the risk warrants them. A signature can help investigate who controlled a key at a point in time, but it cannot replace tests or human inspection. Treat a verified badge as one input to a release decision.

Automation needs an explicit identity model. A CI service may create commits or tags, and it should use a managed key or platform identity with narrow authority and observable rotation. Do not give an agent or workflow unrestricted access to a human developer's private key. When a bot signs, record which workflow authorized the change and what inputs produced it. A valid bot signature alone does not prove that its dependencies or prompts were safe.

## Investigate Failures and History Changes

An unsigned commit may reflect missing configuration, a client that bypassed signing, or an intentional policy exception. An unverified commit can result from key association, identity, signature format, or altered history. Diagnose the exact status and verifier output before asking a contributor to rewrite history. A force push can remove previously reviewed objects from the branch and requires renewed review of what is now present.

GitHub's persistent verification record means a badge may remain associated with a commit after a key is later rotated or revoked (GitHub, n.d.-a). That behavior preserves a historical assertion that the signature verified when pushed, but it is not a statement that the key is still trusted for new work. Incident response should identify the affected time window, commits, branches, and releases. Re-evaluate code and artifacts made during suspected key compromise rather than merely deleting the key.

Commit signing is not artifact signing. A build may include dependencies, generated code, and environment settings absent from the commit tree. To establish release provenance, record the source commit, build process, dependencies, and artifact digest with their own attestations. The commit signature contributes to that chain but does not prove the build ran as expected or that deployed bytes match a reviewed source tree.

![Verification workflow follows branch head, signed commit, review, build, and artifact digest](../media/diagrams/git-commit-signing-release.svg)

*Figure 3. Provenance must connect the signed commit to the delivered artifact. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of Git and GitHub documentation; the workflow is proposed, not tested here.*

## Establish an Auditable Signing Practice

Begin with a written policy identifying accepted signature methods, trusted keys, and which branch commits must be signed. Include how squashes, merges, bot commits, and emergency changes are handled. Configure a small test repository before enforcing the rule across active work. Verify that developers can sign and that a separate reviewer can inspect the same object and result.

At release time, record the protected branch's exact commit SHA, its signature status, review and check results, and the artifact digest. A simple checklist can reveal when a valid contributor signature is attached to a commit that never reached the release. Preserve audit evidence without copying private key material. If the repository host and local verifier disagree, investigate the key and policy context rather than choosing the favorable display.

No signing key or real commit signature was created or verified for this article. The commands and process described here come from official documentation, and the proposed workflow has not been deployed. An independent reviewer should assess any implementation against the organization's identity and release policies before it is called technically reviewed.

## What's Next?

Inventory who can commit to the protected branch and how their keys are issued and retired. Pilot one signing method, verify a test commit locally and on the host, then document the final merge behavior. Add a branch rule only after the exceptions and recovery path are clear.

Tie the resulting branch head to build and release evidence. Continue to review code and permissions even when every commit has a valid signature. The useful claim is narrow and strong: a particular trusted key signed a particular Git object, and the organization can trace what happened next.

## Related Articles

- [Git](../tools/git.md) — inspect commits and repository history.
- [GitHub branch protection](github-branch-protection.md) — enforce review and branch checks.
- [SLSA provenance](slsa-provenance.md) — connect source and build artifacts.

## Sources and References

Git. (n.d.-a). *git-verify-commit documentation*. https://git-scm.com/docs/git-verify-commit

Git. (n.d.-b). *git-config documentation*. https://git-scm.com/docs/git-config

GitHub. (n.d.-a). *About commit signature verification*. GitHub Docs. https://docs.github.com/en/authentication/managing-commit-signature-verification/about-commit-signature-verification

GitHub. (n.d.-b). *Managing commit signature verification*. GitHub Docs. https://docs.github.com/en/authentication/managing-commit-signature-verification

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
