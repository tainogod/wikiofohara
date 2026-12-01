# Attack surface inventory

> **Last updated:** 2026-12-01 20:05 UTC

> **Article status:** Researched draft · **Scope:** identifying and maintaining reachable assets and interfaces for security decisions · **Sources checked:** 2026-12-01 · **Technical review:** pending

An **attack surface inventory** records the systems, interfaces, accounts, services, and dependencies through which an organization may be reached or affected. It connects technical observations to ownership and business purpose, allowing teams to ask who controls an asset, what it exposes, and how it is secured. The inventory is a working model of the environment, not a one-time scan result. CISA recommends continually discovering and validating Internet-facing assets and using asset context to prioritize remediation (Cybersecurity and Infrastructure Security Agency [CISA], 2025).

## Background and terminology

An asset can be a domain, IP address, cloud resource, application, API, repository, identity provider, SaaS tenant, device, or operational technology component. The attack surface is the set of paths by which an adversary could interact with those assets or exploit their relationships. A public web server is obvious; a dormant credential, exposed management endpoint, webhook, or build workflow may be less visible. An inventory should identify both the exposed interface and the system behind it. A DNS record alone does not prove the named service is live or owned by the organization.

An asset inventory and attack surface inventory overlap, but they answer different questions. A CMDB may list owned servers without showing public endpoints. An external scan may show a reachable address without knowing its owner or purpose. The security program needs to reconcile these views. CISA's OT asset-inventory guidance emphasizes classification and prioritization because unknown assets cannot be managed reliably (CISA et al., 2025).

## Mechanism

Collect candidate assets from authoritative sources: cloud accounts, domain registrars, DNS zones, certificate inventories, network address management, endpoint management, CI/CD systems, SaaS administration, and procurement. Add passive and authorized active discovery to find resources missing from those records. Normalize names and identifiers, then connect each asset to an owner, environment, data sensitivity, business function, software or service version, exposure path, and last validation time. Record uncertainty rather than assigning an owner based on a guess.

For each interface, determine whether it is reachable from the Internet, partner network, internal segment, or only a local host. Identify authentication, authorization, logging, patch ownership, and dependencies. A service may be protected by a gateway but have an alternate direct endpoint. Test both paths in a controlled manner. Prioritize newly discovered, unmanaged, high-impact, and Internet-facing assets for review. Feed confirmed inventory data into vulnerability management and incident response rather than maintaining a separate spreadsheet that nobody uses.

```mermaid
flowchart TD
  A[Authoritative records] --> C[Reconcile asset identities]
  B[Authorized discovery] --> C
  C --> D[Assign owner and exposure]
  D --> E[Validate controls and risk]
  E --> F[Update inventory and response plans]
```

*Figure 1. Attack surface inventory cycle. Alt text: records and discovery findings are reconciled, assigned ownership and exposure, validated, and used to update the inventory and response plans. Provenance: original diagram informed by CISA asset-management guidance.*

## Applications and worked example

Imagine a hypothetical wiki operator who knows about a GitHub repository and a public website. A scan finds an old subdomain resolving to a staging server. The team checks registrar and cloud records, confirms the server belongs to the organization, identifies its owner, and determines whether it exposes an outdated login page. If the server is no longer needed, it is retired under change control and its DNS record removed. If it is needed, it receives documented access controls, patching, and monitoring. This is an illustrative case, not a finding about Wiki of Ohara.

Another discovery tool finds a similar-looking domain. The organization should not add it as an owned asset until ownership is established. It may be an unrelated domain or an impersonation concern. The inventory should distinguish confirmed-owned assets, suspected exposures, and third-party dependencies. Mixing them can cause unauthorized scanning or false reporting. A clear evidence field records why an item was included.

## Failure modes, tradeoffs, and open questions

Dynamic cloud resources make inventories stale quickly. Short-lived containers, ephemeral IPs, and automatically created storage need event-driven updates and periodic reconciliation. Asset identity should rely on stable cloud or platform identifiers where possible, not only an IP address that can be reassigned. A retired system should be marked with the date and evidence of decommissioning rather than silently deleted from history.

Discovery has blind spots. An external scan cannot see an internal API, and a CMDB may miss a shadow SaaS tenant. Passive DNS can surface historical records that are no longer active. An authenticated cloud API can reveal configuration but may not prove external reachability. Combine methods and label their limits. Active probes should be authorized and rate-limited, especially around fragile operational technology or third-party services.

Ownership is an operational control. A vulnerability ticket for an unowned asset may never be fixed, even if the scanner is accurate. Define a path for assigning an interim owner and escalating unresolved assets. Protect the inventory itself because it maps sensitive systems and exposure paths. Share only the views needed for each operational role.

## Operational verification

Sample assets from both directions: select known cloud and DNS records and confirm they appear in the inventory, then select discovered entries and verify ownership and exposure. Test a newly created and a retired asset to measure update delay. Review whether every high-risk entry has a response owner and whether vulnerability findings join to the correct asset ID. These are proposed checks; no organizational discovery scan was run for this article.

## Related articles

- [CISA Known Exploited Vulnerabilities Catalog](cisa-known-exploited-vulnerabilities-catalog.md)
- [Vulnerability management](../security/defensive-operations.md)
- [Zero trust architecture](zero-trust-architecture.md)
- [Topic index](../reference/topic-index.md)

## References

Cybersecurity and Infrastructure Security Agency. (2025). *CISA shares lessons learned from incident response engagement* (Cybersecurity Advisory AA25-266A). https://www.cisa.gov/sites/default/files/2025-09/AA25-266A_advisory_cisa_shares_lessons_learned_from_ir_engagement.pdf

Cybersecurity and Infrastructure Security Agency, Environmental Protection Agency, National Security Agency, Federal Bureau of Investigation, and partner agencies. (2025). *Foundations for OT cybersecurity: Asset inventory guidance for owners and operators*. https://www.cisa.gov/sites/default/files/2025-08/joint-guide-foundations-for-OT-cybersecurity-asset-inventory-guidance_508c.pdf

## Editorial and verification record

The CISA advisory and joint OT asset-inventory guidance were checked on 2026-12-01. Figure 1 and both discovery scenarios are original. No scan or asset reconciliation was performed. Automated repository checks cover structure and links; independent attack-surface review is pending.
