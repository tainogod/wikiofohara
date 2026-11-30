# Infrastructure as code review

> **Last updated:** 2026-11-30 08:07 UTC

> **Article status:** Researched draft · **Scope:** reviewing proposed infrastructure changes before apply · **Sources checked:** 2026-11-30 · **Technical review:** pending

**Infrastructure as code (IaC) review** examines the intended and predicted effects of a configuration change before it alters a deployed environment. It joins ordinary source review with a plan, policy checks, ownership context, and a decision about when the change can be applied. This article uses Terraform terminology for concrete examples, but the method also applies to other declarative tools. A reviewed plan is evidence about a particular configuration, state snapshot, variables, provider version, and time; it is not a guarantee that a later apply will perform exactly the same actions (HashiCorp, n.d.-a).

## Background and terminology

An IaC repository declares desired resources, such as networks, identity bindings, storage, and compute. A tool compares that declaration with a state representation and provider observations to propose actions. Reviewers need to see both the code diff and the planned resource changes. A one-line module version change can alter many resources, while a large formatting diff may alter none. State is operationally sensitive: it can contain identifiers and even secrets. A plan file may also contain sensitive values, so it should be protected rather than attached indiscriminately to a public pull request (HashiCorp, n.d.-a).

The review boundary includes the repository, module sources, provider constraints, environment variables, remote state, cloud account, and deployment identity. A plan generated for a development workspace cannot be treated as evidence about production. A speculative plan for a pull request helps reviewers anticipate effects, but a fresh plan is needed at apply time if state, configuration, or external resources have changed. HCP Terraform distinguishes speculative plans from plans that proceed to apply in its run workflow (HashiCorp, n.d.-b).

## Mechanism

Begin by identifying the change owner and target environment. Review the diff for module source changes, provider updates, variable defaults, resource lifecycle rules, IAM permissions, network exposure, data retention, and destructive operations. Check that the change has a specific operational reason and a rollback or recovery method. For an identity binding, the critical question may be who gains a permission; for storage, it may be whether data is destroyed or copied. Comments like “minor cleanup” do not answer either question.

Next, generate a plan in the intended workspace with pinned tool and provider versions and the correct variables. Inspect actions such as create, update, replace, and destroy. Ask why replacement is needed and whether resources outside the change request appear. For a public endpoint, verify firewall rules, authentication, logging, and exposure. For database changes, consider snapshots, replication, and service downtime. A plan can show computed or unknown values whose final values are resolved only during apply; reviewers should identify those uncertainties rather than silently treat the plan as complete (HashiCorp, n.d.-a).

Automated policy checks can reject prohibited patterns, such as public object storage or overly broad network access, but policy coverage is limited to the fields and scenarios encoded. Tests of modules can verify selected outputs and conditions, yet they do not substitute for reviewing the deployed account's actual permissions and resources. Separate duties where the risk merits it: the person requesting a production privilege increase should not be the sole approver of that privilege. Preserve the change request, approvals, plan metadata, apply result, and post-change evidence in a traceable record.

```mermaid
flowchart TD
  A[Code change] --> B[Source and ownership review]
  B --> C[Plan in target workspace]
  C --> D[Policy and impact review]
  D --> E[Fresh plan before apply]
  E --> F[Apply and verify]
```

*Figure 1. A review sequence that rechecks the environment before apply. Alt text: a code change is reviewed, planned, checked against policy, replanned, applied, and verified. Provenance: original editorial workflow informed by Terraform plan and HCP Terraform run documentation; exact gates vary by organization.*

## Applications and worked example

Consider a hypothetical pull request that adds a storage bucket for build artifacts. The source diff sets an expiration rule and denies public access. The plan, however, also proposes replacement of an existing encryption key because a shared module version was updated. A reviewer should pause the apply, identify why the key would be replaced, determine whether encrypted objects depend on it, and separate that module update if it is unrelated. Merely observing “one bucket added” in the code diff misses the operational risk. This is a constructed example; no Terraform plan was run for it.

An approval can state specific conditions: the bucket is in the intended account and region, public access is blocked, retention meets the request, the key replacement has been removed or separately approved, and the apply will use the reviewed commit. At apply time, the pipeline checks that main still contains the approved change and generates a current plan. After apply, verify the actual bucket properties through the provider and record the resource identity. A successful command exit indicates that the tool completed its operation; it does not independently prove that every downstream service works or that a cloud policy will never drift.

## Failure modes, tradeoffs, and open questions

Drift arises when someone changes infrastructure outside IaC or a provider reads a changed remote object. Plans can expose drift, but only if the tool has sufficient access and the plan is current. Concurrent applies can invalidate assumptions; use state locking where supported and do not override a lock without investigating its owner. A stale saved plan may be rejected or may omit new context, depending on the tool and workflow. Reviewers should treat uncertainty as a reason to gather evidence, not as proof of safety.

Third-party modules and providers are dependencies with their own release and supply-chain risks. Pin versions, inspect source and changelogs, and apply updates deliberately. A policy gate can be bypassed if the apply path is different from the reviewed path, so protect branches, credentials, and pipeline settings. The deployment identity should have permissions limited to the environment and resource types it manages; otherwise a compromised workflow can exceed the change request.

Review latency is a real tradeoff. Requiring a full committee for every low-risk tag change can encourage out-of-band edits, while auto-approving replacement of production data stores is reckless. Risk tiers should account for blast radius, reversibility, data sensitivity, and the quality of plan evidence. Emergency changes may require a faster path, but they still need recorded ownership, verification, and later review.

## Operational verification

For a real change, retain the commit, workspace name, tool and provider versions, plan summary, policy results, approval, and apply result. Run a fresh plan before apply and compare it with the approved scope. After apply, inspect the resource in the cloud provider and run service-level checks appropriate to the change. Test rollback or recovery steps in a nonproduction setting before relying on them. This article documents a review method; no cloud account, plan, apply, or policy engine was tested for it.

## Related articles

- [Cloud and operations](../infrastructure/cloud-and-operations.md)
- [Git](../tools/git.md)
- [Threat modeling](../security/threat-modeling.md)
- [Topic index](../reference/topic-index.md)

## References

HashiCorp. (n.d.-a). *terraform plan command reference*. https://developer.hashicorp.com/terraform/cli/commands/plan

HashiCorp. (n.d.-b). *HCP Terraform runs and workspaces*. https://developer.hashicorp.com/terraform/cloud-docs/run

## Editorial and verification record

HashiCorp's plan and run documentation were checked on 2026-11-30. Figure 1 and the bucket scenario are original. The scenario is hypothetical, and no production change was applied. Repository structure and links are checked automatically; independent review of the operational guidance is pending.
