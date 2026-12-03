# Choosing Authorization Models for Roles Attributes and Resource Decisions

*Role and attribute policies answer different access questions; trustworthy decisions require controlled inputs, complete enforcement, revocation, and tests against denied paths.*

**By Wiki of Ohara Editorial · Published 2026-12-02T12:06:30-08:00**

![Subject action resource and context feeding a policy decision and enforcement point](../media/diagrams/authorization-models-feature.svg)

*Figure 1. Authorization evaluates a request's subject, action, resource, and context before an enforcement point permits access. Credit: Wiki of Ohara Editorial, CC BY 4.0. Provenance: original 1600 × 900 SVG based on NIST SP 800-162 and SP 800-205; conceptual architecture.*

An **authorization model** describes how a system decides whether a subject may perform an action on a resource. The subject may be a person, service, workload, or agent; the resource may be a file, repository, API operation, or database row. Authentication establishes a claimant's identity, while authorization evaluates a particular request under policy.

Role based access control, or RBAC, associates permissions with roles and assigns roles to subjects. Attribute based access control, or ABAC, evaluates properties of subjects, resources, actions, and sometimes the environment. A deployed system may combine these patterns: a role can be one policy input among several attributes (Hu et al., 2019a).

This article compares the decision models and follows a request through attribute collection, policy evaluation, enforcement, caching, and review. It uses a hypothetical repository service to make the tradeoffs concrete. No authorization engine or GitHub policy was configured or tested for this article.

## Define the decision and its authoritative inputs

Write a policy question as a tuple: who is requesting which action on which resource under what conditions? A request to view a public repository and a request to merge a protected branch have different consequences even for the same person. Resource ownership, classification, project membership, and change status may all influence the outcome. NIST defines ABAC using attributes of the subject, object, requested operation, and sometimes environment (Hu et al., 2019a).

Attributes are only useful when their source is trustworthy. A caller supplied department field cannot establish employment status; a document's classification cannot be trusted if the requester may edit it. Record the authority, update process, validity period, and integrity controls for every attribute used by a sensitive policy. NIST SP 800-205 emphasizes the decisions an authoritative body must make when standardizing an attribute system (Hu et al., 2019b).

The policy enforcement point should sit on every path to the protected operation. A disabled user interface button is not enforcement if the API still accepts the request. Identify alternate paths through service accounts, batch jobs, cloud control planes, database credentials, and emergency procedures before claiming that one policy covers the resource.

## Compare role grants with contextual policies

RBAC is effective when duties are stable and can be expressed as named permission sets. A project reader, maintainer, and deployment approver can each have a reviewable bundle of actions. A scoped role can apply to one repository or namespace without giving the same powers everywhere. The model makes routine assignment understandable when roles map to real work.

Role proliferation appears when every project, data class, time window, and exception requires another named role. A role called editor may also accumulate unrelated permissions over time. Review effective grants and separate duties that must not be held by one principal. The fact that a role has an appealing name does not prove its permissions are narrow.

ABAC can express conditions such as subject team equals resource owner team, resource classification permits access, and action is allowed during a managed change window. It avoids a role for every combination but creates dependencies on policy logic and attribute freshness. A hybrid model can use a maintainer role to establish a baseline and contextual attributes to restrict a particular merge or record. Complexity is justified only when teams can explain and test the resulting decisions.

![Role grants and contextual attributes compared as policy inputs to the same action](../media/diagrams/authorization-models-comparison.svg)

*Figure 2. RBAC and ABAC can contribute different inputs to one decision, while the enforcement point applies the result. Credit: Wiki of Ohara Editorial, CC BY 4.0. Provenance: original 1600 × 900 SVG interpreting NIST's ABAC definition; no deployed policy is depicted.*

## Follow a request through evaluation and enforcement

An authenticated subject asks to perform an action on an identified resource. The enforcement point gathers trusted roles and attributes, supplies them to a decision function, applies a documented combining rule, and returns allow or deny. The system should log the policy version and relevant nonsecret inputs so an investigator can understand a later decision without exposing private data.

Consider a hypothetical pull request merge rule. A maintainer may merge only when the change belongs to the same project, required checks passed, and the requester did not author it. The maintainer role is an RBAC input; project relation, checks, and authorship are contextual attributes. An allowed case and each one condition negative case should have a documented expected decision.

Missing or conflicting attributes require an explicit policy. If the check status cannot be obtained, the service should not silently interpret unknown as passed for a protected branch. If a role is revoked, a cached authorization decision may still grant access until it expires. Define a revocation target for each operation and test whether tokens, caches, and downstream services honor it.

## Examine failure modes and model limits

Overbroad roles, privilege inheritance, and poorly scoped assignments are familiar RBAC problems. Attribute systems can fail when data are stale, contradictory, caller controlled, or unavailable. Both models can be undermined by a path that bypasses the enforcement point or by an administrator who can change the policy without review. A policy diagram alone does not establish protection.

Decision caching improves performance but changes the time at which a policy is evaluated. A document reclassification or project departure may not affect a previously issued token immediately. Record cache keys, expiry, invalidation triggers, and the operations that require a fresh decision. Tests should cover the state before and after an attribute change, not only a static allow and deny matrix.

Explainability matters for operations and incident response. If a request is denied, an authorized administrator should be able to identify the rule and missing condition without revealing sensitive policy details to an attacker. If it is allowed, the audit record should show which version of policy and which trusted attributes supported it. This is a traceability requirement, not a promise that every complex rule is easy to understand.

![A decision test grid showing allowed, missing attribute, stale role, and bypass path cases](../media/diagrams/authorization-models-tests.svg)

*Figure 3. Testing changes one condition at a time and includes revocation and alternate access paths. Credit: Wiki of Ohara Editorial, CC BY 4.0. Provenance: original 1600 × 900 SVG of proposed test cases; no authorization engine was run.*

## Validate effective access over the lifecycle

Begin validation with a policy inventory: list roles, attributes, issuers, protected actions, enforcement points, and exception owners. Compare intended grants with effective access in the deployed system. A repository role assignment may be narrower than a CI token or database account that reaches the same information, so inspect those routes as well.

Test representative allowed and denied cases using controlled identities and resources. Include an attribute that changes while a session is active, a missing attribute, a revoked role, and an alternate API route. Observe the actual decision and audit event. These are proposed tests only; no repository setting, token, or authorization service was exercised for this article.

Review policies when people change teams, resources are reclassified, services move, or new integrations arrive. Retain decision evidence according to privacy and incident needs, and remove privileges that no longer have a business owner. A model succeeds when intended permissions and observed decisions stay aligned across those changes, not simply when a diagram names RBAC or ABAC.

## What's Next?

Select one high consequence operation and write its authorization question in terms of subject, action, resource, and context. Identify the trusted source of each input and every route that can perform the action. Then build a small decision matrix with one valid case and several cases that differ by a single condition.

Run that matrix against the deployed system, including revocation and cache behavior, before asserting that the policy protects the resource. This article is a researched draft with independent technical review pending. Its examples are design illustrations rather than observed access decisions.

## Related Articles

- [Least Privilege](least-privilege.md)
- [Kubernetes RBAC](kubernetes-rbac.md)
- [OpenID Connect ID Tokens](openid-connect-id-tokens.md)

## Sources and References

Hu, V. C., Ferraiolo, D., Kuhn, D. R., Schnitzer, A., Sandlin, K., Miller, R., & Scarfone, K. (2019a). *Guide to attribute based access control (ABAC) definition and considerations* (NIST SP 800-162, updated August 2, 2019). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-162

Hu, V. C., Ferraiolo, D., & Kuhn, D. R. (2019b). *Attribute considerations for access control systems* (NIST SP 800-205). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-205

## About the Author

Wiki of Ohara Editorial prepares researched reference material for practitioners in information technology, cybersecurity, infrastructure, GitHub, and artificial intelligence. No individual credential, deployed authorization test, or independent reviewer is asserted for this article.
