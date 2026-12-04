# Inference Performance Measures How Language Model Services Respond Under Load

*Separate queueing, prefill, decoding, and quality so a fast token rate does not hide a slow or unreliable user experience.*

**By Wiki of Ohara Editorial · Published 2026-11-29T00:25:24-08:00**

![Four stages from an arriving request through queueing, prefill, decoding, and completed response](../media/diagrams/inference-performance-feature.svg)

*Figure 1. A response contains several latency components with different remedies. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial interpretation of NVIDIA NIM benchmarking metrics and Hugging Face TGI metrics, checked 2026-12-03; no performance result is depicted.*

Inference performance describes how an already trained model serves real requests. For a language model, this includes the wait before work begins, processing the input, generating output tokens, and delivering the final response. A single tokens-per-second figure cannot describe all of those stages. The relevant unit is a workload on a specified model, runtime, and host, not a model name in isolation (NVIDIA, n.d.-a).

Interactive users notice the time until the first useful text appears, while batch jobs may care more about aggregate output over an hour. Both can degrade when many requests arrive together. Long inputs consume prefill work and key–value cache space; long outputs occupy decoding capacity. A benchmark that tests only a short prompt with one user can miss the application's actual constraint.

This article defines the common metrics, explains the memory and scheduling mechanisms behind them, and gives a practical measurement design. It distinguishes a hypothetical capacity worksheet from observed results. It also connects speed to answer quality and operational limits. No inference service, accelerator, or hosted API was benchmarked for this revision.

## Read Latency and Throughput as Different Measurements

Time to first token, or TTFT, is the interval from sending a request to receiving its first nonempty generated token in a streaming client. Depending on the measurement boundary, it includes network transfer, validation, queueing, and prefill. End-to-end latency spans request submission through the final output token. NVIDIA's NIM metrics documentation makes these definitions explicit and cautions that tool implementations differ (NVIDIA, n.d.-a).

Inter-token latency describes the gaps after the first token. Time per output token is often calculated from end-to-end latency minus TTFT, divided by generated tokens minus one. That expression is undefined for a response of one token or fewer. Streaming chunks may contain multiple tokens, so chunk intervals and per-token averages need not match; NVIDIA's TensorRT-LLM benchmark documentation calls out this distinction (NVIDIA, n.d.-b).

System output throughput is generated tokens divided by a stated observation interval across concurrent requests. Per-user token rate answers another question: how quickly one client receives its output. More concurrency may raise aggregate throughput while increasing queue time and lowering the experience of each interactive user. Record both measures, the number of successful requests, and failure or timeout counts rather than presenting a maximum rate alone.

## Connect Memory, Prefill, and Scheduling

A language model's weights occupy device memory before serving a request. Prefill processes the input tokens and builds attention state; decoding extends the response one step at a time. The key–value cache grows with active sequences and token lengths. Those components compete for memory, so the number of simultaneous requests depends on prompt length, output length, model architecture, precision, and runtime policy rather than weight size alone (Kwon et al., 2023).

A scheduler can batch requests to use an accelerator efficiently, but a request may wait for capacity or for a prefill slot. Continuous batching admits work as other sequences finish; cache-management methods try to avoid stranded memory. Kwon and colleagues described PagedAttention as a way to manage key–value cache blocks and improve serving throughput in their evaluated settings. Their published gains are results for their test conditions, not a speed promise for a different deployment (Kwon et al., 2023).

Hugging Face Text Generation Inference exposes separate queue duration, total request duration, input length, generated tokens, and mean time per token metrics (Hugging Face, n.d.). These counters help distinguish a slow model step from a saturated queue. A high queue duration suggests a capacity or arrival-rate issue; a high prefill component may point to long inputs. Before changing the runtime, confirm that the client and server use the same timing boundaries.

![Request classes with short, typical, and long inputs mapped to separate latency and memory observations](../media/diagrams/inference-performance-workload.svg)

*Figure 2. A request distribution tests capacity more honestly than one fixed prompt. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original measurement design informed by NVIDIA and Hugging Face metric definitions, checked 2026-12-03; illustrated classes are hypothetical.*

## Build a Reproducible Capacity Worksheet

Start with the application's request distribution, not the server's most favorable sample. For an illustrative document assistant, define short questions, typical retrieved passages, and long documents; specify expected input and output token ranges for each. The numbers belong in a local workload specification and are not measurements in this article. Preserve the model revision, tokenizer, prompt template, precision, runtime version, hardware, and input data set so a later comparison has the same basis.

Run warm single-request trials for each class, then a cold start that includes model loading. Increase simultaneous clients and offered request rate toward the expected peak. For each run, collect TTFT, end-to-end latency, inter-token or per-output-token latency, queue time, successful requests, failures, input and output token counts, and peak memory. Report median and tail percentiles with sample count and the exact interval; a percentile without enough observations or a distribution is easy to misread.

Use the same definitions when comparing platforms. A streaming client that starts its timer before network transit is not directly comparable to a server metric that begins after validation. Record client time and server time separately where available. TensorRT-LLM's serving benchmark reports request throughput, output throughput, TTFT, time per output token, inter-token latency, and end-to-end latency; its example output is documentation, not a result for this wiki (NVIDIA, n.d.-b).

## Interpret Optimizations and Their Costs

Quantization may reduce weight memory and sometimes improve speed, but its effects depend on hardware kernels, model format, and workload. It can also change task accuracy; memory saved on weights does not remove every cache or temporary buffer. Compare the same task evaluation before accepting a faster configuration. See [model quantization](model-quantization.md) for the precision tradeoff and [model evaluation practice](model-evaluation-practice.md) for evaluation design.

Prefix caching can avoid repeated prefill work when requests share an eligible prefix. Retrieval can shorten an oversized input by selecting relevant passages, but an omitted exception may make the answer wrong. Speculative decoding may reduce decoding time when draft tokens are accepted often enough; it adds another model or mechanism and may offer little gain for an unsuitable workload. None of these changes should be judged from throughput alone.

An overloaded service can preserve high active-generation speed while users wait in a queue. Set input, output, concurrency, and timeout limits based on the product's needs; monitor rejections as well as completed requests. A small real inference health check can detect failure to load a model that a process-alive check misses. Keep a rollback path for model and runtime changes, since a seemingly faster build can regress tail latency or quality.

![Decision chart linking queue, prefill, decode, and quality symptoms to targeted investigations](../media/diagrams/inference-performance-diagnosis.svg)

*Figure 3. Different symptoms call for different checks before changing capacity. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original diagnostic synthesis of documented metrics, checked 2026-12-03; arrows are hypotheses to test, not proven fixes.*

## Operate Against a Service-Level Objective

Choose a target that describes the user task, such as successful completion within a specified response window at a stated load. A target should say whether it applies to first token or final response, which request class it covers, and how timeouts count. A batch summarization job may accept a longer first-token wait for higher aggregate throughput; an interactive assistant may not. Keep the quality threshold beside the latency target so an incomplete but fast answer does not pass.

For a comparison across self-hosted runtimes, pin the same checkpoint or document its digest and quantization difference. Record context limit, batch settings, sampling parameters, hardware, network path, and warm-up state. Hosted APIs add rate limits and transit latency that a local server test may omit. Cost per successful task is usually more meaningful than cost per token when retries, human correction, and idle hardware vary.

This revision checked NVIDIA's NIM metric definitions, NVIDIA's TensorRT-LLM benchmark documentation, Hugging Face TGI metrics, and the PagedAttention paper. The article's diagrams were authored for this page and its relative links and SVG files were checked locally. The capacity worksheet remains an illustration; no server, benchmark command, or task-quality evaluation was run. Independent performance engineering review is pending.

## What's Next?

Define three real request classes from application traffic and capture their input and output length distributions without collecting unnecessary sensitive content. Select one model and runtime revision, then measure client-visible latency and server-side stages under warm, cold, and peak-load conditions. Publish both successes and failures with the test environment so others can repeat the comparison.

Investigate the largest measured delay before selecting an optimization. Queue pressure, long prefill, slow decoding, and bad answers have different causes. Re-test task quality and tail latency after any change, then revisit the service-level objective as workload patterns shift.

## Related Articles

- [Model quantization](model-quantization.md)
- [Context windows](context-windows.md)
- [Model evaluation practice](model-evaluation-practice.md)

## Sources and References

Hugging Face. (n.d.). *Metrics: Text Generation Inference*. Retrieved December 3, 2026, from https://huggingface.co/docs/text-generation-inference/reference/metrics

Kwon, W., Li, Z., Zhuang, S., Sheng, Y., Zheng, L., Yu, C. H., Gonzalez, J. E., Zhang, H., & Stoica, I. (2023). *Efficient memory management for large language model serving with PagedAttention*. Proceedings of the 29th Symposium on Operating Systems Principles. https://arxiv.org/abs/2309.06180

NVIDIA. (n.d.-a). *Metrics*. NIM Benchmarking Documentation, LLM version 2.0.0. Retrieved December 3, 2026, from https://docs.nvidia.com/nim/benchmarking/llm/metrics

NVIDIA. (n.d.-b). *Run benchmarking with trtllm-serve*. TensorRT-LLM documentation. https://github.com/NVIDIA/TensorRT-LLM/blob/main/docs/source/commands/trtllm-serve/run-benchmark-with-trtllm-serve.md

## About the Author

Wiki of Ohara Editorial prepared this article. No individual author, credential, or independent technical reviewer is attributed to this revision.
