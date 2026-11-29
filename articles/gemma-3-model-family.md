# Gemma 3 model family

> **Last updated:** 2026-11-29 08:23 UTC · **Status:** Researched article · **Subject:** Open-weight language and vision models

**Gemma 3** is a family of open-weight models released by Google. The family spans small on-device models and larger instruction-tuned models. Google documents 1B, 4B, 12B, and 27B sizes; the 1B model is text-only, while larger members support image input in addition to text. “Open-weight” means the model parameters can be obtained under the applicable Gemma terms. It does not mean that all training data or development decisions are published (Google, 2025a, 2025b).

For an operator, the important choice is the particular checkpoint and task. A 1B text model on a laptop and a 27B vision-language model on a workstation have different memory, latency, and evaluation requirements. A model profile should therefore name its size, instruction-tuned or pretrained form, revision, precision or quantization, and serving runtime. See [self-hosted AI](self-hosted-ai.md) and [model quantization](model-quantization.md).

## Technical design

Google describes Gemma 3 as a decoder transformer family with architecture changes intended to improve long-context efficiency. Its technical materials describe alternating local and global attention and a 128K-token context window for the larger models. Context capacity is a maximum input envelope, not a promise of reliable recall from every position. Long prompts also consume KV-cache memory and prefill time. The 1B model has a smaller context envelope; consult the exact model card before provisioning it (Google, 2025a, 2025b).

The multimodal members process images through a vision encoder and feed visual representations into the language model. This enables visual question answering, but it does not make the system a validated image classifier for safety-critical use. Image resolution, preprocessing, prompt wording, and evaluation dataset affect results. An application should test its actual image pipeline, including orientation, text-heavy images, low contrast, and cropped inputs.

## Published evaluation and its limits

Google's Gemma 3 model card reports the following results for **instruction-tuned** checkpoints. All listed text tests are zero-shot. They are publisher-reported and should be read with the card's evaluation notes (Google, n.d.).

| Benchmark | 1B | 4B | 12B | 27B |
| --- | ---: | ---: | ---: | ---: |
| GPQA Diamond | 19.2 | 30.8 | 40.9 | 42.4 |
| MMLU-Pro | 14.7 | 43.6 | 60.6 | 67.5 |
| HumanEval | 41.5 | 71.3 | 85.4 | 87.8 |

For multimodal evaluation, the card reports MMMU validation scores of 48.8, 59.6, and 64.9 for the 4B, 12B, and 27B instruction-tuned models. The 1B text-only model does not have a directly comparable image score. These scores use different datasets and cannot be averaged into a single “quality” number.

Google's release materials provide benchmark comparisons for instruction-following, multilingual performance, math, coding, and multimodal tasks (Google, 2025a, 2025b). The published results establish that the family was evaluated across these categories. They do not establish performance for a specific quantized build or private dataset. The model's 1B, 4B, 12B, and 27B members should never be collapsed into one “Gemma 3 score.” Benchmark tables also require attention to whether a result used the base or instruction-tuned checkpoint, few-shot prompting, a particular image input, or tool assistance.

A local evaluation should include at least three kinds of evidence. First, score representative examples with an explicit rubric and a held-out set. Second, inspect failures for unsupported claims and wrong citations, especially in retrieval-based applications. Third, measure operational behavior on target hardware: memory, prefill latency, generation throughput, and performance under concurrent users. The [model evaluation](model-evaluation-practice.md) article gives a repeatable protocol.

## Deployment procedure

For **LM Studio**, download a Gemma 3 model from the in-app catalogue, selecting the exact size and quantization that fits the host. Inspect the model card and license before use. Load the model, run a small prompt set, and record the model identifier shown by LM Studio. If another application needs the model, enable LM Studio's local server and verify its bind address before connecting a client (LM Studio, n.d.).

For **Ollama**, select an exact Gemma 3 tag from the Ollama library and run `ollama run <exact-tag>`. This command names the Ollama runtime, not Google AI Studio or the Gemini API. Pulling a model through a runtime adds another supply-chain dependency: pin the tag or digest where practical and record the runtime version. With any host, test a representative long prompt because default context settings may be lower than the model's published maximum.

## Security and governance

Self-hosting can keep inference traffic on premises if every surrounding component is local. Confirm whether model search, download, update checks, logs, or analytics contact external services. The model's output should be treated as untrusted input to downstream code. Parse structured output, validate it against a schema, and authorize side effects outside the model. In a vision workflow, image metadata and embedded text can carry private information or instructions that the model may repeat or follow. Apply the same [prompt-injection](prompt-injection.md) controls to image-derived text as to retrieved webpages.

## References

Google. (n.d.). *Gemma 3 model card*. Retrieved November 29, 2026, from https://gemma.ai/models/gemma-3/

Google. (2025a, March 12). *Introducing Gemma 3: The developer guide*. Google for Developers Blog. https://developers.googleblog.com/en/introducing-gemma3/

Google. (2025b). *Gemma explained: What's new in Gemma 3*. Google for Developers Blog. https://developers.googleblog.com/en/gemma-explained-whats-new-in-gemma-3/

LM Studio. (n.d.). *LM Studio documentation*. Retrieved November 29, 2026, from https://lmstudio.ai/docs/app

## See also

[Self-hosted AI](self-hosted-ai.md) · [Model evaluation](model-evaluation-practice.md) · [Context windows](context-windows.md)
