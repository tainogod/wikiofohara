# Apply Kubernetes Network Policies with Explicit Selectors and CNI Verification

*Policy objects describe allowed pod traffic, but enforcement depends on the network plugin and on matching both source and destination rules.*

**By Wiki of Ohara Editorial · Published 2026-12-07T00:08:00-08:00**

![A namespace contains selected application pods, while ingress and egress rules allow only named peer and DNS paths](../media/diagrams/kubernetes-network-policies-feature.svg)

*Figure 1. A policy selects pods and allows specified traffic directions. Credit: Wiki of Ohara Editorial, original diagram. Provenance: schematic based on Kubernetes NetworkPolicy documentation; it is not a deployed cluster configuration.*

Kubernetes NetworkPolicy is an API object for specifying which network connections selected pods may make or receive. A policy uses pod and namespace selectors, IP blocks, ports, and ingress or egress rules to express allowed traffic. Enforcement requires a compatible networking implementation; creating an object alone does not prove packets are blocked (Kubernetes, n.d.-a). This entry explains how selectors and direction combine and how to verify the result in a particular cluster.

The default expectation matters. Without a policy selecting a pod for a direction, Kubernetes treats that pod as non-isolated for that direction under the NetworkPolicy model. Once selected, allowed connections are the union of applicable policies, rather than the last rule winning. For a connection between two pods to work, the source's egress and destination's ingress must both allow it when those directions are isolated (Kubernetes, n.d.-a). A restrictive-looking manifest can fail when the other end is not understood.

This article addresses standard NetworkPolicy behavior, not every vendor extension or service-mesh rule. It treats policy as one network boundary among identity, application authorization, and encryption. The examples are conceptual and were not applied to a live cluster. Kubernetes documentation was checked on 2026-12-07; exact behavior should be tested against the chosen CNI and Kubernetes release.

## Read Selectors Before Reading Ports

The policy's namespace determines where its `podSelector` selects pods. An empty pod selector can select all pods in that namespace, while a label match limits the selected set. The `policyTypes` field indicates ingress, egress, or both, subject to API defaulting rules (Kubernetes, n.d.-a). Review actual pod labels and namespace labels before assuming the target set. A typo may select no pods and leave an expected protection absent.

Peers in rules can be expressed with `podSelector`, `namespaceSelector`, or `ipBlock`. Combining pod and namespace selectors in one peer item has a different meaning from listing them as separate peers. YAML indentation can therefore broaden access without an obvious change to the words. Inspect how the API server interprets the object and enumerate selected peers in a test cluster, rather than relying on a quick visual scan.

Ports limit allowed traffic by protocol and port value, but NetworkPolicy is not an application-layer authorization system. An allowed TCP connection to a service does not mean the caller is authenticated to that application. The policy also does not know a human user's intent. Keep service identity, TLS, and API authorization in place. Network rules reduce reachable paths; they do not replace controls inside those paths.

## Build Default Deny and Necessary Allows

A common pattern begins with a policy that selects all pods in a namespace and allows no ingress, no egress, or both, then adds explicit allow policies. Kubernetes provides examples of default-deny policies in its documentation (Kubernetes, n.d.-a). The rollout should be staged: inventory current flows first, create a candidate policy, and test each required dependency. Otherwise a default deny may block DNS, telemetry, health checks, or the application database.

Suppose a web pod should talk to an API pod on one port, and the API pod should reach a database pod on another. Label the workloads by stable role and namespace; avoid selectors tied to ephemeral deployment hashes. Define ingress for each destination and egress for each isolated source. Test both expected connections and a disallowed lateral path. A diagram or manifest review alone cannot demonstrate that the CNI enforced either outcome.

DNS is a frequent hidden dependency. A pod may need egress to the cluster's DNS service before it can use a service name, but the service IP and backend pods depend on cluster design. Write the rule for the actual DNS destination and verify name resolution after the policy is applied. Do not open all UDP or all egress merely to make one lookup succeed. Record other control-plane or sidecar paths the workload truly needs.

![A selector matrix shows pod, namespace, and IP peers separately, then connects the selected source egress to destination ingress](../media/diagrams/kubernetes-network-policies-selectors.svg)

*Figure 2. Both sides of an isolated pod connection contribute to the result. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Kubernetes NetworkPolicy semantics; selectors and ports are illustrative.*

## Verify Enforcement on the Actual Cluster

First identify the CNI plugin and confirm it supports standard NetworkPolicy. Kubernetes documentation states that a network plugin without support will not enforce policy even if the API accepts the object (Kubernetes, n.d.-a). Record the plugin version and any vendor-specific behavior. Do not claim isolation from `kubectl apply` or `kubectl get networkpolicy` alone.

Create temporary test pods with known labels in a nonproduction namespace. Before applying a policy, record baseline connectivity. After application, test permitted and denied flows from the selected source and from a differently labeled pod. Repeat for ingress and egress, including DNS if used. The Kubernetes task guide demonstrates declaring a policy and testing access, but a local test needs to cover the team's own CNI, namespaces, and ports (Kubernetes, n.d.-b).

Observe the result from more than one perspective. A connection timeout could reflect a bad service, DNS failure, firewall, or policy. Compare pod logs, service endpoints, CNI diagnostics, and test traffic. Some plugins apply policy asynchronously; the API has no universal readiness indication for when every node has enforced a new policy (Kubernetes, n.d.-a). State the observation window and avoid treating an immediate first packet as definitive.

## Understand Limits and Bypass Assumptions

Standard NetworkPolicy is primarily an L3/L4 pod-traffic construct. It does not express an HTTP path, user identity, or complete DNS-name policy, and behavior around host networking and node traffic can vary by implementation. Kubernetes documents several policy capabilities that are not in the core API (Kubernetes, n.d.-a). A vendor extension may add features, but those rules should be described under that implementation rather than attributed to all Kubernetes clusters.

IP blocks can be brittle when a connection crosses service translation, proxies, or changing external addresses. A broad CIDR may allow more destinations than intended. Namespace selectors can also change meaning when labels are modified. Protect the authority to label namespaces and pods, and include label changes in policy review. NetworkPolicy is only as stable as the identity data used by its selectors.

Policies are additive allows; one policy cannot override another with an explicit deny in the standard model. A new broad allow can reopen a path that a narrower policy appeared to restrict. Audit all policies selecting the same pods and test the effective union. Admission rules and review can prevent accidental broadening, but they are additional controls. This entry does not claim that any specific cluster is isolated.

![A verification gate checks API acceptance, CNI support, selected peers, allowed traffic, and denied traffic before declaring isolation](../media/diagrams/kubernetes-network-policies-verification.svg)

*Figure 3. An accepted object is not an enforcement result. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of Kubernetes NetworkPolicy documentation; no cluster test is reported.*

## Maintain Policies Through Workload Change

Keep a flow inventory tied to application owners, ports, peers, and business purpose. Review it when a service adds a dependency or moves namespaces. A policy can be correct at deployment and stale after an architecture change. Prefer stable role labels and document who can modify them. Pair policy changes with workload changes in one reviewable release where practical.

Monitor denied connections and application health during rollout, but interpret plugin-specific logs carefully. A denial counter without source context may not identify the broken dependency. Keep a rollback plan for critical workloads and a test namespace that resembles production policy. Do not solve an outage by removing every restriction without a recorded exception and follow-up owner.

Finally, re-run allowed and denied tests after a CNI upgrade, policy refactor, or namespace relabeling. Record exact manifests, cluster and plugin versions, timestamps, and results. Independent technical review and a live cluster test have not been performed for this article, so its status remains a researched draft.

## What's Next?

Select one namespace and enumerate its required ingress and egress paths before writing default-deny rules. Confirm CNI support, apply the policies in a test environment, and test both intended traffic and lateral paths that should fail. Preserve the manifests and observed results.

Use the evidence to narrow broad selectors and add only necessary exceptions. Reassess after workload or plugin changes. This entry does not claim a deployed policy has been validated.

## Related Articles

- [Kubernetes RBAC](kubernetes-rbac.md) — control API authority to change policy.
- [Kubernetes admission control](kubernetes-admission-control.md) — review manifests before acceptance.
- [Network segmentation](network-segmentation.md) — place pod policy in a broader segmentation design.

## Sources and References

Kubernetes. (n.d.-a). *Network policies*. https://kubernetes.io/docs/concepts/services-networking/network-policies/

Kubernetes. (n.d.-b). *Declare network policy*. https://kubernetes.io/docs/tasks/administer-cluster/declare-network-policy/

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
