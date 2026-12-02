# Kubernetes RBAC

> **Last updated:** 2026-12-02 20:00 UTC
>
> **Article status:** Researched draft · **Scope:** Kubernetes API authorization with Roles, ClusterRoles, and bindings · **Sources checked:** 2026-12-02 · **Technical review:** pending

**Kubernetes role-based access control (RBAC)** is an authorization mechanism for requests to the Kubernetes API. It groups allowed API actions into roles and grants those roles to users, groups, or service accounts through bindings. It does not authenticate the requester, filter traffic between Pods, or decide what an application inside a Pod may do to its own data. This article explains how RBAC objects combine, how namespace scope affects a grant, and why seemingly narrow permissions can have broad operational effects (Kubernetes, n.d.-a).

## Background and terminology

The API server authenticates a request and passes identity information to authorization mechanisms. Kubernetes RBAC uses rules containing verbs, API groups, resources, and sometimes resource names or non-resource URLs. Verbs such as `get`, `list`, `watch`, `create`, `update`, `patch`, and `delete` name API operations rather than filesystem permissions. A rule allowing `get` on Secrets in a namespace is materially different from one allowing `get` on Pods. The effect of a grant also depends on what the holder can do with related resources (Kubernetes, n.d.-a).

RBAC defines four object kinds. A **Role** contains rules within one namespace. A **ClusterRole** contains rules usable at cluster scope and can also be bound within a namespace. A **RoleBinding** grants a Role or ClusterRole within one namespace. A **ClusterRoleBinding** grants a ClusterRole across the cluster. The distinction between a ClusterRole and ClusterRoleBinding is important: a broadly defined reusable role can still be limited to a namespace by a RoleBinding (Kubernetes, n.d.-a).

## Mechanism

The authorization decision asks whether any applicable rule allows the authenticated subject's requested verb on the target resource or URL. RBAC permissions are additive: a subject can obtain the union of grants from several bindings. RBAC rules do not contain explicit denies. Removing one binding may therefore leave access through another. A service account is a Kubernetes identity used by workloads; binding a role to a service account grants API rights to processes that can use that account's credentials. Namespace names, subject names, and binding scope must all be reviewed (Kubernetes, n.d.-a).

```mermaid
flowchart TD
  A["Authenticated subject"] --> B["Applicable bindings"]
  B --> C["Role rules"]
  C --> D["Requested verb and resource"]
  D --> E["Allow or no matching grant"]
```

*Figure 1. Original editorial summary of a Kubernetes RBAC decision. Alt text: an authenticated subject receives rules through applicable bindings, which are compared with the requested verb and resource. Provenance: created from Kubernetes RBAC documentation; admission controls and other authorizers are omitted.*

The binding's namespace sets the scope for a RoleBinding. A ClusterRoleBinding applies cluster-wide. Some resources are namespaced, while nodes and namespaces themselves are cluster-scoped. A namespace Role cannot authorize a cluster-scoped request. API subresources also matter: permissions to read a Pod are not the same as permission to use an execution or log subresource. A carefully reviewed rule lists the exact API group, resource or subresource, and verbs needed by the workload. Wildcards can silently grow in effect when new resources or APIs are added (Kubernetes, n.d.-a).

Kubernetes includes default ClusterRoles and bindings that support normal cluster behavior. Administrators should understand them before editing them. The control plane can reconcile missing default permissions on startup unless reconciliation is disabled for an object. Custom grants are usually clearer than modifying defaults, because a custom role makes the intended application permission explicit. The built-in `cluster-admin` role is powerful and should be limited to identities that truly require full administrative control (Kubernetes, n.d.-a).

## Applications and worked example

Imagine a **hypothetical** deployment controller that needs to read Deployments and update them only in the `staging` namespace. A Role with `get`, `list`, and `patch` on Deployments in `staging`, bound to a dedicated service account through a RoleBinding, expresses that need. A ClusterRoleBinding to a broad administrative role would work functionally but would grant much more authority than the controller needs. The example describes design intent; no cluster change was applied for this article.

Before deployment, test the intended API requests using `kubectl auth can-i` with the appropriate impersonated subject, namespace, verb, and resource, where the administrator is permitted to impersonate. Also test an operation that must be denied, such as patching a Deployment in `production` or reading Secrets. That negative test catches accidental grants through another binding. A `can-i` result reports the configured authorization decision for the tested request; it does not prove that an application cannot reach data through another API or credential.

Review service-account token exposure as part of the same design. Giving a Pod a narrow Role is helpful, but a compromised Pod can still exercise every permission of its service account. A workload that does not use the Kubernetes API may not need an automatically mounted token. For higher-risk workloads, the team should inspect token mounting, namespace isolation, admission policy, and network reachability together. RBAC is an API permission boundary, not a complete workload sandbox.

## Failure modes, tradeoffs, and open questions

The most common error is overbroad verbs or resources. `*` on resources or verbs is concise but hard to audit over time. Permissions to create or patch workload objects can indirectly grant access to service accounts, volumes, and node capabilities depending on admission controls and cluster configuration. A role that appears harmless when read as a list of API verbs may therefore enable privilege escalation. Kubernetes documents escalation restrictions for RBAC role and binding creation, but administrators must still reason about the overall cluster policy (Kubernetes, n.d.-a).

Another failure is relying on namespace boundaries while binding a ClusterRole cluster-wide. Group memberships may also be broader than expected, particularly with external identity providers. Record the real subject string and review bindings after identity changes. Do not assume that deletion of a user's direct RoleBinding removes group-based grants. Periodic access review should enumerate effective bindings for humans and service accounts, compare them with current duties, and remove obsolete grants.

Finally, RBAC is one authorizer among possible Kubernetes authorization mechanisms. Admission controllers evaluate or mutate objects after authorization and can impose additional constraints; they do not turn a broad RBAC grant into a narrow one for every action. Document which layers are enforced in the actual cluster version. A reliable review records the Kubernetes version, API groups, authorizer configuration, and negative tests. The meaning of a permission can change as new APIs and controllers are installed, so review after upgrades (Kubernetes, n.d.-a, n.d.-b).

## Related articles

- [Least privilege](least-privilege.md)
- [Authorization models](authorization-models.md)
- [Cloud and operations](../infrastructure/cloud-and-operations.md)

## References

Kubernetes. (n.d.-a). *Using RBAC authorization*. Kubernetes Documentation. https://kubernetes.io/docs/reference/access-authn-authz/rbac/

Kubernetes. (n.d.-b). *Authorization overview*. Kubernetes Documentation. https://kubernetes.io/docs/reference/access-authn-authz/authorization/

## Editorial and verification record

Official Kubernetes RBAC and authorization documentation were checked on 2026-12-02. The role example was reviewed conceptually; no cluster or `kubectl` command was run. The diagram is original. Effective grants require testing on the actual cluster and version. Independent technical review is pending.
