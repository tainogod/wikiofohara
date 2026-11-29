# Inference performance for language models

> **Last updated:** 2026-11-29 08:23 UTC · **Status:** Researched article · **Subject:** AI infrastructure

**Inference** is the computation that turns a model input into output. For an autoregressive language model, output is generated token by token after the input has been processed. Two timings matter to users: **time to first token**, which includes queueing and prefill, and **generation rate**, often measured in output tokens per second. A service can have fast generation yet feel slow on long documents because prefill dominates. Median latency also hides overload during peak concurrency.

## Workload and hardware

The weight checkpoint consumes memory before a request begins. The KV cache and temporary buffers add memory as context and concurrency grow. Quantization can reduce weight memory, but it may affect answer quality and does not shrink every component equally. A mixture-of-experts model activates only part of its weights per token, yet the complete checkpoint must be available. CPU-only, consumer GPU, and data-center GPU deployments therefore require different size and latency expectations. See [model quantization](model-quantization.md) and [self-hosted AI](self-hosted-ai.md).

Batching can improve hardware utilization by processing requests together. It can also increase latency for an individual request if the scheduler waits or if one request monopolizes memory. Prefix caching may save repeated prefill work when many requests share the same opening context. Its usefulness depends on exact prefix reuse and cache policy. Speculative decoding can accelerate some workloads by proposing tokens with a smaller model and validating them with the target model, but the benefit depends on acceptance rate and implementation.

## A measurement procedure

### Example capacity worksheet

Assume an internal assistant receives mostly 2,000-token inputs, sometimes 20,000-token documents, and must return about 500 tokens within an agreed response time. A test plan should use those distributions, not one 100-token prompt. Run one request and then the expected peak number of simultaneous requests. Report the 50th and 95th percentile time to first token and total completion time, plus failed requests. Repeat after a restart to capture cold model load. Record whether a request waited in a queue, exhausted KV-cache memory, or was truncated by the client.

If the large-document case fails, there are several different remedies. Reduce irrelevant context through retrieval, select a smaller model, lower concurrent capacity, add memory, or place an explicit document-size limit in the product. Each changes cost or answer quality. Re-run the task evaluation after changing context selection; a faster answer that omits the governing paragraph is not an improvement.

Define three request classes: short interactive, typical application, and worst expected input. For each, record input and output tokens, model revision, quantization, hardware, runtime, batch/concurrency, time to first token, total latency, output throughput, peak memory, and failures. Run a cold-start measurement separately from a warmed service. Then test expected peak concurrency and observe queueing. A single “tokens per second” number without the request distribution is not a capacity plan.

Compare quality under the same configurations. A faster quantized variant may be acceptable for drafting but fail a factual extraction task. Cost per million tokens can also mislead if one model requires more retries or human correction. Measure cost per **successful task** and include infrastructure idle time where a dedicated host is used.

## Operating an inference service

Set request and output limits to prevent one call from exhausting memory or occupying the server indefinitely. Add health checks that perform a small real inference, since a process can be alive while the model cannot load. Monitor queue depth, error rate, memory, disk, GPU utilization, and model load events. Preserve a known-good version and rollback procedure. A local endpoint still needs authentication and encrypted transport when accessed remotely; the inference runtime's speed features do not replace security controls.

## References

LM Studio. (n.d.). *Parallel requests*. Retrieved November 29, 2026, from https://lmstudio.ai/docs/app/advanced/parallel-requests

OpenAI. (2025). *gpt-oss-120b & gpt-oss-20b model card*. https://deploymentsafety.openai.com/gpt-oss/architecture

## See also

[Self-hosted AI](self-hosted-ai.md) · [Context windows](context-windows.md) · [Model evaluation](model-evaluation-practice.md)
