# Least privilege

> **Last updated:** 2026-12-01 08:06 UTC

> **Article status:** Researched draft · **Scope:** assigning and maintaining minimum permissions for people and workloads · **Sources checked:** 2026-12-01 · **Technical review:** pending

**Least privilege** is the practice of giving a person, process, or service only the access needed for assigned work. It reduces the harm possible from mistakes, misuse, or compromise of that identity. The principle applies to operations, resources, data, and duration: permission to read one repository for an hour is narrower than permission to administer every repository indefinitely. NIST control AC-6 addresses limiting user and process privileges to what assigned tasks require (National Institute of Standards and Technology [NIST], 2020).

## Background and terminology

Authentication establishes who or what is making a request. Authorization decides what that identity may do. A role is one way to bundle permissions, while an access-control list, policy document, or capability can express more specific grants. Least privilege is a design criterion for those grants, not a particular access-control product. A service account with no human login can still be overprivileged if it can read secrets or modify systems outside its workload's purpose.

Permission scope has several dimensions. The action may be read, write, delete, administer, or delegate. The object may be a file, bucket, API, project, or tenant. Conditions may restrict branch, environment, network path, approval, or time. A policy that limits actions but covers every object can still be broad; a policy that limits objects but allows all actions can be equally dangerous. The reviewer should examine the effective permission after group membership, inherited roles, and implicit service defaults are applied.

## Mechanism

Start by documenting the task and the resources it actually needs. Create a role or grant that permits those operations and denies unrelated access. Prefer separate identities for distinct workloads or environments so one leaked credential does not cross boundaries. For privileged human work, use a normal account for daily tasks and a controlled elevation path for administration. Record who approved the grant, why, when it expires, and which system enforces it.

Test the permission from the principal's point of view. Confirm that required operations succeed and nearby prohibited operations fail. For a CI workflow that publishes a site, a token may need to update one deployment target but should not automatically administer billing, read every repository secret, or change organization policies. A GitHub Actions job can also have token permissions scoped for that job rather than relying on broad defaults. The actual permission model differs among platforms, so the test must run against the deployed configuration.

```mermaid
flowchart TD
  A[Document task] --> B[Select required actions and resources]
  B --> C[Grant bounded permission]
  C --> D[Test allowed and denied paths]
  D --> E[Monitor use and expire grant]
```

*Figure 1. Least-privilege grant lifecycle. Alt text: a task is mapped to required actions and resources, a bounded grant is tested, then monitored and expired. Provenance: original diagram based on NIST AC-6 principles; platform-specific policy syntax is omitted.*

## Applications and worked example

Suppose a hypothetical incident responder needs to inspect logs for one application. A broad cloud administrator role would work, but it also permits unrelated changes and access to other data. A read-only role limited to the relevant log workspace meets the immediate task. If the responder must isolate an affected host, a separate time-limited response permission can be approved for that action. The two grants make the emergency action visible and keep routine investigation narrower. This is an illustrative design, not a tested cloud policy.

An AI agent using connected tools needs the same discipline. Granting read access to a project does not imply permission to delete issues or send project data to another service. The model may propose an action, but the tool layer should enforce identity and resource scope independently. Human approval for a sensitive action adds a decision point; it does not repair a token with excessive permissions if the approval path can be bypassed. This focused permission analysis complements the separate article on agent approval gates.

## Failure modes, tradeoffs, and open questions

Permission creep occurs when temporary grants remain after a project, incident, or employee role ends. Periodic review should compare actual use and current ownership with the original reason for access. Lack of observed use is a signal to investigate, not proof the permission is never needed; rare recovery tasks may be legitimate. Conversely, a role marked “read-only” may include indirect writes through configuration, export, or delegated APIs. Test effective behavior, not just the role name.

Dependencies complicate narrow grants. An application may need a hidden permission to enumerate resources before it can read one resource, or a platform may bundle unrelated actions in a coarse role. Document the unavoidable excess, seek a custom role or architectural change, and monitor its use. An overly restrictive emergency design can delay recovery, so create a break-glass path with separate credentials, strong authentication, logging, and post-use review.

Privilege should also be time-bounded where practical. Short-lived grants reduce exposure after a credential leak, but repeated renewal can create operational friction. Automate issuance under policy and record the purpose. Revocation must reach running sessions and cached tokens according to the platform's behavior. A removed group membership does not necessarily terminate an already issued bearer token immediately.

## Operational verification

For a live identity, enumerate direct and inherited permissions, simulate or test each required operation, and attempt a representative prohibited operation in a safe environment. Review audit logs for unused grants and unexpected resource access. Revoke a temporary grant and verify that subsequent requests fail, noting any session delay. No production authorization policy was inspected for this article; these are proposed checks.

## Related articles

- [Zero trust architecture](zero-trust-architecture.md)
- [Agent permission boundaries](agent-permission-boundaries.md)
- [Secrets management](secrets-management.md)
- [Topic index](../reference/topic-index.md)

## References

National Institute of Standards and Technology. (2020). *Security and privacy controls for information systems and organizations* (Special Publication 800-53, Revision 5), control AC-6. https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

## Editorial and verification record

NIST SP 800-53 Revision 5, control AC-6, was checked on 2026-12-01. Figure 1 and both scenarios are original and hypothetical. No live grant, role, or token was tested. Repository checks cover structure and links; independent authorization review is pending.
