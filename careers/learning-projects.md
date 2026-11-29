# Learning projects and skills

> **Last updated:** 2026-11-29 11:08 UTC

Build a portfolio around **observable work**, not tool lists. For each project, record the problem, architecture, decisions, tests, failure cases, and what you would improve.

## Beginner projects

1. **Home lab inventory:** list devices, software, owners, backups, and update status. Practice IT documentation.
2. **Small web app:** build, run, test, and deploy a simple application. Practice Git and operations.
3. **Log investigation:** use a synthetic dataset to identify suspicious events and document uncertainty. Practice defensive analysis.

## AI projects

4. **Classifier with baseline:** compare a simple rule with a trained model on held-out data. Explain errors and leakage controls.
5. **Document-answering app:** implement retrieval with citations and document permissions. Evaluate missing answers and prompt injection.
6. **Tool-using assistant:** give it one narrow, reversible tool. Test approval, invalid arguments, failures, and audit logs.

Use synthetic or public data unless you have permission for real data. Keep credentials out of repositories. For security exercises, use systems you own or an authorized lab.

## Evidence to show

Include a runnable README, a diagram, representative test results, one failure you found, and the fix. Explain what remains unverified.

## Project design and acceptance

Choose a problem with a visible user and a finite scope. Write the acceptance criteria before building. A home-lab inventory should identify every device, owner, operating system, backup state, and update status; it should allow an operator to answer which machines need attention. A small web app should have a repeatable start command, persistent data, a test for its core behavior, and a recovery plan. A log investigation should separate observed events from hypotheses and preserve the query or script used to reach each finding.

## AI and security extensions

For a classifier, compare against a simple rule on a held-out set and report precision, recall, prevalence, and subgroup errors. For a document-answering system, store source IDs and revisions, enforce access before retrieval, test questions with no answer, and verify citation support. For a tool-using assistant, start with one reversible, narrow tool and test malformed arguments, denied permissions, timeouts, retries, and logs. The [AI agents](../articles/ai-agents.md), [model evaluation](../articles/model-evaluation-practice.md), and [AI threat modeling](../articles/ai-threat-modeling.md) articles explain these design choices.

## Reviewable portfolio evidence

Show a README that another person can follow, a system diagram, the repository history, test commands with results, and one failure you found and fixed. Explain why you chose the data and baseline and what you did not test. A GitHub reviewer should be able to clone the project, run a representative path, and inspect the evidence without relying on a presentation. If a model or cloud service is required, state the exact product, version, account requirement, expected cost, and a local or mock path for tests when possible.

## Suggested progression

Begin with a task whose inputs and outputs you can inspect directly. A home inventory teaches data modeling, identity of assets, and operational documentation. Add a small automation that detects missing updates or backups and test it against synthetic records. Next build a service with a user-facing path and deployment instructions. Then add a security exercise that requires a timeline and evidence. Only after those foundations should a tool-using AI agent be given an external action, because a reviewer needs to understand the conventional system it can affect.

For each project, write an acceptance test before implementation. Keep one known failure case and show how the code or process changed to address it. Use Git history to demonstrate the sequence of decisions. A portfolio README should name the exact tools and versions, include a diagram and run commands, and identify the limit of the evidence. This lets a hiring reviewer evaluate reasoning and reliability rather than a list of technologies.

## Evaluation rubric for a portfolio

A reviewer can score each project on four dimensions: whether it runs as documented, whether the design fits the problem, whether tests cover important failures, and whether the author explains tradeoffs honestly. A project that uses a sophisticated model but lacks a baseline or source provenance may be weaker than a simpler service with clear evidence. Include one change you rejected and why. This shows judgment as well as implementation.

If the project involves a real security event, avoid publishing private logs or identifying affected people. Use a synthetic or sanitized timeline and cite public primary records. State which parts are verified and which are illustrative. If the project uses a commercial model or hosted API, disclose the service and any cost needed to reproduce it. A local alternative can help readers inspect the method without purchasing the same service, but its results must be evaluated separately.

## References

National Institute of Standards and Technology. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)*. https://doi.org/10.6028/NIST.AI.100-1

Git Project. (n.d.). *Git documentation*. Retrieved November 29, 2026, from https://git-scm.com/doc

[← Index](../README.md) · [Project brief →](../templates/project-brief.md)
