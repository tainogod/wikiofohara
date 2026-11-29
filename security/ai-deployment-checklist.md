# AI deployment checklist

> **Last updated:** 2026-11-29 11:08 UTC

Use this as a review aid, tailored to the system's risk. Record evidence and an owner for each item.

## Before launch

- [ ] Define intended users, allowed tasks, prohibited actions, and failure costs.
- [ ] Map data flows, trust boundaries, model providers, tools, and retention.
- [ ] Verify identities and permissions at data and tool boundaries.
- [ ] Test prompt injection, data leakage, malformed input, and unavailable dependencies.
- [ ] Evaluate representative tasks, subgroups, and out-of-scope requests.
- [ ] Set timeouts, rate limits, spend limits, logging, and incident contacts.
- [ ] Keep secrets out of prompts, logs, source control, and public outputs.
- [ ] Document human review for consequential decisions or actions.
- [ ] Test rollback and recovery using the actual deployment path.

## After launch

Monitor quality, abuse, cost, latency, and data access. Re-evaluate after model, prompt, tool, policy, or retrieval-data changes. Record incidents and use them to improve tests.

## Scope and inventory

Before deployment, write down the exact user task, the model and revision, endpoint, context builder, retrieval sources, tool list, credentials, logging location, and owner of each component. This inventory is necessary for both testing and incident response. A “uses ChatGPT” description does not identify whether the application calls the ChatGPT web product, an OpenAI API model, a local model through Ollama, or a third-party connector. Record the actual technology and data route.

## Release evidence

Run a held-out task suite on the exact production configuration. Include normal questions, missing evidence, conflicting sources, long inputs, prompt injections, malformed tool results, and permission-denied cases. Check citations against source revisions. For tool calls, inspect proposed arguments and confirm that application code blocks unauthorized actions. Measure latency, memory, cost, and rate limits under realistic concurrency. Keep test commands, outputs, and reviewer decisions with the release record. A model card is useful background; it cannot certify this application (NIST, 2024).

## Operational controls

Authenticate users and authorize retrieval before documents reach the model. Bind local inference servers to loopback unless remote access is required, and use encryption and authentication for remote access. Keep secrets out of prompts and model-readable files. Limit tool scopes and require review of concrete high-impact actions. Set input, output, and spend limits. Monitor error rates, unusual source selection, blocked actions, and quality reports. Define rollback for model, prompt, index, and runtime changes. The [self-hosted AI](../articles/self-hosted-ai.md) article gives additional local-service checks.

## Incident preparation

Know how to disable a tool, revoke a credential, remove a poisoned document from source and index, and identify affected requests. Preserve source IDs and revisions in logs without retaining unnecessary private content. Assign someone to decide when an answer correction or user notification is needed. Test this process in a safe environment. A control that exists only in a checklist but has never been exercised is an assumption, not evidence.

## Sign-off record

A release checklist should produce a record, not a row of unchecked aspirations. Name the model artifact and hash, runtime, prompts, index snapshot, tool definitions, reviewer, test-set version, and date. Link each high-impact requirement to evidence such as a denied-access test, restoration test, or measured latency result. Document exceptions with an owner and an expiration date. If a control is untested, label it as unverified rather than marking the release “secure.”

After deployment, run a small canary set through the production path and compare with the pre-release result. Confirm that monitoring receives errors and blocked actions. Keep a rollback for model, prompt, index, and code because these components can change independently. A successful rollback drill is stronger evidence than a plan that has never been exercised.

## User-facing behavior

The release record should also describe what the user sees when evidence is absent, a model times out, or a tool is denied. A clear “could not verify the answer from the available documents” response is preferable to a confident guess. A blocked action should identify what was blocked without exposing private policy details or secrets. If human approval is required, show the exact recipient, file, amount, or command that will be executed. A vague approval of an assistant's plan does not let the reviewer assess the actual side effect.

## Review of external claims

Before publishing an AI feature, verify marketing statements against release evidence. “Private” should correspond to a documented data route and retention policy. “Accurate” should identify a task set and measured result. “Secure” should point to tested boundaries and an incident response plan. A public model benchmark cannot establish the safety of a tool-using application built around it. Keep user-facing claims narrow enough that operators can reproduce the evidence behind them.

## References

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://doi.org/10.6028/NIST.AI.600-1

OWASP GenAI Security Project. (2025). *Top 10 for LLM applications*. https://genai.owasp.org/initiatives/top-10-for-llm-and-genai/

[← Index](../README.md) · [Threat modeling →](threat-modeling.md)
