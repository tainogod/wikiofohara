# AI deployment checklist

> **Last updated:** 2026-11-29 08:34 UTC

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

[← Index](../README.md) · [Threat modeling →](threat-modeling.md)
