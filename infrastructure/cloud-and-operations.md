# Cloud and operations

> **Last updated:** 2026-11-29 11:08 UTC

Cloud services provide computing, storage, networking, and managed applications through provider APIs. The provider operates part of the stack; customers still make decisions about identity, access, data, application configuration, and monitoring.

| Component | Purpose | Operational question |
| --- | --- | --- |
| Compute | Run code | What restarts it after failure? |
| Object storage | Store files | Who can read or delete objects? |
| Database | Query records | How is it backed up and restored? |
| Load balancer | Distribute requests | What is the health check? |
| Queue | Buffer work | What happens on retry or duplicate delivery? |

Define a service owner, recovery target, and signals for errors, latency, traffic, and saturation. Document deployment and rollback. **Infrastructure as code** stores configuration in version control; review changes because it can deploy mistakes consistently.

## Service models and responsibility

Cloud computing provides on-demand access to shared computing resources through service models such as infrastructure, platform, and software as a service (Mell & Grance, 2011). The operator's responsibilities differ. In an infrastructure service, the customer commonly manages the guest operating system, application, and data while the provider manages underlying facilities. A managed database removes some operating tasks but does not remove the customer's duties for access, schema, backup settings, and data handling. Document the actual contract and service configuration rather than relying on a generic “shared responsibility” slogan.

## Build a repeatable platform

Infrastructure as code records networks, compute, storage, identity, and service settings in reviewable files. Use a change process that shows the proposed difference before applying it. Protect state files and deployment credentials because they can expose secrets or grant broad access. Separate development and production identities, and restrict who can change network routes or service permissions. Version the application and its configuration together where possible. A rollback plan must include data migrations, not only an older container image.

## Reliability and observability

Define what users need: availability, response time, and data durability. Monitor representative requests, not just whether a machine is running. Logs, metrics, and traces answer different questions. Logs record events, metrics show trends and saturation, and traces connect a request across components. Set retention and access according to the sensitivity of the data. Test backup restoration and failure of a dependency. A service that works only while one administrator remembers a manual repair step is difficult to operate.

## Security boundaries

Cloud identity controls who may read data, deploy code, or administer resources. Network rules constrain connectivity but do not prove a caller's identity. Apply authorization at the resource and use narrow service credentials. Record where data is stored and sent, including model inference endpoints. A self-hosted AI service on a cloud GPU is still a cloud deployment with model, log, storage, and tool data paths to secure. See [self-hosted AI](../articles/self-hosted-ai.md) and [AI system infrastructure](ai-systems.md).

## Deployment example

A team deploys a document-answering service to a cloud VM. Its model server, vector index, gateway, and logging sink may reside in different services. Draw the data path for each user request and identify which provider receives prompt text. Use a dedicated service identity for the model gateway and another for index maintenance. Test a denied user, a long request, a model failure, and restore from backup. Record the cost of an idle GPU as well as active inference. A deployment that works for one engineer from a terminal has not yet established access control, availability, or cost at team scale.

## Data lifecycle and regional placement

A service can store data in more places than its primary database. Prompts may pass through gateways and logs; backups may reside in another region; a support tool may export records. Map these routes before making a data-residency claim. Set retention and deletion for source files, derived indexes, logs, caches, and backups. Verify the provider's configuration and contract for the exact service used. A geographic label on one resource does not establish the location of every dependency.

## Cost and failure exercise

Estimate a workload using typical and peak requests, storage growth, egress, and idle compute. A dedicated GPU can dominate costs when traffic is intermittent. Test a dependency outage: what does the application show, which requests are retried, and can a repeated request cause a duplicate side effect? Run a restore drill from backup and measure actual recovery time. Document who has authority to invoke rollback. These exercises reveal operational requirements that are easy to miss in a successful first deployment.

## References

Mell, P., & Grance, T. (2011). *The NIST definition of cloud computing* (SP 800-145). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-145

National Institute of Standards and Technology. (2020). *Security and privacy controls for information systems and organizations* (SP 800-53 Rev. 5). https://doi.org/10.6028/NIST.SP.800-53r5

[← Index](../README.md) · [AI systems →](ai-systems.md)
