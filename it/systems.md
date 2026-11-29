# Operating systems and software

> **Last updated:** 2026-11-29 11:08 UTC

An operating system coordinates programs and controls access to hardware and data. A **process** is a running program with its own memory, permissions, and open resources.

- A **file system** names and organizes persistent data.
- An **identity** and its permissions determine what may be read, written, or executed.
- A **service** provides a capability, often without an interactive user.
- A **dependency** is reusable software an application relies on.
- A **virtual machine** has a guest operating system; a **container** isolates processes while sharing the host kernel.
- An **API** is an interface another program can call.

When an application fails, inspect process status, logs, configuration, permissions, dependencies, disk space, and network connections. Change one suspected cause at a time and repeat the failing action. Test updates and keep a rollback path appropriate to the system.

## Processes, files, and permissions

A process has an identity, memory address space, open files, network connections, and an execution state. The operating system schedules it and enforces access checks. A service manager can start, stop, and restart a process, but a “running” status does not prove the service can complete a request. File permissions and service identities determine which data the process can read or change. Give a service only the rights needed for its task and document why each privilege exists.

Persistent state may live in files, databases, or remote services. A file write is not automatically durable at the moment an application reports success; buffering and storage failures matter. For a critical workflow, specify transaction behavior, backup policy, and recovery test. When a service crashes, inspect its exit code, logs, recent configuration changes, resource limits, and dependencies. Preserve a copy of evidence before restarting if the failure might be a security incident.

## Virtual machines and containers

A virtual machine runs a guest operating system with virtual hardware. A container normally shares the host kernel while isolating processes and files through operating-system mechanisms. Both can package an application, but their trust and patch boundaries differ. A container image includes application code and dependencies, and may contain vulnerabilities or secrets. Keep a software inventory, scan images from trusted sources, and rebuild after relevant base-image fixes. A host kernel vulnerability can affect containers that share it.

## Change and recovery

Version configuration and deployment steps. For an update, identify the current version, target version, compatibility notes, maintenance window, verification command, and rollback. Apply the change in a representative test environment when possible. After deployment, confirm the user-facing function, not only process state. A rollback may require a database migration plan; restoring old code against a new schema can fail. Document how to restore both data and software to a consistent point.

For AI services, the model artifact, tokenizer, prompt template, and inference runtime are dependencies too. A model file that loads successfully may still behave differently after a runtime update. Pin versions and run the [model evaluation](../articles/model-evaluation-practice.md) suite before promotion. The [self-hosted AI](../articles/self-hosted-ai.md) article covers capacity and endpoint security.

## Service diagnosis example

A background worker stops processing jobs while its process remains alive. Check queue depth, last successful job, recent deployment, logs, memory, disk, and database connection. A process health check alone would miss the failure. Add a task-level health signal that detects a stalled queue. If the worker uses a service account, verify its permissions and credential expiration before restarting. After a fix, process a known test job and confirm its result in the data store. Document the exact version and configuration that passed. This evidence can distinguish a temporary restart from a durable repair.

## Updates and provenance

Track operating-system and application versions along with their support status. An update can fix a vulnerability and introduce a compatibility problem, so read vendor notes, test important workflows, and keep rollback evidence. For a security bulletin, compare the installed build with the affected range and any distributor backport. Do not infer vulnerability solely from a major version number. Keep a software bill of materials or equivalent inventory for dependencies that matter to the service.

A process can inherit environment variables, file handles, and permissions from its launcher. When troubleshooting a service that works interactively but fails at boot, compare the service account, working directory, environment, filesystem access, and network readiness. Avoid placing secrets in command-line arguments where process listings may expose them. A reproducible service definition and startup test reduce the gap between a developer's terminal and production behavior.

## When to escalate

A local operator can restart a service, but repeated crashes, unexplained permission changes, or evidence of data alteration require a wider response. Preserve logs and coordinate with security or the service owner before clearing state. A disk-full condition may be operational; it may also be caused by runaway logging or malicious activity. Record the observation first and test the likely cause. The goal is to restore service without destroying the evidence needed to prevent recurrence.

## References

National Institute of Standards and Technology. (2020). *Security and privacy controls for information systems and organizations* (SP 800-53 Rev. 5). https://doi.org/10.6028/NIST.SP.800-53r5

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://doi.org/10.6028/NIST.AI.600-1

[← Index](../README.md) · [Cloud and operations →](../infrastructure/cloud-and-operations.md)
