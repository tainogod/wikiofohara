# Self-hosted AI

> **Last updated:** 2026-11-29 08:34 UTC · **Status:** Researched article · **Subject:** AI infrastructure

**Self-hosted AI** means the organization operates an inference service on hardware it controls or rents, instead of sending every inference request to a model provider's hosted endpoint. The phrase covers a laptop running one model, a workstation shared by a team, and a GPU cluster behind an internal API. Those arrangements have different failure modes. The technical boundary is where prompts, model weights, intermediate data, logs, and tool executions actually run. A local desktop interface that calls a remote model is not local inference.

Self-hosting is often chosen for control over data flow, predictable capacity, offline operation, or the ability to customize open weights. It transfers deployment work to the operator. Someone must select and license the model, size the hardware, secure the listener, test quality, patch the runtime, monitor failures, and retain records. The [Ollama](ollama.md), [LM Studio](lm-studio.md), and [llmster](llmster.md) articles describe three practical interfaces.

## System architecture

```mermaid
flowchart LR
  U[User or application] --> G[Authentication and policy gateway]
  G --> R[Inference runtime]
  R --> W[Model weights]
  R --> K[KV cache]
  G --> L[Operational logs]
  G --> T[Authorized tools]
```

*Figure 1. A local model still needs an application policy boundary. The gateway, rather than the model, controls identity, data access, and side effects.*

The runtime loads weights and computes tokens. A tokenizer and chat template transform messages into the format expected by the checkpoint. The KV cache stores attention state during generation; it grows with active requests and context length. A gateway handles authentication, rate limits, tenancy, and any permitted tool calls. Some desktop products combine several components, but the responsibilities remain distinct. Treat a model server's OpenAI-compatible API as a protocol surface, not as proof of equal behavior with OpenAI-hosted models.

## Capacity planning

Start with the exact checkpoint file size and supported precision. The memory budget must include weights, runtime overhead, KV cache, concurrent requests, and operating-system headroom. Four-bit quantization can reduce weight storage, but quality and speed depend on the quantization method and hardware. A model that barely loads at idle may fail under a long prompt or a second user. Measure both prefill time, which grows with input processing, and generation throughput, which determines response time after the first token. See [model quantization](model-quantization.md) and [inference performance](inference-performance.md).

Capacity is a service-level question. Define an expected request mix: input length, output length, peak concurrency, latency target, and availability target. Test that mix on the intended host. A benchmark of a single short prompt is insufficient for an internal service where multiple users submit documents at once. Hardware selection should follow those measurements rather than parameter count alone.

## Data handling and security

Map each data path. Prompts may enter through a web UI, command-line client, IDE extension, or API. Outputs may appear in logs or tracing systems. Model downloads, update checks, crash reports, and cloud integrations may contact external services. “Local” is therefore a property to verify, not a privacy label. Bind a server to loopback by default; when other hosts must connect, require authentication and encrypted transport at a gateway. Limit tool credentials to a separate process that checks the user's authority (NIST, 2024).

Downloaded models are supply-chain artifacts. Record repository, revision, publisher, license, hash, runtime, and quantization. Review model cards for training limitations and prohibited uses. A model's willingness to follow instructions is not a security control. An application that lets a model read arbitrary retrieved text and then send mail remains exposed to [prompt injection](prompt-injection.md), even when inference is fully offline.

## Evaluation and operations

### Build-versus-host decision

An organization should compare self-hosting with a hosted endpoint using the same workload. Include hardware purchase or rental, idle capacity, power, storage, operations time, model updates, security review, and the cost of failed or retried tasks. A local system may be cheaper for sustained high-volume use and more expensive for sporadic requests. The privacy decision also depends on contract terms and data routing, not only on whether the model runs in the same building. Document the required data boundary before selecting a vendor or runtime.

### A pilot acceptance test

Run one known-good checkpoint on one target host. Confirm the downloaded artifact and license, then test an ordinary prompt, a long prompt, and simultaneous requests. Measure accuracy on a held-out task set, time to first token, throughput, peak memory, and service recovery after restart. Inspect network connections during an offline test if isolation is a requirement. Next, connect one client through an authenticated gateway and verify that an unauthorized user cannot call the endpoint or retrieve another user's logs. Only then expand the corpus or attach tools.

Keep a configuration record with model hash, runtime version, listener address, logging settings, context limit, and update procedure. This record turns a local demonstration into an operable service. Without it, an operator cannot explain why a later answer differs or whether an incident involved the same model build.

Prepare a held-out test set before selecting a model. Include the organization's actual languages, document formats, codebase tasks, and failure cases. Compare candidates with identical prompts and a documented scoring rubric. Record answer quality, citations, refusal behavior, latency, memory, and cost per completed task. Pin revisions and rerun the test after any change to weights, runtime, template, retrieval pipeline, or tool permissions. Add logs that let an operator reconstruct which model and configuration handled a request without recording unnecessary secrets.

An operator also needs rollback. Keep a known-good checkpoint and configuration, document the startup process, and test recovery after a host restart. If data residency or offline operation motivates the project, verify that the complete path, including embeddings and document parsing, stays within the intended boundary.

## References

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://nvlpubs.nist.gov/nistpubs/AI/NIST.AI.600-1.pdf

Ollama. (n.d.). *Quickstart*. Retrieved November 29, 2026, from https://docs.ollama.com/quickstart

LM Studio. (n.d.). *LM Studio, llmster, and lms*. Retrieved November 29, 2026, from https://lmstudio.ai/docs/app/basics/lmstudio-vs-llmster-vs-lms

## See also

[Ollama](ollama.md) · [LM Studio](lm-studio.md) · [Model evaluation](model-evaluation-practice.md)
