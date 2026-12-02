# Authorization models

> **Last updated:** 2026-12-02 20:00 UTC
>
> **Article status:** Researched draft · **Scope:** Comparing role-based and attribute-based access decisions in applications and infrastructure · **Sources checked:** 2026-12-02 · **Technical review:** pending

An **authorization model** describes how a system decides whether a subject may perform an action on a resource. Authentication establishes a claimed identity; authorization evaluates the requested operation against policy. Role-based access control (RBAC) grants permissions through roles assigned to subjects. Attribute-based access control (ABAC) evaluates attributes of the subject, resource, action, and environment under policy rules. Real systems often combine these patterns rather than implementing a pure textbook model (Hu et al., 2019).

## Background and terminology

The subject may be a human, service account, workload, or agent. The resource may be a file, repository, database record, API operation, or cloud object. A policy decision point evaluates the request; a policy enforcement point prevents an unapproved operation. These are logical functions even if one application process implements both. If a check occurs only in the user interface while the API accepts the same request directly, enforcement is incomplete. A reliable design places enforcement at every route by which the protected resource can be reached (Hu et al., 2019).

In RBAC, a role is a named set of permissions such as `project-reader` or `deployment-approver`. A subject receives a role, possibly with scope. The role's name is an abstraction over the underlying actions. In ABAC, policy might refer to `subject.department`, `resource.classification`, `action`, and `environment.time`. Roles can themselves be treated as attributes. The distinction is therefore about the policy's main decision inputs and management style, not an absolute separation of implementations (Hu et al., 2019).

## Mechanism

A request arrives with an authenticated subject, action, resource, and context. The enforcement point obtains trustworthy attributes and sends an authorization query to the decision logic. The logic evaluates applicable rules and returns a decision, possibly with obligations such as logging. The enforcement point allows or denies the operation and records enough context for audit. If an attribute is missing or stale, the system needs a defined failure policy. In a sensitive workflow, treating “unknown department” as public access is a dangerous default (Hu et al., 2019).

```mermaid
flowchart TD
  A["Subject requests action"] --> B["Enforcement point"]
  B --> C["Roles and attributes"]
  C --> D["Policy decision"]
  D --> B
  B --> E["Resource or denial"]
```

*Figure 1. Original editorial authorization flow. Alt text: an enforcement point evaluates subject roles and other attributes through a policy decision before permitting resource access. Provenance: created from NIST ABAC guidance; no external image is reused.*

RBAC is easy to understand when duties map to stable roles. It becomes awkward if every team, project, sensitivity level, and time window needs a different role, leading to role proliferation. ABAC can express fine-grained conditions without creating a role for every combination, but it depends on high-quality attributes and careful policy testing. A policy that reads a caller-supplied `department` field without verifying it from an authoritative identity source is not a sound ABAC implementation. The trustworthiness and update latency of attributes are part of the security model (Hu et al., 2019; NIST, 2019).

## Applications and worked example

Imagine a **hypothetical** repository service. An RBAC policy grants `maintainer` permission to merge pull requests in a project. A more contextual rule permits merging only if the requester is a maintainer **and** did not author the pull request **and** required checks have passed. The maintainer role remains useful, while the author and check status are attributes used at decision time. The example illustrates a hybrid policy; no GitHub setting or repository was changed for this article.

The team should test at least four cases: a maintainer merging someone else's passing change, an author trying to merge their own change, a maintainer facing failed checks, and a non-maintainer facing a passing change. A policy test should include the expected decision and the reason. Tests should also cover stale role membership and a missing check-status attribute. The most informative negative tests are those that differ from an allowed case by one condition, because they expose which rule actually controls the decision.

For a document system, a policy might allow reading when the subject's clearance meets the resource classification and the subject belongs to the project. The resource classification must be protected from unauthorized edits, and the clearance must come from an authoritative source. If a document is reclassified or a user leaves the project, caches and tokens may preserve old attributes temporarily. The system should define an acceptable revocation delay and test it. A mathematically correct policy evaluated on stale input can still make the wrong real-world decision.

## Failure modes, tradeoffs, and open questions

Overly broad roles are a familiar failure in RBAC. If `editor` includes administration because it was convenient during setup, every editor inherits that risk. ABAC has a different failure mode: policy complexity can obscure why access was allowed, and poorly governed attributes can be changed by the requester. Both models need policy review, least-privilege grants, separation of duties where relevant, and a way to explain effective access. NIST identifies attribute management as a central consideration for ABAC systems (NIST, 2019).

Authorization also has a time dimension. A decision may be cached for performance, but a role or attribute can change while the cache remains live. Decide which operations require a fresh decision and which can tolerate a bounded delay. Record who changed a policy and how it was tested. A denied request should be observable without logging secrets. Do not assume that a successful identity check implies permission to a particular object; object-level authorization must compare the authenticated subject with the target resource and action.

Finally, the model should match the system's real authority boundaries. A cloud administrator may be able to modify policies themselves, a CI workload may hold a broad token, and a database account may bypass application-level filtering. Trace those alternate paths when claiming that a policy protects a resource. The model is useful only if enforcement covers the ways the resource can actually be reached.

## Related articles

- [Least privilege](least-privilege.md)
- [Kubernetes RBAC](kubernetes-rbac.md)
- [OpenID Connect ID tokens](openid-connect-id-tokens.md)

## References

Hu, V. C., Ferraiolo, D., Kuhn, D. R., Schnitzer, A., Sandlin, K., Miller, R., & Scarfone, K. (2019). *Guide to attribute based access control (ABAC) definition and considerations* (NIST SP 800-162). National Institute of Standards and Technology. https://csrc.nist.gov/pubs/sp/800/162/upd2/final

National Institute of Standards and Technology. (2019). *Attribute considerations for access control systems* (NIST SP 800-205). https://csrc.nist.gov/pubs/sp/800/205/final

## Editorial and verification record

NIST SP 800-162 and SP 800-205 were checked on 2026-12-02. The examples and figure are original and hypothetical. No authorization engine or repository policy was tested. Source-of-truth and cache behavior must be checked in a real deployment. Independent technical review is pending.
