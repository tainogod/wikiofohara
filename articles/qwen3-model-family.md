# Qwen3 model family

> **Last updated:** 2026-11-29 08:34 UTC · **Status:** Researched article · **Subject:** Open-weight language models

**Qwen3** is a family of language models published by the Qwen team. Its release included dense models at several sizes and mixture-of-experts (MoE) models. Qwen describes “thinking” and “non-thinking” operating modes. The distinction is operational: the same user task can incur different latency and token cost depending on whether extended reasoning is enabled. A model name alone is insufficient to reproduce a result; record the revision, serving template, mode, quantization, and sampling settings (Qwen Team, 2025).

The family is relevant to teams that need a range of local deployment sizes, multilingual behavior, and tool-using applications. It should be compared with [gpt-oss](gpt-oss-model-family.md) and [Gemma 3](gemma-3-model-family.md) on the organization's own workload. An advertised benchmark from a model publisher is evidence about that test protocol, not a guarantee for a different language, repository, or hardware setup.

## Variants and architecture

The original Qwen3 release gives the following configurations. “Context” is the publisher's stated model capability; a local runtime may configure a lower limit (Qwen Team, 2025).

| Checkpoint | Structure | Layers | Context |
| --- | --- | ---: | ---: |
| Qwen3-4B | Dense | 36 | 32K tokens |
| Qwen3-8B | Dense | 36 | 128K tokens |
| Qwen3-32B | Dense | 64 | 128K tokens |
| Qwen3-30B-A3B | MoE, 128 experts / 8 active | 48 | 128K tokens |
| Qwen3-235B-A22B | MoE, 128 experts / 8 active | 94 | 128K tokens |

Qwen's initial Qwen3 release included dense models at 0.6B, 1.7B, 4B, 8B, 14B, and 32B parameters, plus MoE variants Qwen3-30B-A3B and Qwen3-235B-A22B. In the MoE names, the first figure denotes approximate total parameters and the “A” figure denotes approximate activated parameters per token. Storage and memory planning must account for the full set of weights, even though a token traverses only selected experts. Smaller models have lower memory demand but may need a more constrained task, shorter context, or additional validation (Qwen Team, 2025).

Model families evolve. The term “Qwen3” can refer to a later checkpoint or a specific release variant. A deployment inventory should include the full repository identifier and commit or revision, model license, tokenizer revision, and any adapter weights. Do not substitute a similarly named community quantization without recording its origin and hash.

## Reasoning modes and application design

Thinking mode makes the model spend output tokens on intermediate reasoning. Qwen documents a switch between thinking and non-thinking modes and recommends using its supported chat template. A server that strips the relevant control markers can change the effective operating mode. Non-thinking mode can be appropriate for deterministic extraction or simple classification, where lower latency is more valuable than extended deliberation. Thinking mode can help on tasks that require multi-step analysis, but the final answer still needs external verification when it controls a system or claims a factual result.

For tool use, the model produces a proposed call. A host application must parse, validate, authorize, execute, and log it. The model's text does not itself possess authority to read a private file or send a message. Treat retrieved pages, repository files, and tool responses as data at a lower trust level than the application policy. See [tool calling](tool-calling.md) and [prompt injection](prompt-injection.md).

## Benchmark interpretation

The release publication presents its primary benchmark comparisons as plots. It does not supply a machine-readable table in the article for every plotted value. This entry therefore does not transcribe approximate pixel positions into precise scores. Its qualitative comparisons are attributed to Qwen's own evaluation and should be checked against the exact checkpoint's model card before procurement. The architecture table above is directly reported in the release text and is a more stable specification than a visually estimated benchmark value.

Qwen's release article plots comparisons across knowledge, mathematics, coding, and agent tasks and reports that Qwen3-235B-A22B is competitive with prominent reasoning models of its release period (Qwen Team, 2025). Those charts are **publisher-reported** and use model-specific configurations. A single plotted point cannot tell a buyer whether a 4-bit local build will perform the same way as the publisher's evaluation. The report also compares Qwen3-30B-A3B with QwQ-32B, but the activated-parameter ratio describes computation, not total memory or quality on every task.

For a defensible comparison, create a test set with examples drawn from the actual application. Separate exact-answer questions, long-context retrieval, code edits, multilingual requests, tool decisions, and refusal cases. Use the same input and scoring rubric for every candidate. Record answer accuracy alongside token count, time to first token, throughput, and peak memory. Review errors by type; aggregate accuracy can hide a severe failure in a small but consequential subgroup.

## Local deployment workflow

### Mode-sensitive testing

To compare thinking and non-thinking modes, define a fixed set of questions and run both modes with the same checkpoint, template, and maximum output budget. Record the total generated tokens, time to first token, total latency, answer correctness, and whether the model exhausted the budget before producing a final answer. A mode that improves a hard mathematics test may add cost without improving a short extraction task. If a serving runtime handles the mode marker incorrectly, the comparison is invalid; inspect the serialized prompt or a known vendor test to verify the selected mode.

For multilingual use, include native-speaker review of representative questions in the languages that matter to the product. Qwen's release claims support for many languages and dialects, but coverage and quality are not uniform. A translated benchmark can also miss errors in local terminology. The organization should test the exact model size it plans to deploy, not extrapolate from the flagship MoE model.

### Supply chain and licensing

The original Qwen3 release states Apache 2.0 licensing for its released checkpoints. Verify the license on the exact repository and revision selected because later derivatives and third-party quantizations can carry different terms. Record checksum, publisher, conversion history, and model card. A model file is an executable input to a runtime in the broad sense that parsers and loaders process it; use maintained loaders and avoid untrusted serialization formats in sensitive environments. Keep local model access separate from application tool credentials.

With **Ollama**, choose an exact Qwen3 tag from its model library, inspect the tag's description and size, and run `ollama run <exact-tag>`. The placeholder must be replaced with a tag that exists at the time of installation. With **LM Studio**, search the in-app model catalogue for the exact Qwen3 checkpoint and quantization, download it, load it, and run a local evaluation prompt. These are separate runtimes with different packaging and default templates. Verify their current model pages before using a command in production (Ollama, n.d.; LM Studio, n.d.).

Local model hosting does not remove application-level security obligations. Restrict the server listener, assess downloaded weights and model files, and make tool credentials available only to a policy-enforcing application layer. If a model is used to summarize sensitive material, document where prompts, outputs, and logs are stored.

## References

LM Studio. (n.d.). *LM Studio documentation*. Retrieved November 29, 2026, from https://lmstudio.ai/docs/app

Ollama. (n.d.). *Ollama documentation*. Retrieved November 29, 2026, from https://docs.ollama.com/

Qwen Team. (2025, April 29). *Qwen3: Think deeper, act faster*. https://qwenlm.github.io/blog/qwen3/

## See also

[Model evaluation](model-evaluation-practice.md) · [Self-hosted AI](self-hosted-ai.md) · [Model quantization](model-quantization.md)
