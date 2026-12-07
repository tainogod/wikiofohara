# Verify Software Attestations Against Artifact Identity and Deployment Policy

*A valid signature is only the start; consumers must match the artifact digest, trusted builder, workflow identity, and intended release path.*

**By Wiki of Ohara Editorial · Published 2026-12-07T00:08:00-08:00**

![A downloaded artifact and its attestation enter a verifier that checks digest, signer, build identity, and release policy](../media/diagrams/software-attestation-verification-feature.svg)

*Figure 1. Verification combines cryptographic and policy checks before deployment. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original workflow based on GitHub artifact attestation and SLSA provenance guidance; no artifact was verified here.*

A software artifact attestation is a signed statement about an artifact and a process associated with it, such as a build. Verification asks whether the statement is authentic, refers to the exact bytes being installed, and satisfies a consumer's policy. A signature by a known system does not prove the source was safe or the build was intended for production. GitHub explicitly states that generating attestations has no security benefit unless consumers verify them (GitHub, n.d.-a).

The central object is the artifact digest. If a team verifies an attestation for one binary but deploys a rebuilt or repackaged copy, the earlier check no longer covers the deployed bytes. The provenance statement may identify source, workflow, builder, and parameters, but the consumer must decide which identities and release paths it trusts. SLSA describes provenance as evidence about how an artifact was produced, not a replacement for vulnerability review or runtime controls (SLSA, n.d.).

This entry focuses on the consumer's decision path. It uses GitHub's `gh attestation verify` documentation as a concrete example while keeping the policy concepts broader than one platform. No CLI command, artifact, or trust root was exercised for this article. The source check on 2026-12-07 establishes documented behavior, not a successful local verification result.

## Identify the Statement, Subject, and Trust Root

An attestation typically contains a statement with a subject digest and a predicate describing the claim. The signature and certificate or trust bundle support verification of who issued the statement. The verifier must check that the subject digest matches the local artifact it will consume. A filename alone is insufficient because different bytes can share a name. Keep the exact downloaded file and hash together with the verification record.

The trusted identity can be more specific than an organization name. A release policy may allow only a particular repository, workflow, branch or tag, reusable build workflow, and environment. GitHub's documentation shows verification options that constrain signer repository or organization (GitHub, n.d.-b). A broad trust rule can accept a valid attestation from the wrong project. Write the expected issuer and identity before running the verifier so a surprising result cannot be rationalized afterward.

The trust root and verification mode matter. Online verification can retrieve current attestation data and public trust material, while offline verification requires a correctly supplied bundle and trusted root (GitHub, n.d.-c). An offline process should record how that root was obtained and updated. Importing an arbitrary certificate supplied with the artifact defeats the purpose of independent trust.

## Translate Provenance into an Acceptance Policy

Start with a policy statement that names the artifact, source repository, build workflow, protected ref, and allowed release channel. A development build and a production release may share the same builder but should not be interchangeable. Verify the subject digest and signer identity first, then inspect the provenance predicate for the source and build conditions. SLSA's build levels organize stronger evidence and isolation expectations, but a consumer still needs its own acceptance criteria (SLSA, n.d.).

For a GitHub-hosted project, an illustrative command is `gh attestation verify PATH -R OWNER/REPO`. GitHub documents this form for a consumer verifying an artifact associated with a repository (GitHub, n.d.-b). Do not interpret a zero exit status as “safe to run.” Follow it with policy checks for the expected workflow identity, source ref, artifact type, and digest. The exact CLI flags and JSON output should be checked against the installed `gh` version before automating a gate.

Compare the attested statement with release notes and the artifact's distribution path. A valid build from an unexpected branch, a workflow modified without review, or a subject digest that differs from the release package should block deployment. Conversely, an attestation can be missing because a publisher has not adopted the feature, not because the artifact is malicious. The policy should define whether absence means reject, manual review, or a documented exception.

![A verification matrix distinguishes signature validity, subject digest match, trusted workflow, and approved release ref](../media/diagrams/software-attestation-verification-matrix.svg)

*Figure 2. Each check answers a different question about the artifact. Credit: Wiki of Ohara Editorial, original diagram. Provenance: GitHub verification guidance and SLSA provenance concepts; the matrix contains no measured results.*

## Walk Through a Controlled Release Check

Suppose a team downloads a command-line binary from a project release. The consumer saves the file, its URL, and a cryptographic hash, then obtains the project's attestation through the documented verifier. It confirms that the signed statement names the exact file digest and that the signer belongs to the expected repository and release workflow. This is an illustrative sequence; no real binary was checked for this entry.

Next the consumer checks the source ref against a protected release tag and verifies that the build workflow revision is allowed. It records the tool version, command, exit status, and relevant verified fields without copying sensitive credentials into a ticket. A machine-readable policy can enforce these comparisons in CI or deployment admission. A human reviewer should inspect exceptions and the trust policy itself.

Finally the consumer runs separate checks for known vulnerabilities, license obligations, malware indicators, and application behavior as appropriate. Provenance can help identify which source and builder produced the binary; it does not prove the code is free of defects. The deployment record should state which checks ran and which were omitted. This keeps a valid attestation from being mistaken for a comprehensive security approval.

## Recognize Failure Modes and Limits

The easiest verification error is checking the wrong file. Installers may unpack, modify, sign, or repackage artifacts after the attested build. Verify at the stage that matches the subject digest and record transformations to the deployed object. If a package manager changes bytes, look for an attestation covering the package or verify the transformed artifact through another trusted process. Do not silently carry a prior result forward.

Another error is trusting a signature without checking identity or predicate. A compromised but valid build workflow can produce a signed malicious artifact; a repository can also publish a build from an unintended branch. Branch protection, code review, workflow pinning, and independent build checks remain relevant. The attestation is evidence about origin and process under a stated trust model, not a guarantee of benign behavior.

Verification software and trust roots can change. A CLI update may alter default policy or supported bundle formats. GitHub's offline guidance calls for a custom trusted root when appropriate (GitHub, n.d.-c). Reproduce a gate in a test environment after updates and pin the verifier version used for a release. This article has not tested any current CLI build and cannot certify a particular workflow's output.

![A decision map separates acceptance, manual exception, and rejection when digest, signer, or release policy differ](../media/diagrams/software-attestation-verification-decisions.svg)

*Figure 3. An exception is an explicit decision, not a silent bypass. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of GitHub and SLSA guidance; no production policy is represented.*

## Preserve a Reviewable Verification Record

Store the artifact hash, attestation bundle or retrieval reference, verifier version, trusted root, expected identity, policy version, command, result, and reviewer decision. Link that record to the deployed digest. A later incident investigation can then distinguish “attestation existed” from “attestation was checked against a restrictive policy.” Keep the raw statement where retention and licensing permit.

Test negative cases in a nonproduction pipeline: wrong digest, wrong repository, wrong workflow, and missing attestation. Confirm that the gate rejects each case and logs a reason without dumping secrets. A passing sample alone does not prove the policy is restrictive. Record any manual override and who approved it. No such tests were executed for this article.

Revisit accepted identities when build workflows or release practices change. A reusable workflow, new signing root, or repository transfer can invalidate an old rule or broaden it unexpectedly. Require a change review before updating trust policy, and keep previous policy versions for historical interpretation. Independent technical review remains pending for this researched entry.

## What's Next?

Pick one artifact your organization installs and write the exact digest, signer, workflow, and release-ref requirements it should satisfy. Obtain an attestation from the publisher and verify it with the supported tool in a test environment. Then check the same gate against deliberately wrong identities and digests.

Record the results with the artifact and policy version, and keep vulnerability and behavior checks separate. A verified provenance statement can support a deployment decision only when its claims match the consumer's trust requirements. This article reports no live verification.

## Related Articles

- [SLSA provenance](slsa-provenance.md) — understand the build evidence model.
- [Container image provenance](container-image-provenance.md) — apply provenance to image distribution.
- [Software bill of materials](software-bill-of-materials.md) — inventory components for separate risk analysis.

## Sources and References

GitHub. (n.d.-a). *Artifact attestations*. GitHub Docs. https://docs.github.com/en/actions/concepts/security/artifact-attestations

GitHub. (n.d.-b). *Using artifact attestations to establish provenance for builds*. GitHub Docs. https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations

GitHub. (n.d.-c). *Verifying attestations offline*. GitHub Docs. https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/verify-attestations-offline

SLSA. (n.d.). *Provenance* (Specification 1.2). https://slsa.dev/spec/v1.2/provenance

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
