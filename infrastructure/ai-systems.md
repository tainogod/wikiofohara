# AI system infrastructure

> **Last updated:** 2026-11-29 08:34 UTC

An AI application is more than a model endpoint. It often includes an input interface, identity layer, orchestration code, model service, retrieval store, tools, logs, and human review.

## Request path

User input → authentication and authorization → input handling → retrieval or tool calls → model inference → output checks → response and audit record.

At each boundary ask: What data crosses it? Who controls it? What happens if it fails? Can the model cause an external action?

## Operational choices

- **Hosted API or self-hosted model:** compare control, cost, latency, data handling, and maintenance.
- **CPU, GPU, accelerator:** match throughput and memory requirements to workload.
- **Batching, caching, quantization:** can reduce cost or latency, but may affect quality or freshness.
- **Observability:** log request IDs, versions, latency, errors, tool actions, and privacy-safe quality signals.
- **Resilience:** set timeouts, retries, rate limits, fallback behavior, and budget limits.

Keep training data, retrieval content, prompts, model versions, and dependencies traceable. Avoid logging secrets or sensitive prompts by default.

[← Index](../README.md) · [RAG and agents →](../ai/rag-and-agents.md)
