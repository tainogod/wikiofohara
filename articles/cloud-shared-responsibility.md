# Map Cloud Shared Responsibility to Specific Services and Controls

*Provider and customer duties move with the service model, but data classification, identity decisions, and application configuration still require named owners.*

**By Wiki of Ohara Editorial · Published 2026-12-06T12:17:09-08:00**

![A layered cloud stack assigns provider and customer responsibilities differently for virtual machines, managed platforms, and software services](../media/diagrams/cloud-shared-responsibility-feature.svg)

*Figure 1. Service choice changes which party operates each layer. Credit: Wiki of Ohara Editorial, original diagram. Provenance: schematic synthesis of AWS, Microsoft, and Google Cloud shared-responsibility guidance; it is not a contract matrix for a specific service.*

Cloud shared responsibility describes how a provider and its customer divide security and operational duties for a particular service. The provider operates underlying facilities and platform components; the customer remains responsible for decisions such as data use, access grants, and many configurations. The exact boundary changes between a virtual machine, a managed database, and a software service (Amazon Web Services, n.d.; Microsoft, n.d.). A slogan about “security of” versus “security in” the cloud is a starting point, not a complete control assignment.

The practical failure is an unowned control. A team may assume the provider patches an operating system inside a customer-managed virtual machine, or that a provider's default encryption replaces access review. The opposite mistake is duplicating a provider-owned physical control while leaving customer identity policy unexamined. A useful responsibility record names the service, deployment mode, control objective, owner, and evidence source.

This article maps the model to workload decisions and evidence. It focuses on security and reliability controls relevant to practitioners, including AI services that handle prompts, data, and tools. Provider documentation was checked on 2026-12-06; no tenant configuration or contract was inspected. Service-specific agreements and current product settings take precedence over this general explanation.

## Separate the Layers and the Control Objective

For a virtual machine service, the provider typically secures the physical facility and underlying virtualization platform, while the customer configures the guest operating system, applications, network rules, and identities (Amazon Web Services, n.d.). That split does not make the provider indifferent to the guest or the customer responsible for the data center. It means each control objective needs a specific operator and evidence source. A vulnerability in a guest package is generally not repaired by a hypervisor patch.

For a managed platform, the provider may operate more of the runtime, patch a database engine, or handle service availability. The customer still chooses users, network exposure, data retention, backup settings, and application behavior as the service permits. A managed database does not automatically know which records are confidential or which analyst should be allowed to query them. The customer may have fewer configuration knobs but remains accountable for the choices it does control.

For software as a service, the provider runs the application stack, but the customer typically manages tenant identities, permissions, sharing, and its own data lifecycle. Microsoft's cloud guidance emphasizes that responsibility varies with service type (Microsoft, n.d.). Google Cloud similarly describes inherited controls and customer obligations, while calling for active assistance rather than a rigid handoff (Google Cloud, n.d.). These frameworks are useful comparisons; neither substitutes for the terms of the actual product.

## Build a Service-Specific Responsibility Matrix

Begin with the deployed service and its architecture, not a generic IaaS/PaaS/SaaS label. List data classification, identity administration, key management, operating-system patching, application updates, network boundaries, logging, backup, incident response, and physical protection. For each control, record provider, customer, or shared work and what evidence can demonstrate performance. Shared work needs two named actions, not an ambiguous “both.”

Consider a managed AI inference endpoint connected to a customer knowledge base. The provider may operate the model-serving infrastructure, while the customer chooses which documents are ingested, who may query them, how retrieval filters work, and which tools the agent can call. A provider's service security does not automatically enforce the customer's document access rules. The application should validate authorization before retrieving content and before executing any consequential tool action.

Add control inheritance carefully. A provider audit report may support a claim about its data center or service processes, but it does not prove that the customer configured a private endpoint or least-privilege role. Conversely, a customer firewall screenshot does not attest to provider backup practice. Identify the scope, date, region, and service covered by each evidence artifact. Review gaps with the owner who can actually change the control.

![A matrix shows provider operation, customer configuration, and genuinely shared work for a virtual machine, managed database, and AI service](../media/diagrams/cloud-shared-responsibility-matrix.svg)

*Figure 2. A control may shift ownership as the service changes. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of AWS, Microsoft, and Google Cloud guidance; assignments are illustrative and require service-specific verification.*

## Use the Matrix During Change and Incident Response

When adopting a new cloud service, ask who applies security patches, who configures access, and who can supply logs. Record the provider's documented default and the customer's intended setting. A default is not a policy decision until the team verifies it in the tenant. The adoption review should also identify support channels and contract obligations for a provider-side incident.

During an incident, the responsibility matrix directs evidence collection. The customer may be able to preserve audit logs, application traces, and IAM history, while needing the provider to investigate the underlying service. Open a provider case early when the suspected boundary is outside tenant visibility. Preserve request IDs, region, affected service, and timestamps so the provider can correlate its records. Do not claim a provider fault merely because the customer lacks visibility.

For an AI application, a prompt-injection event illustrates joint boundaries. The provider might operate the hosted model, while the customer controls the retrieved corpus and tool permissions. A malicious document that causes the model to propose a file transfer is not automatically a provider infrastructure failure. The customer's host-side authorization and logging determine whether the proposal becomes an action. The response record should distinguish model output, executed operation, and provider service behavior.

## Identify Ambiguities and Contract Limits

Provider marketing diagrams simplify service portfolios. A managed Kubernetes control plane, for example, may be provider-operated while worker nodes, admission rules, and workloads have different ownership depending on deployment choices. A serverless service may still require customer runtime settings and dependency maintenance. Verify the service's current documentation and the enabled features rather than projecting one platform diagram onto every resource.

Shared responsibility does not determine legal liability by itself. Contracts, data-processing terms, regulatory obligations, and jurisdiction can impose additional duties. A compliance report may describe provider controls but not customer configuration or application use. The matrix should be reviewed with legal and compliance owners when it will support an external assertion. This article is an engineering guide, not a legal interpretation.

Responsibility can also change over time. A provider may add managed patching, change a default, retire an API, or introduce a new logging option. Customer teams may enable a feature that shifts a data path or creates another integration. Review the matrix at service adoption, material change, and incident postmortem. Record unknowns explicitly until a contract or technical test resolves them.

![A four-stage review loop connects service inventory, control owner, evidence artifact, and change-triggered reassessment](../media/diagrams/cloud-shared-responsibility-review.svg)

*Figure 3. A responsibility assignment is useful only when linked to evidence and change review. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original workflow based on provider guidance; it reports no tenant assessment.*

## Validate Ownership in the Tenant

Select one critical service and inspect its actual configuration. Compare documented provider duties with enabled features, IAM roles, network exposure, logging retention, backup settings, and data classification. Where a provider report is used, confirm that its scope includes the service and region. Where the customer owns a control, collect a configuration export and an owner-approved policy, not a verbal assumption.

Test one operational scenario. For example, restore a nonproduction backup, exercise an access revocation, or request a provider support trace for a synthetic event. Record the date, service version, observed result, and remaining limitation. This transforms a responsibility diagram into evidence of whether the parties can fulfill their assigned tasks. No such tenant test was performed for this article.

Finally, attach the matrix to architecture and change records. The same service may be used by multiple teams with different data and access choices, so a single organization-wide row can be too coarse. Name the workload owner and escalation contact. Independent review should verify significant claims about service boundaries before the matrix is used as an audit assertion.

## What's Next?

Choose one cloud or AI service and build a control matrix from its current provider documentation and your actual configuration. Identify unknown owners and evidence gaps, then assign a person to resolve each. Test one customer-controlled recovery or access scenario.

Update the matrix after changes to service tier, region, integrations, or provider defaults. Keep provider claims separate from observed tenant settings. This researched entry has no tenant test or independent technical review.

## Related Articles

- [Cloud IAM policy evaluation](cloud-iam-policy-evaluation.md) — inspect customer access decisions.
- [AI deployment checklist](../security/ai-deployment-checklist.md) — review application-level controls.
- [Backup restoration testing](backup-restoration-testing.md) — verify a customer recovery obligation.

## Sources and References

Amazon Web Services. (n.d.). *Shared responsibility*. AWS Well-Architected Framework. https://docs.aws.amazon.com/wellarchitected/latest/framework/shared-responsibility.html

Google Cloud. (n.d.). *Shared responsibilities and shared fate on Google Cloud*. Google Cloud Architecture Center. https://docs.cloud.google.com/architecture/framework/security/shared-responsibility-shared-fate

Microsoft. (n.d.). *Shared responsibility in the cloud*. Microsoft Learn. https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility/

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
