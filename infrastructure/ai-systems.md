# AI system infrastructure

> **Last updated:** 2026-11-29 11:08 UTC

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

## Components of a production service

A deployed AI service has an entry point, identity check, context construction, model endpoint, output handling, logging, and often retrieval or tools. The model endpoint may be a hosted API or a local runtime such as [Ollama](../articles/ollama.md), [LM Studio](../articles/lm-studio.md), or [llmster](../articles/llmster.md). The architecture diagram should show where prompts, documents, weights, credentials, and logs reside. This determines privacy, latency, and recovery more directly than a product name.

```mermaid
flowchart LR
  U[Client] --> G[Auth and rate gateway]
  G --> C[Context and retrieval]
  C --> M[Model server]
  M --> G
  G --> P[Output and tool policy]
  P --> U
```

*Figure 1. A model server is one component. The gateway and policy layer manage identity, limits, and actions.*

## Capacity and performance

Plan for the model's full weight footprint, runtime overhead, KV cache, and concurrent users. A published context window is not the same as a tested service capacity. Measure cold start, time to first token, output throughput, peak memory, queueing, and failure under expected load. For a local deployment, model quantization can reduce memory while changing output quality. A cloud API shifts capacity management to a provider but introduces network latency, rate limits, and contract terms. Compare on cost per successful task rather than price or tokens alone. See [inference performance](../articles/inference-performance.md).

## Data and tool boundaries

Retrieval must enforce the user's permission before passages reach the model. A vector store is a derived data store with its own retention and access controls. Tool calls can change files or send data; validate and authorize them outside the model. Keep credentials in a service boundary, not in prompts. Store model revision, prompt template, index revision, and tool schema with evaluation results so a failure can be reproduced. The [AI threat modeling](../articles/ai-threat-modeling.md) article provides a method for tracing attacker-controlled content to possible side effects.

## Operations and release

Pin model and runtime versions, maintain a rollback, and rerun held-out tests after a change. Monitor answer quality and permission failures alongside ordinary uptime. If an index or model is unavailable, the service should report the limit instead of inventing an answer. Log enough metadata to trace an incident without retaining unnecessary private content. NIST's generative AI profile connects measurement, governance, and risk management across the lifecycle (NIST, 2024).

## Failure isolation

If an answer is wrong, inspect which layer failed. The retriever may have omitted the governing passage; the context builder may have truncated it; the model may have ignored it; the citation renderer may have attached the wrong source ID. Keep request-level metadata that lets an operator distinguish these cases. If a tool action fails, record the proposed arguments, authorization result, target-service response, and retry state. This prevents an answer-quality problem from being “fixed” by changing an unrelated model setting and gives a security investigator the evidence needed to trace side effects.

## Model routing and tenancy

If several models serve one application, route by explicit task and policy. A fast small model may handle extraction, while a larger model handles difficult reasoning. Record which model answered each request. Do not silently substitute a model with different data handling or license terms when a preferred endpoint fails. In a multi-tenant service, isolate documents, embeddings, logs, and tool credentials by tenant. Test with a user who should be denied access to another tenant's source. A model's ability to follow a “do not reveal” instruction is not the isolation control.

## Release experiment

Prepare representative requests with known answers, long inputs, and adversarial content. Test the exact deployed gateway, retriever, runtime, and model, not each part only in isolation. Check answer support and citations, tool authorization, cold-start latency, peak concurrency, and recovery after restart. Preserve the artifact versions and test outputs. When a change fails, compare each layer before changing the model: the index may be stale, the prompt builder may truncate, or the tool service may have lost permission.

## References

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://doi.org/10.6028/NIST.AI.600-1

OpenAI. (2025). *gpt-oss-120b & gpt-oss-20b model card*. https://deploymentsafety.openai.com/gpt-oss/architecture

[← Index](../README.md) · [RAG and agents →](../ai/rag-and-agents.md)
