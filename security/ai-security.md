# AI security

> **Last updated:** 2026-11-29 08:23 UTC

> **Topic hub.** This page is a map of the field. For a researched article with mechanisms, a diagram, a worked example, and APA references, read [Prompt injection](../articles/prompt-injection.md).

AI security covers both **using AI to support security work** and **protecting AI systems**. The latter includes ordinary application security plus risks introduced by models, training data, retrieval, and tools.

## Threats and defenses

| Risk | Example | Defensive direction |
| --- | --- | --- |
| [Prompt injection](../articles/prompt-injection.md) | Retrieved text tells an assistant to ignore its task | Treat untrusted content as data; constrain tools and permissions |
| Sensitive data exposure | A response includes private records | Enforce access before retrieval; redact and test outputs |
| Data poisoning | Tampered training or index content changes behavior | Track provenance; review ingestion and changes |
| Model or output misuse | Generated code or advice is unsafe | Validate outputs before execution or consequential use |
| Supply chain compromise | A dependency, model artifact, or dataset is altered | Pin, verify, and review artifacts and sources |
| Excessive agency | An agent can act beyond the user's intent | Scope tools, limit actions, require approval, audit effects |

Instructions in a document, webpage, or tool result do not gain authority because a model reads them. A text filter alone is not a complete boundary. Design the application so a model error cannot silently become an unauthorized action.

Use current [NIST and OWASP guidance](../reference/sources.md) when building a control program; threat lists and editions change.

[← Index](../README.md) · [Deployment checklist →](ai-deployment-checklist.md)
