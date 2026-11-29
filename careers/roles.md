# Job roles

> **Last updated:** 2026-11-29 11:08 UTC · **Status:** Researched article · **Subject:** IT, security, and AI careers

Titles vary by organization. These descriptions show typical responsibilities and collaboration points.

| Role | Main work | Common evidence of skill |
| --- | --- | --- |
| IT support / systems administrator | Keep devices, identities, services, and users working | Diagnosis, documentation, recovery |
| Network engineer | Design and operate connectivity | Packet-flow reasoning, routing, monitoring |
| Cloud / platform engineer | Build reliable deployment platforms | Automation, observability, rollback |
| Software engineer | Design, build, and maintain applications | Working code, tests, review |
| Security analyst / incident responder | Detect and investigate threats | Triage, evidence handling, response |
| Security engineer | Design and implement controls | Threat models, access design, validation |
| Data engineer | Build trustworthy data pipelines | Provenance, quality checks, operations |
| ML engineer | Train and deploy models | Reproducible experiments, evaluation |
| AI application engineer | Integrate models, retrieval, and tools | System evaluation, cost and safety controls |
| AI security specialist | Assess and protect AI systems | Threat models, authorized tests, mitigations |
| Research scientist | Investigate new methods | Sound experiments and published evidence |
| Product / governance lead | Define outcomes and manage risk | Requirements, stakeholder decisions, accountability |

No single role owns an AI system alone. Useful teams combine domain knowledge, engineering, operations, security, and user feedback.

## Infrastructure and operations

An **IT support specialist** diagnoses failures experienced by users: device configuration, accounts, application access, and network connectivity. Good work records the affected host, observed error, tests performed, and result. A **systems administrator** operates endpoints, servers, directories, backups, and patching. A configuration that works once is insufficient; the administrator must document and automate it so someone else can repeat it. Recovery tests matter as much as backup job status. See [IT foundations](../it/foundations.md) and [systems](../it/systems.md).

A **network engineer** reasons from addressing, routing, DNS, firewalls, packet captures, and observed paths. A capture establishes what crossed an interface; it does not automatically prove what happened at another hop. Network engineers produce diagrams, proposed changes, verification, and rollback steps. A **cloud or platform engineer** builds a repeatable deployment environment with infrastructure as code, identity, build pipelines, secrets, observability, and recovery. Their platform is an interface used by other teams, so its documentation and failure behavior are part of the product. See [networking](../it/networking.md) and [cloud operations](../infrastructure/cloud-and-operations.md).

## Software, data, and models

A **software engineer** converts requirements into maintainable behavior. The role includes interface design, implementation, testing, review, and diagnosis after release. An AI coding assistant may draft code, but the engineer remains accountable for the patch and its evidence. A **data engineer** manages source provenance, schemas, transformations, quality checks, access rights, and deletion. In an AI system, data engineering also governs training corpora, retrieval indexes, and evaluation datasets. A pipeline is credible when a reviewer can trace a result back to a source revision. See [embeddings](../articles/embeddings.md) and [vector search](../articles/vector-search.md).

An **ML engineer** makes model experiments and deployments reproducible. This includes adaptation, evaluation, packaging, inference, monitoring, and rollback. Selecting an existing model and proving that it meets a task can be more useful than training one. An **AI application engineer** designs how a model receives context and uses tools. They must make deterministic decisions, such as access checks, in application code. A successful demo does not establish that citations are correct or that tool permissions are safe. See [model evaluation](../articles/model-evaluation-practice.md), [context engineering](../articles/context-engineering.md), and [tool calling](../articles/tool-calling.md).

## Security and incident response

A **security analyst** correlates endpoint, identity, network, and application evidence and separates observations from hypotheses. An **incident responder** adds containment, evidence preservation, eradication, and recovery. Their After Action Report should state the timeline, causal path, impact, remaining uncertainty, and changes verified after the event. A **security engineer** builds and tests controls across identity, cloud, applications, or detection. A **security architect** documents cross-system assumptions and trust boundaries. Both must understand the environment in which a control operates. See [threat modeling](../security/threat-modeling.md).

An **AI security specialist** examines prompt injection, data poisoning, model supply chain, unsafe tool use, and information disclosure. The title does not replace conventional security work. An exposed API or overprivileged credential remains a conventional failure with AI-specific consequences. A useful assessment includes a reproducible test, the boundary crossed, the exact consequence, and evidence that a mitigation blocks the path. See [AI threat modeling](../articles/ai-threat-modeling.md) and [prompt injection](../articles/prompt-injection.md).

## Research, product, and governance

A **research scientist** frames questions, designs experiments, estimates uncertainty, and publishes methods. A credible result includes data, baselines, evaluation conditions, and limitations. A **research engineer** builds the systems needed to run those experiments reliably. A **product manager** defines the user problem, success measures, and constraints. A **governance or risk lead** establishes review and accountability. These roles need technical evidence; a policy statement cannot substitute for a tested control. NIST's AI Risk Management Framework connects governance, mapping, measurement, and management (NIST, 2023).

Consider an internal document-answering assistant. A product lead defines acceptable questions. A data engineer versions source documents. An application engineer builds retrieval and citations. An ML engineer evaluates models. A platform engineer deploys the service. Security engineers check identity and network controls, and an AI security specialist tests malicious retrieved text. Support and incident responders handle failures after launch. Each role contributes a different piece of evidence; no single component proves the whole service works.

## Demonstrating competence

A portfolio project should show an artifact, design decisions, and verification. Build a small service on documents you may use, preserve source IDs and access checks, create a held-out question set, and document failures and corrections. A reviewer can inspect that evidence. A list of product names or certificates alone cannot show how you made a system work.

## References

National Institute of Standards and Technology. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)*. https://doi.org/10.6028/NIST.AI.100-1

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://doi.org/10.6028/NIST.AI.600-1

[← Index](../README.md) · [Learning projects →](learning-projects.md)
