# Secrets management

> **Last updated:** 2026-11-30 20:00 UTC

> **Article status:** Researched draft · **Scope:** storing, distributing, using, and revoking machine credentials · **Sources checked:** 2026-11-30 · **Technical review:** pending

**Secrets management** governs credentials that software uses to authenticate or decrypt: API tokens, database passwords, private keys, signing material, and similar values. Its purpose is to ensure that each workload receives only the secret it needs, for only as long as it needs it, through a controlled path. Putting a value in a managed vault is one part of that work; inventory, authorization, runtime delivery, rotation, audit, and emergency revocation complete the lifecycle. A secret manager cannot protect a value after an authorized but compromised process reads it (GitHub, n.d.; National Institute of Standards and Technology [NIST], 2020).

## Background and terminology

A secret is distinguished from ordinary configuration by the consequence of disclosure. An endpoint URL may be public configuration, while the token used at that endpoint is a secret. Encryption keys also need purpose-specific controls: a key that encrypts data and a key that signs releases should not share authorization merely because both are stored in the same service. Human passwords have their own verifier and recovery requirements; this article focuses on machine credentials and operational secret distribution.

Static credentials remain valid until changed or expired. Short-lived credentials narrow the time available after disclosure, especially when issued to a specific workload identity. The issuer still needs a trustworthy way to identify the workload. A token delivered through an environment variable can leak through process inspection, debugging, or logs; a mounted file can leak through file permissions or backup. No delivery method removes the need for least privilege and careful handling after release.

## Mechanism

Start with an inventory mapping each secret to an owner, purpose, consuming service, environments, authorized identities, expiration, and recovery procedure. Create separate production and development values. Grant a workload read access only to the value it needs and deny broad listing where possible. Store the authoritative value in a managed service or another controlled repository designed for secrets, then have the runtime fetch or inject it through an authenticated channel. Protect the source of the workload's identity, because a secret manager that trusts any process running on a host inherits that host's compromise risk.

At use time, avoid emitting the value in command lines, exception messages, build artifacts, traces, or test fixtures. GitHub Actions provides repository, organization, and environment secrets, but a workflow still has to be trusted before receiving one. GitHub warns that redaction is not complete for every transformation of a value. Reviewing workflow code, restricting token permissions, and requiring protected deployment environments can matter more than the storage field in which the value was entered (GitHub, n.d.).

Rotation replaces a credential under a documented sequence: issue a new value, configure consumers, verify operation, revoke the old value, and monitor failures. Some services allow two valid keys for a transition; others require a brief interruption or coordinated change. For a signing key, verify what must continue to validate older signatures. For an encryption key, confirm whether old ciphertext depends on the previous key. Emergency revocation after suspected disclosure may prioritize containment over graceful overlap (NIST, 2020).

```mermaid
flowchart TD
  A[Workload identity] --> B[Policy check]
  B --> C[Secret service]
  C --> D[Short-lived delivery]
  D --> E[Authorized service use]
  E --> F[Audit, rotate, revoke]
```

*Figure 1. Machine-secret lifecycle at runtime. Alt text: a workload identity passes policy checks, receives a secret through a controlled service, uses it, and remains subject to audit, rotation, and revocation. Provenance: original diagram informed by GitHub Actions secret guidance and NIST key management; implementation details vary.*

## Applications and worked example

Imagine a GitHub Actions workflow deploying a wiki index to a hosting service. A long-lived administrator token in repository secrets would let any authorized workflow with access act broadly for months. A narrower design uses a deployment environment with approval and a token limited to the target project, or a short-lived federated credential if the provider supports it. The workflow reads the value only during deployment, avoids printing it, and records the deployment identity and commit. This is an illustrative architecture, not a test of the repository's actual deployment setup.

If a contributor can modify the workflow, the review should inspect whether pull-request content can reach a secret-bearing job. A secret stored in the correct UI location can still be exposed by a malicious workflow step. The team should test that untrusted contributions cannot run with production credentials, and that revoking the deployment identity blocks future deployments without disabling unrelated services. A successful push is evidence of a deployment operation, not proof that the credential never appeared in logs or artifacts.

## Failure modes, tradeoffs, and open questions

Copies proliferate. A credential can remain in a shell history, CI log, pasted issue, notebook, container layer, backup, or crash dump after removal from source code. Rotating the live value does not erase those copies, although it makes them unusable if revocation is complete. Discover exposed values through repository and artifact scanning, then verify that all dependent consumers have moved. Do not publish a suspected secret in a diagnostic ticket merely to document the incident.

Centralization creates an availability dependency. If the secret service fails, workloads that fetch at startup may be unable to restart, while workloads caching values may continue. Decide deliberately how long a cached value can live and how revocation reaches running processes. A highly privileged recovery identity can become a single point of compromise; protect it with separate controls and test recovery. Access logs can reveal unusual reads but cannot prove a retrieved value was never copied afterward.

Automatic rotation is useful only if consumers reload safely and validation catches failure. Rotating an unused credential on a calendar gives little benefit; rotating a critical credential without a fallback may cause an outage. Choose lifetime and process according to exposure, service behavior, and recovery needs. Prefer a credential that can be scoped and revoked over a shared master password that every integration knows.

## Operational verification

For a real workload, identify every secret it consumes, inspect the grant and service identity, and attempt a denied read from an unrelated identity. Run a controlled rotation and verify the old value stops working after the transition. Review workflow and service logs for accidental disclosure, including encoded or transformed forms, and confirm that backups and artifacts follow retention rules. This article did not access any production vault or rotate a credential; these steps are proposed checks.

## Related articles

- [Cryptographic key rotation](key-rotation.md)
- [Git](../tools/git.md)
- [Infrastructure as code review](infrastructure-as-code-review.md)
- [Topic index](../reference/topic-index.md)

## References

GitHub. (n.d.). *Using secrets in GitHub Actions*. GitHub Docs. https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets

National Institute of Standards and Technology. (2020). *Recommendation for key management: Part 1—General* (Special Publication 800-57 Part 1, Revision 5). https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final

## Editorial and verification record

The GitHub Actions guidance and NIST key-management publication were checked on 2026-11-30. Figure 1 and the deployment scenario are original. No credential, vault, or CI workflow was tested. Automated Markdown and link checks will be recorded with the batch; independent technical review is pending.
