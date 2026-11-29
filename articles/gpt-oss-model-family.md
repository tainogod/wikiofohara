# gpt-oss model family

> **Last updated:** 2026-11-29 11:08 UTC · **Status:** Researched article · **Subject:** Open-weight language models

**gpt-oss** is OpenAI's family of downloadable, text-only reasoning models. The two initial releases, gpt-oss-120b and gpt-oss-20b, differ in total parameter count, active parameters, checkpoint size, and hardware requirements. Both use a mixture-of-experts (MoE) transformer: only a subset of expert weights participates in each token's forward pass. A deployer still has to store or stream the full checkpoint. “Active parameters” is therefore a compute measure, not a statement that the remaining weights can be omitted from memory (OpenAI, 2025a, 2025b).

The models are available under Apache License 2.0. That license permits commercial use and modification, subject to its terms. Open weights do not reveal the training corpus, optimizer history, or every post-training decision. For local use, consult [self-hosted AI](self-hosted-ai.md), [Ollama](ollama.md), and [LM Studio](lm-studio.md).

## Architecture and deployment envelope

| Property | gpt-oss-120b | gpt-oss-20b |
| --- | ---: | ---: |
| Total parameters, reported | 116.8 billion | 20.9 billion |
| Active parameters per token | 5.1 billion | 3.6 billion |
| Transformer layers | 36 | 24 |
| Experts, total / selected | 128 / 4 | 32 / 4 |
| Published checkpoint size | 60.8 GiB | 12.8 GiB |
| Native context limit | 131,072 tokens | 131,072 tokens |
| Input and output | Text | Text |

The published checkpoints use MXFP4 quantization for most MoE weights. OpenAI reports that the larger checkpoint fits on a single 80 GB accelerator and the smaller can run on systems with 16 GB of memory. Those are feasibility statements, not throughput guarantees: runtime overhead, KV cache, batch size, context length, and other processes change actual memory demand. A long context can make KV cache a material part of the footprint. The model uses alternating dense and locally banded sparse attention, grouped multi-query attention, and rotary positional embeddings (OpenAI, 2025a, 2025b).

## Training and behavior

OpenAI describes a mostly English, text-only pretraining mix with STEM, code, and general knowledge, followed by supervised fine-tuning and reinforcement-learning post-training. The models support configurable reasoning effort. More effort can improve some tasks while increasing latency and generated tokens. Tool use is a capability of the model and surrounding software: the weights cannot browse the web or execute Python by themselves. A host application must expose tools and decide whether each requested action is authorized (OpenAI, 2025a).

The models use the Harmony message format. Integrators should use a compatible tokenizer and chat template, because collapsing role boundaries into plain text can change behavior and tool-call parsing. OpenAI publishes implementation guidance and a model card. A deployment should pin the exact model revision, serving runtime, prompt template, and generation settings so that a benchmark or incident can be reproduced.

## Reported benchmark results

OpenAI's model card reports the following **high-reasoning** results. They are developer-reported, obtained under the card's evaluation settings, and are not a ranking of all current models (OpenAI, 2025b).

| Benchmark and condition | 120b | 20b |
| --- | ---: | ---: |
| MMLU accuracy | 90.0% | 85.3% |
| GPQA Diamond, no tools | 80.1% | 71.5% |
| AIME 2025, no tools | 92.5% | 91.7% |
| SWE-bench Verified | 62.4% | 60.7% |

![Bar chart of publisher-reported GPQA Diamond results for gpt-oss-120b and gpt-oss-20b](../media/diagrams/gpt-oss-gpqa.svg)

*Figure 1. Original chart based on OpenAI's 2025 model card. High-reasoning, no-tools GPQA Diamond accuracy is 80.1% for gpt-oss-120b and 71.5% for gpt-oss-20b. The chart illustrates one evaluation condition, not a general ranking (OpenAI, 2025b).*

The condition matters. In the same card, AIME 2025 scores with tools are 97.9% and 98.7%, respectively. Combining tool-assisted and tool-free scores in a comparison would misrepresent the result. SWE-bench Verified measures a specific software repair workflow; it does not measure security of generated patches, maintenance quality, or performance on a private repository. See [model evaluation](model-evaluation-practice.md) for how to build a local test set.

## Operating and security considerations

### Choosing between the two sizes

The 20b checkpoint is a more realistic first candidate for a workstation with limited accelerator memory. The 120b checkpoint needs substantially more storage and memory even though its active parameter count is only moderately higher. If a task uses short classification prompts, compare the 20b model with smaller dense alternatives and a deterministic baseline. If it involves difficult reasoning or code repair, test both sizes with the same prompts and tool permissions. A higher benchmark score does not automatically offset slower response or higher operating cost for the target task.

An evaluation should distinguish a **weight package** from a **serving implementation**. The official checkpoint can be converted or quantized into formats used by a local runtime. That transformation may change output quality, context support, or performance. Record the original model revision, conversion tool, output file hash, runtime version, and prompt template. If a host exposes only a subset of the model's tool format, a tool benchmark from OpenAI's model card may not transfer.

### Model-card limitations

The model card states that the release is text-only. It also reports safety evaluations under OpenAI's test conditions. A local operator can change the system prompt, fine-tune the weights, and attach tools; those changes can alter both capability and risk. Open weights mean the provider cannot revoke a downloaded checkpoint after release. An organization should therefore apply its own access controls, model artifact inventory, and incident response procedure. Preserve the original model card in the release record and document every local change.

Running weights locally gives the operator control over inference infrastructure and data routing. It does not automatically make a deployment private: logs, telemetry, package downloads, enabled tools, remote clients, and a public HTTP listener can still expose data. Inspect the runtime's network settings, bind to loopback unless remote access is required, and place authentication and transport encryption in front of any remote endpoint. Keep the model's tool permissions separate from the model process. Follow [AI threat modeling](ai-threat-modeling.md) and [prompt injection](prompt-injection.md) for applications that retrieve untrusted content.

Before adoption, test the exact checkpoint and serving stack on representative tasks. Record accuracy, refusal behavior, hallucinations, first-token latency, tokens per second, peak memory, and energy or cost where relevant. Repeat the test after changing quantization or context settings. The published benchmark table is a starting point for a procurement decision, not evidence that the model will meet a particular organization's requirements.

## References

OpenAI. (2025a, August 5). *Introducing gpt-oss*. https://openai.com/index/introducing-gpt-oss/

OpenAI. (2025b, August 5). *gpt-oss-120b & gpt-oss-20b model card*. https://deploymentsafety.openai.com/gpt-oss/architecture

OpenAI. (n.d.). *Open models by OpenAI*. Retrieved November 29, 2026, from https://openai.com/open-models/

## See also

[Model quantization](model-quantization.md) · [Model evaluation](model-evaluation-practice.md) · [Self-hosted AI](self-hosted-ai.md)
