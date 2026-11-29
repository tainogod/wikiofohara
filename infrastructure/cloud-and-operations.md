# Cloud and operations

> **Last updated:** 2026-11-29 08:23 UTC

Cloud services provide computing, storage, networking, and managed applications through provider APIs. The provider operates part of the stack; customers still make decisions about identity, access, data, application configuration, and monitoring.

| Component | Purpose | Operational question |
| --- | --- | --- |
| Compute | Run code | What restarts it after failure? |
| Object storage | Store files | Who can read or delete objects? |
| Database | Query records | How is it backed up and restored? |
| Load balancer | Distribute requests | What is the health check? |
| Queue | Buffer work | What happens on retry or duplicate delivery? |

Define a service owner, recovery target, and signals for errors, latency, traffic, and saturation. Document deployment and rollback. **Infrastructure as code** stores configuration in version control; review changes because it can deploy mistakes consistently.

[← Index](../README.md) · [AI systems →](ai-systems.md)
