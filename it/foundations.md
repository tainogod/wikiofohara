# IT foundations

> **Last updated:** 2026-11-29 11:08 UTC

Information technology is the design, operation, and support of systems that store, process, and move information.

## The stack

1. **Hardware** executes instructions, holds active data in memory, and persists data in storage.
2. **Operating systems** manage processes, files, devices, users, and permissions.
3. **Networks** connect devices through addressing and protocols.
4. **Applications** implement behavior people or other systems use.
5. **Operations** install, monitor, back up, update, and repair the whole system.

A web request crosses several layers: a browser resolves a name, connects to a server, sends an HTTP request, the application reads data, and the server responds. A failure at any layer can look like “the site is down.”

**Practice:** Draw the path from user action to stored data for an app you use. Identify each component and its owner. Keep an inventory of systems, versions, and dependencies; back up valuable data and test restoration.

## A request through the stack

When a user opens a web application, the client first resolves the service name through DNS. It establishes a network connection, negotiates TLS if the service uses HTTPS, sends an HTTP request, and receives a response. The server process may authenticate the user, read a database, and call another service. Each step has an owner and a failure mode. A browser error, a timeout, and a 500 response are different observations. The first suggests the request may never have reached the application; the last indicates the application or a dependency handled the request and failed. See [networking](networking.md) for the packet path and [operating systems](systems.md) for processes and services.

```mermaid
flowchart LR
  U[User and browser] --> D[DNS]
  D --> N[Network and TLS]
  N --> A[Application process]
  A --> B[Database or dependency]
  B --> A
  A --> U
```

*Figure 1. Simplified request path. Each arrow is an observation point for diagnosis and security controls.*

## Identity, state, and reliability

An IT system operates under identities: human accounts, service accounts, and machine credentials. Permissions should match the work each identity performs. A process that can read a database does not necessarily need authority to modify every table. Inventory credentials and rotate them when exposure is suspected. Treat configuration and secrets separately; a Git repository is a useful place for reviewed configuration but should not contain live passwords or keys.

State must survive the right failures. Memory is lost when a process exits, whereas storage persists under normal shutdown but can still fail or be corrupted. A backup is only useful if it can be restored within the required time and data-loss limits. Document the recovery point objective and recovery time objective in terms users understand: how much work may be lost and how long the service may be unavailable. Test restoration on a separate environment, not on the production system as the first attempt.

## Operational evidence

Keep an inventory of hosts, software versions, owners, dependencies, and data flows. Monitor availability and resource use, but also record whether a representative user task succeeds. A server process can be running while its database connection fails. Logs should identify request time, component, error category, and a trace or request ID without exposing more personal data than necessary. When changing a configuration, capture the prior value, expected outcome, test procedure, and rollback. This makes a diagnosis reproducible for the next operator.

## Worked failure analysis

A user reports that an internal dashboard is unavailable. Record the exact URL, time, user identity, and observed browser error. Compare another client. Resolve the name from the affected machine, test the network path and TLS certificate, then request a known health endpoint. If the application returns an error, correlate its request ID with server logs and check the database dependency. Each observation narrows the fault. Restarting the server before checking may remove useful evidence and can hide a recurring problem. Once the cause is found, document the test that proved the fix and the change that prevents recurrence. This sequence is a practical application of the stack diagram above.

## Documentation and ownership

A service inventory should name an owner, purpose, data classification, environment, dependencies, software versions, backup method, and recovery contact. Keep it current through the change process. A diagram without owners does not tell an incident responder whom to call. A list of hosts without dependency edges cannot explain why one database failure affects several products. Link diagrams to runbooks and test them during a planned exercise.

When using an AI assistant to help operate systems, constrain its tools to the task and keep a human-readable record of proposed changes. A model may suggest a plausible command that applies to a different operating system or version. Name the actual tool, host, and version, inspect the command, and verify the result. For example, a Windows PowerShell cmdlet and a Linux shell utility may diagnose similar symptoms but have different syntax and permissions. The operating environment is part of the instruction.

## References

National Institute of Standards and Technology. (2020). *Security and privacy controls for information systems and organizations* (SP 800-53 Rev. 5). https://doi.org/10.6028/NIST.SP.800-53r5

National Institute of Standards and Technology. (2020). *Zero trust architecture* (SP 800-207). https://doi.org/10.6028/NIST.SP.800-207

[← Index](../README.md) · [Networking →](networking.md)
