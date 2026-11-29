# Threat modeling

> **Last updated:** 2026-11-29 08:34 UTC

Threat modeling is a structured way to ask how a system can fail or be abused before an incident occurs.

## A compact method

1. Draw components, data flows, and trust boundaries.
2. List assets, users, and external dependencies.
3. For each boundary, ask who could supply unexpected input or gain unintended access.
4. Describe plausible misuse as a concrete scenario with a consequence.
5. Choose prevention, detection, and recovery controls.
6. Assign an owner and test the highest-priority controls.

For an AI assistant with document search and email tools, boundaries include uploaded documents, retrieved text, the model, tool arguments, the mail service, and the final recipient. A malicious document might instruct the model to send private data. Controls include source permissions, treating document text as data, constrained tools, approval before sending, and audit logs.

Revisit the model when adding tools, new data sources, or new users.

[← Index](../README.md) · [AI security →](ai-security.md)
