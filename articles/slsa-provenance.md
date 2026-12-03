# SLSA provenance

> **Last updated:** 2026-12-03 08:00 UTC
>
> **Article status:** Researched draft · **Scope:** Structure and interpretation of SLSA build provenance attestations · **Sources checked:** 2026-12-03 · **Technical review:** pending

**SLSA provenance** is a structured attestation about how one or more software artifacts were built. It names the artifact subject, describes the build definition, and identifies the builder and run details. Its purpose is to let a consumer evaluate whether an artifact came from an expected build process. The document is evidence, not a self-validating certificate of safety. A verifier must authenticate the attestation, bind its subject to the exact artifact under consideration, and compare its claims with a policy (SLSA, n.d.-a, n.d.-b).

## Background and terminology

Supply-chain Levels for Software Artifacts (SLSA) defines build levels and a provenance predicate. The provenance is commonly carried in an in-toto statement. The statement's `subject` identifies output artifacts by name and digest. The `predicateType` identifies the SLSA provenance schema, while the `predicate` contains `buildDefinition` and `runDetails`. In SLSA version 1.2, the predicate type remains `https://slsa.dev/provenance/v1`; the version in the documentation URL is not the predicate type to place in the attestation (SLSA, n.d.-a).

The **build definition** describes what was requested: a build type, external parameters, optional internal parameters, and resolved dependencies. The **run details** identify the builder and may record execution metadata and byproducts. The distinction is practical. A consumer may need to verify that external parameters, such as a source repository and branch, match its release policy. It also needs to trust the builder to have reported those parameters faithfully. A field is only as meaningful as the build type that defines it (SLSA, n.d.-a).

## Mechanism

A trusted build platform receives a build request, obtains inputs, executes the build, and emits an attestation for the produced artifact. The statement records subject digests and the SLSA predicate. A consumer retrieves the artifact and statement, verifies the statement's authenticity, checks the exact subject digest, and evaluates the predicate. SLSA's verification guidance emphasizes expectations about the builder and build process; accepting any syntactically correct statement would not establish provenance (SLSA, n.d.-a, n.d.-b).

```mermaid
flowchart TD
  A["Build inputs"] --> B["Trusted builder"]
  B --> C["Artifact and digest"]
  B --> D["Provenance statement"]
  C --> E["Consumer verification"]
  D --> E
```

*Figure 1. Original editorial build-provenance relationship. Alt text: build inputs enter a builder, which produces both an artifact digest and a provenance statement that the consumer checks together. Provenance: created from SLSA version 1.2; no external image is reused.*

The verifier should check at least the statement type and predicate type, expected signer or build service identity, subject digest, build type, source revision, external parameters, and builder ID. It should reject an unexpected builder or an attestation for a different artifact even if the signature is valid. It should also understand the build type's semantics before judging parameters. A key signed by an approved organization can still attest an unapproved repository or workflow. Authenticity and authorization answer different questions (SLSA, n.d.-b).

`resolvedDependencies` can improve traceability by naming inputs and digests, but the completeness guarantee depends on the build level and platform. A verifier should not assume that every transitive download appears in every attestation. Similarly, `runDetails.metadata` may aid investigation, but timestamps alone do not prove that a build was isolated from another tenant. SLSA assigns meaning to builder identity and level requirements; the consumer must know which guarantees the particular builder claims and has actually established (SLSA, n.d.-a, n.d.-c).

## Applications and worked example

Consider a **hypothetical** release policy for a command-line tool. The organization permits artifacts built from a protected release tag in one source repository by a designated hosted builder. A candidate package has a SHA-256 digest and an associated SLSA attestation. The verifier checks the signature, confirms the attested subject digest equals the downloaded package, reads the build type and external parameters, and compares the source revision and builder ID with the policy. A valid signature with a different source repository must fail the release decision.

A useful negative-test set includes a package whose bytes changed after attestation, a statement signed by an untrusted key, a permitted builder with a different source revision, and an unexpected external parameter that influences the build. The system should report which condition failed without leaking secrets from the provenance. These are test cases for an implementation, not results from this article. No artifact or attestation was downloaded or verified here.

The same format can describe container images, libraries, or other build outputs, but the release verifier must know which digest represents the deployed object. For an OCI image, that may be an image manifest or index digest; the related container image provenance article covers deployment binding. This entry focuses on the SLSA statement's structure and the policy decision over its fields. The two articles answer different questions: what a provenance predicate means, and how to apply origin evidence to a container deployment.

## Failure modes, tradeoffs, and open questions

A forged or self-asserted provenance file can look convincing. Without an authenticated builder identity and protected build process, the fields may be merely claims supplied by whoever controlled the build. A verifier that checks only the signature but not the subject digest can approve the wrong artifact. A verifier that checks only the digest but not the source or builder can accept a malicious but correctly identified build. These are separate controls, and each should have a negative test (SLSA, n.d.-b).

SLSA provenance also does not prove the source code is benign, dependencies are vulnerability-free, or a production deployment has not been altered. It narrows uncertainty about how an artifact was produced when the builder and policy are trustworthy. Source review, dependency analysis, reproducible-build comparison where available, deployment admission checks, and runtime monitoring address other risks. An attestation can be valuable even at a lower build level, provided the consumer does not claim guarantees beyond that level.

Finally, versioning deserves care. The documentation can evolve while the major predicate type remains stable. Parse according to the applicable schema and allow only compatibility that the specification supports. Record the SLSA specification version, verifier version, policy version, attestation identity, and artifact digest with the release. If a later investigation changes the trusted-builder policy, those records allow the organization to identify which past artifacts need review.

## Related articles

- [Container image provenance](container-image-provenance.md)
- [Software bill of materials](software-bill-of-materials.md)
- [Dependency pinning](dependency-pinning.md)

## References

SLSA. (n.d.-a). *Build: Provenance (version 1.2)*. https://slsa.dev/spec/v1.2/build-provenance

SLSA. (n.d.-b). *Build: Verifying artifacts (version 1.2)*. https://slsa.dev/spec/v1.2/verifying-artifacts

SLSA. (n.d.-c). *Build track basics (version 1.2)*. https://slsa.dev/spec/v1.2/build-track-basics

## Editorial and verification record

SLSA version 1.2 provenance, verification, and build-track documentation were checked on 2026-12-03. The figure and package scenario are original. No build, signature, or attestation was technically verified. The article distinguishes format validity from a trusted builder and release-policy decision. Independent technical review is pending.
