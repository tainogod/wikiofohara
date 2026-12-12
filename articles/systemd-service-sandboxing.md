# Systemd Service Sandboxing Restricts Process Access Before a Compromise

*Unit-level filesystem, privilege, namespace, and system-call controls can narrow a service's reach when tested against its real operating needs.*

**By Wiki of Ohara Editorial · Published 2026-12-12T00:15:49-08:00**

![A service unit grants required state and network access while restricting other host resources](../media/diagrams/systemd-service-sandboxing-feature.svg)

*Figure 1. A unit policy narrows a service's host access. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Conceptual interpretation of systemd.exec documentation; no service configuration was measured.*

A systemd service can run with more host access than its task requires. Unit settings can make parts of the filesystem read-only, isolate temporary storage, restrict privileges, and limit other resources. These controls are applied by the service manager when it starts the process, so they can reduce what a compromised service can reach even if the application itself has a defect (systemd, n.d.-a).

The settings are easy to overstate. A writable exception, inherited descriptor, network connection, or shared kernel feature can change the effective boundary. A hardening score also describes configured exposure rather than proving that an application cannot be exploited. Sandboxing must be reviewed with the service's identity, dependencies, and actual write paths (systemd, n.d.-b).

This article explains a practical way to design and test service restrictions, with an illustrative web worker as the example. It covers systemd unit controls rather than container orchestration or mandatory access-control policy. The systemd manual pages were checked on December 12, 2026; no live service or distribution-specific version was tested for this entry.

## Start with the Service's Required Access

Inventory the executable, configuration files, secrets, state directories, logs, sockets, and network destinations before adding restrictions. A worker that reads static configuration and writes one state directory has a different access profile from a build agent that launches arbitrary tools. Document the normal start, reload, shutdown, and recovery paths as well as steady-state requests. A rule that passes one health check may still break certificate renewal or log rotation.

Run the process under a dedicated identity when possible. DynamicUser can allocate a transient identity for supported services and works with managed directory settings for persistent state. Its suitability depends on file ownership, cross-service sharing, and the service's lifecycle. It should be tested against upgrades and backup restoration, not added simply because a hardening checklist recommends it (systemd, n.d.-a).

For the illustrative worker, define a narrow state location and a known outbound endpoint, then test whether any other write or network path is genuinely required. Keep a record of each exception and the behavior that justified it. The [least privilege](least-privilege.md) and [Linux file permissions](linux-file-permissions.md) articles explain related identity and discretionary access-control choices.

## Restrict Filesystem Views and Temporary Data

ProtectSystem can make portions of the filesystem read-only for a service. The strict setting makes the hierarchy read-only except for documented API filesystem exceptions; writable directories and other namespace settings can add necessary exceptions. ProtectHome restricts access to home directories according to its configured mode. The exact combination matters, so read the effective unit and the systemd.exec documentation together (systemd, n.d.-a).

PrivateTmp gives the service a private view of temporary directories. That can prevent casual sharing through /tmp, but it does not make all data private or guarantee that a compromised process cannot communicate by other routes. It may break a workflow that intentionally exchanges files with another service. Keep deliberate exchange paths explicit and tested rather than silently depending on a shared temporary directory.

For the example worker, a policy could make application code and system paths read-only while allowing its managed state directory to remain writable. Test creation, update, restart, and recovery under the policy. A failed write may be a useful sign that the permission boundary works, or it may reveal an undocumented operational dependency. The decision requires understanding the service, not merely removing the error message.

![A policy review maps the worker's read, write, temporary, and secret paths to explicit decisions](../media/diagrams/systemd-service-sandboxing-flow.svg)

*Figure 2. Service access is mapped before restrictions are enabled. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Original illustrative review flow based on systemd.exec; not a tested unit file.*

## Limit Privilege and Process Capabilities

NoNewPrivileges prevents the service and its descendants from gaining new privileges through an exec transition. CapabilityBoundingSet can limit Linux capabilities available to the unit, while AmbientCapabilities can provide explicitly needed capabilities to an otherwise unprivileged process. These settings affect different privilege paths and must be considered with the configured user and executable (systemd, n.d.-a).

Restrictions such as PrivateDevices, ProtectKernelTunables, and ProtectControlGroups can reduce access to device nodes or kernel and control-group interfaces. Some services legitimately need specific access, and some restrictions depend on kernel or systemd support. Verify the target host and the running unit instead of copying a policy from a different distribution. The kernel remains a shared component, so these unit controls do not equal a separate virtual machine.

RestrictAddressFamilies can constrain socket families, but it should be reviewed alongside existing descriptors and actual network behavior. A service with a preopened socket may have a different effective path from one that opens its own listener. Test both ordinary requests and administrative operations. The [Linux process isolation](linux-process-isolation.md) and [network segmentation](network-segmentation.md) pages explain adjacent boundaries at the process and network levels.

## Measure Policy without Mistaking a Score for Proof

The systemd-analyze security command reports an exposure assessment for a unit based on sandboxing and security settings. It can point to missing controls and compare revisions of a policy. Its score is a heuristic about configured options, not an exploit test or an assurance that the service remains functional (systemd, n.d.-b).

First inspect the effective unit and drop-ins, then run the assessment on the same host where the service runs. Add one coherent set of restrictions, restart in a staging environment, and exercise the service's real workload. Compare logs, file writes, socket use, and failure behavior. A lower exposure score that breaks recovery is not a successful deployment.

Keep the test evidence with the unit change. Record the systemd and kernel versions, policy settings, expected accesses, observed denials, and accepted exceptions. Automated scoring and configuration checks can help repeat the review, while a person still needs to confirm that the business function and recovery paths work. This article has not run those checks on a live service.

![A staged hardening loop links policy changes to functional tests and recorded exceptions](../media/diagrams/systemd-service-sandboxing-tests.svg)

*Figure 3. Each restriction needs an operational test and an exception record. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Proposed validation workflow based on the systemd manuals; no test outcome is claimed.*

## Handle Deployment and Recovery Tradeoffs

Hardening changes can interact with packaging and deployment. A new version might write a cache in a formerly read-only path or need a helper executable with different privileges. A service can also receive secrets through files or environment variables whose access rules differ. Review those routes explicitly and test the upgrade under the same policy that production will use.

If the service fails after a policy change, inspect the journal and effective unit before weakening every restriction. Isolate the failing operation, decide whether it is necessary, and then add the narrowest justified exception or change the application's path. Re-test the full lifecycle after the correction. Keep rollback instructions and a previous known-good unit available to operators.

Sandboxing is one layer in a wider design. Patch management, dependency review, authentication, and network boundaries still matter. A process that legitimately holds a powerful credential may use it even from a restricted filesystem namespace. The [patch management](patch-management.md) article covers the maintenance side of that risk; this entry focuses on what the service can access at runtime.

## What's Next?

Choose one service with a well-understood workload and write down its required reads, writes, sockets, and recovery operations. Apply a small set of restrictions in staging, then run normal and failure-path tests. Record both improvements and exceptions in the unit review.

Repeat the review whenever the executable, dependencies, host version, or deployment method changes. Treat the systemd-analyze result as a prompt for investigation and preserve functional evidence beside it. This researched entry proposes a method; no independent technical review or live service validation has been completed for it.

## Related Articles

- [Least privilege](least-privilege.md)
- [Linux process isolation](linux-process-isolation.md)
- [Linux file permissions](linux-file-permissions.md)

## Sources and References

systemd. (n.d.-a). *systemd.exec*. https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html

systemd. (n.d.-b). *systemd-analyze*. https://www.freedesktop.org/software/systemd/man/latest/systemd-analyze.html

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
