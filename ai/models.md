# AI model families

> **Last updated:** 2026-11-29 08:34 UTC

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

**Parameters** are learned weights. A **context window** is the input capacity of a model call. A **token** is a model input or output unit, often smaller than a word. None alone predicts quality.

[← Index](../README.md) · [Evaluation →](evaluation.md)
