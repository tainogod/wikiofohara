# Zero trust architecture

> **Last updated:** 2026-12-01 08:04 UTC

> **Article status:** Researched draft · **Scope:** resource access decisions under NIST's zero trust architecture model · **Sources checked:** 2026-12-01 · **Technical review:** pending

**Zero trust architecture (ZTA)** is an approach to access control that makes each request to a resource subject to explicit policy rather than treating network location as sufficient trust. It focuses on identities, devices, applications, resources, and context. The phrase does not mean that every system trusts nothing or that one vendor product can replace all security controls. NIST describes a policy decision point, a policy enforcement point, and data sources that inform access decisions (Rose et al., 2020).

## Background and terminology

Traditional perimeter designs often gave users or devices broad reach after they connected to an internal network or VPN. Zero trust changes the decision unit from “inside or outside” to a specific subject requesting a specific resource under current conditions. The subject may be a person, service, or workload. The resource may be an application, data set, or API. A successful authentication establishes an identity claim; authorization still determines the allowed action. Least privilege and continuous assessment are related ideas but have to be implemented in policy and enforcement, not merely adopted as slogans.

NIST's model distinguishes a policy engine that decides whether access is granted, a policy administrator that establishes or ends the communication path, and a policy enforcement point that enables and monitors access. Supporting data can include identity records, device health, threat intelligence, and activity logs. A deployment may distribute these logical functions across products. The architecture needs to specify which component makes the binding decision and what happens when its inputs are missing or stale (Rose et al., 2020).

## Mechanism

For a request, identify the subject and the target resource. Authenticate the subject and gather relevant signals, such as role, device posture, application sensitivity, location context, and recent behavior. The decision point evaluates a documented policy and returns a decision with scope and lifetime. The enforcement point then permits or blocks the requested session or operation. Monitoring feeds later decisions, and access can be reevaluated as context changes. A device's internal IP address can be one signal, but it should not become a blanket authorization.

Policy design begins with an inventory of resources and data flows. The team identifies who needs access, under what conditions, through which interfaces, and what break-glass access is required. It segments policies by resource and action so a developer who can read a build log is not automatically able to change production secrets. A migration often starts with observation and narrow enforcement for a well-understood application, then expands after testing legitimate and denied paths. NIST describes several deployment approaches rather than a universal sequence (Rose et al., 2020).

```mermaid
flowchart TD
  A[Subject requests resource] --> B[Policy enforcement point]
  B --> C[Policy decision point]
  D[Identity, device, and risk signals] --> C
  C --> B
  B --> E[Allowed scoped access or denial]
```

*Figure 1. Logical zero trust access decision. Alt text: a subject requests a resource through enforcement, which consults a decision point informed by identity, device, and risk signals before allowing or denying scoped access. Provenance: original diagram based on NIST SP 800-207; product-specific deployment is omitted.*

## Applications and worked example

Imagine a hypothetical organization with a production GitHub Actions deployment environment. A maintainer who signed in from a managed device can review code, but deploying production also requires an approved change and a short-lived deployment identity. The policy grants the workflow a limited target-project permission for that run. If the workflow comes from an untrusted branch, it receives no production credential even though its runner is on an internal network. This example illustrates the principle; it was not tested against the wiki's actual repository.

The team should inspect whether enforcement occurs at every relevant path. A protected web interface is insufficient if the same API can be reached directly with a broad token. Likewise, a network gateway that checks identity at connection setup may not see a later privileged action inside an application session. Resource-level authorization and logging remain necessary. A policy decision recorded in a central console does not by itself show that every enforcement point obeyed it.

## Failure modes, tradeoffs, and open questions

Poor resource inventory creates gaps. A forgotten administrative endpoint, service account, or backup path may bypass intended controls. Signal quality also matters: a device marked healthy yesterday may be compromised today, and an identity claim can be valid while its privileges are excessive. Define signal freshness and fail-safe behavior. Denying all access when a signal service is unavailable may cause an outage; allowing all access defeats the policy. The right failure mode depends on resource risk and recovery needs.

Fine-grained policy can become difficult to operate. Excessive prompts and brittle rules encourage exceptions, while broad “trusted device” rules recreate the old perimeter in another form. Observe actual access patterns, document exceptions with expiry, and test policy changes before enforcement. Protect the policy system itself because a compromised policy administrator can grant wide access. Maintain independent logs for policy changes and decisions.

Zero trust is not a substitute for endpoint security, vulnerability remediation, backups, or incident response. A fully authorized user can still make a harmful change, and a compromised application may misuse its legitimate permissions. The architecture limits access paths and improves decision context; its success must be measured with concrete tests, such as blocked unauthorized paths and retained legitimate service function.

## Operational verification

Choose a representative resource and enumerate every user, service, and administrative path to it. Test allowed and denied requests from managed and unmanaged contexts, verify the enforcement point logs the decision, and check that a direct API path cannot bypass policy. Exercise signal outages and break-glass access under controlled conditions. These are proposed tests; no ZTA deployment was configured or measured for this article.

## Related articles

- [Least privilege](least-privilege.md)
- [Federated identity](federated-identity.md)
- [Threat modeling](../security/threat-modeling.md)
- [Topic index](../reference/topic-index.md)

## References

Rose, S., Borchert, O., Mitchell, S., & Connelly, S. (2020). *Zero trust architecture* (NIST Special Publication 800-207). National Institute of Standards and Technology. https://csrc.nist.gov/pubs/sp/800/207/final

## Editorial and verification record

NIST SP 800-207 was checked on 2026-12-01. Figure 1 and the deployment example are original and hypothetical. No access policy or production environment was tested. Automated repository checks will cover structure and links; independent technical review is pending.
