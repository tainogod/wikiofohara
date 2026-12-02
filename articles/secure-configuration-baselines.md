# Secure configuration baselines

> **Last updated:** 2026-12-02 08:00 UTC
>
> **Article status:** Researched draft · **Scope:** Defining, approving, deploying, and monitoring security-relevant system configuration · **Sources checked:** 2026-12-02 · **Technical review:** pending

A **secure configuration baseline** is the documented, approved state against which a system's security-relevant settings can be compared. It may cover software versions, enabled services, accounts, network exposure, logging, cryptographic options, and administrative settings. The baseline is specific to a system role and operating context: a database server, developer laptop, and public reverse proxy should not be expected to have identical configurations. NIST treats baseline configuration as part of security-focused configuration management and links it to controlled change and ongoing monitoring (National Institute of Standards and Technology [NIST], 2019).

## Background and terminology

An inventory tells an operator what systems exist. A baseline states the approved configuration for a class of systems. A benchmark or hardening guide offers candidate settings, often for a particular product and version. A local baseline selects and tailors those settings for the organization's actual workload, dependencies, risk tolerance, and support obligations. A deviation or exception is an explicitly recorded departure, with an owner, reason, compensating measures, and review date. Calling an unreviewed set of defaults a baseline gives it more authority than it has earned (NIST, 2019).

Configuration drift is the difference between an approved state and an observed state. Some drift is accidental, such as a manual edit lost outside infrastructure-as-code. Some is authorized, such as an emergency change whose paperwork follows later. Some is malicious. A drift alert should therefore start an investigation, not automatically prove an attack. Effective management links the observed setting to its owning system, approved baseline version, recent changes, and operational effect.

## Mechanism

Begin with a scoped asset class and a set of security objectives. Identify settings that affect those objectives, including management access, protocol exposure, logging, and recovery. Choose an authoritative source for each setting: an operating-system policy, declarative deployment file, cloud policy, or approved configuration management record. Test the proposed baseline against a representative workload. Document necessary exceptions and obtain approval from the accountable owner. NIST emphasizes developing and documenting baseline configurations, controlling changes, and monitoring them over time (NIST, 2019).

```mermaid
flowchart TD
  A["Define system role"] --> B["Approve baseline"]
  B --> C["Deploy settings"]
  C --> D["Observe state"]
  D --> E["Investigate drift"]
  E --> B
```

*Figure 1. Original editorial baseline lifecycle. Alt text: a system role leads to an approved baseline, deployment, observation, and drift investigation that feeds a revised approval. Provenance: created for this article using the lifecycle in NIST SP 800-128; no external image is reused.*

The comparison must know what it is comparing. A policy may require an SSH setting, but a service might load configuration from multiple files with precedence rules. A scanner reading only one file could report the intended setting while the effective process state differs. For cloud resources, a desired template might be overridden after deployment. For containers, the image configuration and runtime flags both matter. Baseline checks should capture the actual effective state where feasible, or clearly label a check as inspection of desired configuration only.

Version the baseline. Record the product and operating-system versions it targets, the approval date, the owner, the evidence for each important control, and how exceptions are tracked. When software changes, evaluate whether the old setting still exists or has a new meaning. A baseline inherited from an earlier product version can silently become ineffective. The same issue appears when a copied benchmark is applied without checking the workload's service needs and recovery path.

## Applications and worked example

Imagine a **hypothetical** Linux web server role. The team decides that remote administration uses key-based access, the web service has only its required listening ports, time synchronization and audit logging are enabled, and a service account has no unnecessary write access to the application package. They test these settings on a staging host that runs the same application version. One application dependency requires an outbound connection, so the team records that exception and limits its destination. The approved role definition and deployment configuration become the baseline.

During a later check, one host reports an additional listening port. The operator first confirms that the scanner sees the live listener, then checks the change record and process owner. If a maintenance change created it, the team either closes it or updates the baseline through review. If it is unexplained, the operator handles it as a security investigation. The detection is valuable because it identifies a difference; its cause is established only by further evidence. This scenario illustrates a workflow and was not executed against a live host.

A useful drift record includes asset ID, baseline version, setting name, expected and observed values, observation time, collection method, exception ID if any, and disposition. Avoid recording secrets in plaintext as “expected values.” For a credential setting, a check may verify that a credential exists in an approved secret manager and that a service references it, without copying the secret into a report. Baseline compliance and sensitive-data handling should reinforce each other.

## Failure modes, tradeoffs, and open questions

A very strict baseline can break a needed service, prompting undocumented exceptions. A vague baseline cannot be tested. The middle ground is a role-specific, testable configuration with a controlled exception process. Prioritize settings with clear risk reduction and measurable evidence. One size does not fit every deployment, and a benchmark's recommended value may require tailoring. NIST's security-focused approach integrates configuration decisions with operational change management for that reason (NIST, 2019).

Drift monitoring can also miss short-lived changes. A daily scan may not see a process that ran for minutes, while an event stream may see it but generate substantial noise. Combine periodic state checks with change events, deployment records, and logs according to the system's risk. An automated remediation loop can quickly restore a known setting, but it can also undo a legitimate emergency repair or create an outage. Put guardrails around what may be repaired automatically, retain an audit trail, and test rollback.

Passing a baseline check is not proof of safety. The baseline may omit a threat, the evidence may be stale, or a vulnerability may exist even with approved settings. Conversely, a controlled exception does not necessarily mean the system is exposed beyond acceptable risk. Review outcomes alongside patch status, identity permissions, network reachability, and incident evidence. Revisit the baseline when the architecture, threat environment, vendor guidance, or operating system changes.

## Related articles

- [Infrastructure as code review](infrastructure-as-code-review.md)
- [Patch management](patch-management.md)
- [Attack surface inventory](attack-surface-inventory.md)

## References

National Institute of Standards and Technology. (2019). *Guide for security-focused configuration management of information systems* (SP 800-128, Update 1). https://csrc.nist.gov/pubs/sp/800/128/upd1/final

National Institute of Standards and Technology. (n.d.). *Baseline configuration*. Computer Security Resource Center Glossary. https://csrc.nist.gov/glossary/term/baseline_configuration

## Editorial and verification record

NIST SP 800-128 and the NIST glossary were checked on 2026-12-02. The example and diagram are original and hypothetical. No baseline scanner or remediation system was run. The procedure distinguishes desired configuration from observed effective state; a particular platform needs its own validation method. Independent technical review is pending.
