# AI model families

> **Last updated:** 2026-11-29 11:08 UTC

Different model families solve different problems. A model name does not describe the full application or prove suitability.

| Family | Typical use | Limitation to check |
| --- | --- | --- |
| Linear and tree models | Tabular prediction | Data quality and distribution shift |
| Neural networks | Images, speech, language | Data and compute needs |
| Embedding models | Similarity and retrieval | Similarity is not truth |
| Language models | Generate text and code | Confident errors and prompt sensitivity |
| Diffusion models | Generate images and other media | Control and provenance |
| Multimodal models | Combine text, image, audio, or video | Uneven capability across modalities |

Choose candidates using task, error tolerance, latency, cost, privacy boundary, and deployment constraints. Compare them on the same representative evaluation set. Measure the whole application, including retrieval and tools.

## Named model profiles

The following articles identify specific checkpoints, architecture, deployment constraints, and the conditions under which the publisher reported benchmark results:

| Model family | Deployment form | Details to compare |
| --- | --- | --- |
| [OpenAI gpt-oss](../articles/gpt-oss-model-family.md) | Downloadable open weights | 20b and 120b variants, active parameters, context, checkpoint size, reported MMLU, GPQA, AIME, and SWE-bench results |
| [Qwen3](../articles/qwen3-model-family.md) | Downloadable open weights | Dense and mixture-of-experts variants, thinking mode, exact checkpoint and template |
| [Gemma 3](../articles/gemma-3-model-family.md) | Downloadable open weights | 1B to 27B sizes, text or image input, context and local hardware requirements |

The [model evaluation](../articles/model-evaluation-practice.md) article describes how to compare these candidates on a held-out task set. Report tool use, prompt template, quantization, and reasoning setting with every benchmark. A number without its test protocol is unsuitable for procurement or a technical recommendation.

## Hosting and runtime choices

[Ollama](../articles/ollama.md) is a model manager and local runtime that can also connect to cloud models. [LM Studio](../articles/lm-studio.md) is a desktop environment for local models. [llmster](../articles/llmster.md) is LM Studio's headless daemon, controlled through the `lms` CLI. The [self-hosted AI](../articles/self-hosted-ai.md) article covers capacity, data paths, security, and operations. These are runtime choices, not model families; a checkpoint can behave differently when its tokenizer, quantization, template, or context configuration changes.

## Architecture and task fit

A **dense** model uses its parameterized layers for each token. A **mixture-of-experts** model routes token computation through selected expert subnetworks; its total parameter count and active parameter count describe different constraints. All weights may still need to be available in storage or memory. A **multimodal** model may accept image, audio, or video inputs, but capability can vary sharply by modality and preprocessing. A **text-only** model cannot be assumed to understand a screenshot because an application displays one next to its answer.

The task determines useful comparisons. A small model can be adequate for classification or extraction with a constrained schema. A large reasoning model may help on unfamiliar code repair, but it may cost more, respond more slowly, or require tools. For document question answering, retrieval quality and citation checks can matter more than moving to a larger base model. For an agent, tool-call accuracy and authorization design matter alongside language ability. Start with the [model evaluation](../articles/model-evaluation-practice.md) protocol and include a non-model baseline when one exists.

## Reading benchmarks

A score must identify the exact checkpoint, revision, task, prompt or few-shot setting, tool availability, and scoring method. In OpenAI's gpt-oss model card, AIME scores differ with and without tools. Google's Gemma 3 card reports separate results for each model size and for instruction-tuned versus pretrained checkpoints. These are publisher-reported measurements on specific tests. They are useful for screening candidates, while a held-out local task set determines whether the candidate works for this wiki's audience or an organization's application.

Benchmark names also describe different capabilities. MMLU-style tests sample academic questions; GPQA Diamond is a difficult expert-question set; HumanEval tests code generation under its harness. None measures every aspect of safety, factual grounding, multilingual performance, or software maintenance. A model's context-window size is a capacity specification, not a long-document accuracy result. The [context windows](../articles/context-windows.md) article describes position and truncation tests.

## Model inventory and change control

For each deployed model, record publisher, full model ID, revision or hash, license, modality, context setting, tokenizer, chat template, quantization, runtime, and evaluation report. A download from a community quantization repository may use the same family name as an official checkpoint while changing precision or packaging. Keep the original model card and conversion details. After a model or runtime update, rerun the same task suite and preserve a rollback path. A successful load does not establish equivalent behavior.

## References

Google. (n.d.). *Gemma 3 model card*. Retrieved November 29, 2026, from https://gemma.ai/models/gemma-3/

OpenAI. (2025). *gpt-oss-120b & gpt-oss-20b model card*. https://deploymentsafety.openai.com/gpt-oss/architecture

Qwen Team. (2025, April 29). *Qwen3: Think deeper, act faster*. https://qwenlm.github.io/blog/qwen3/

**Parameters** are learned weights. A **context window** is the input capacity of a model call. A **token** is a model input or output unit, often smaller than a word. None alone predicts quality.

[← Index](../README.md) · [Evaluation →](evaluation.md)
