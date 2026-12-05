# AI Model Families Differ in Architecture, Inputs, and Deployment Cost

*Compare dense and expert-routed models, modality support, exact checkpoints, and publisher-reported results before testing a candidate on the target workload.*

**By Wiki of Ohara Editorial · Published 2026-11-28T21:37:09-08:00**

![A task and its input modality lead to candidate model families, exact checkpoints, runtime settings, and local evaluation](../media/diagrams/ai-model-families-feature.svg)

*Figure 1. Model selection starts with task and deployment constraints rather than a family name. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of OpenAI (2025), Qwen Team (2025), and Google (n.d.); no comparison was run.*

An AI model family groups related architectures or checkpoints, but a family name is not a complete technical specification. A particular variant has weights, tokenizer, training stage, modality support, context setting, and license. The surrounding runtime adds quantization, batching, templates, and tool access. The application adds retrieval, policy, and evaluation. Selection requires these details because two deployments with the same family label may behave differently.

Different families also address different tasks. Linear and tree models can be effective for structured prediction; embedding models encode items for similarity search; language models generate or score token sequences; diffusion models generate media; and multimodal models accept more than one input type. These labels overlap in applications. An assistant may combine an embedding model, a generative model, a reranker, and ordinary code that enforces permissions.

This article explains architecture and task fit, compares three documented open-weight families, reads publisher benchmarks cautiously, and identifies an operational model inventory. It does not rank the families by overall quality. The named specifications below come from publisher model cards checked for this revision; no checkpoint was downloaded, run, or benchmarked. The diagrams are conceptual rather than performance plots.

## Match Family and Modality to the Actual Task

For tabular classification or regression, a simple linear or tree baseline may offer adequate performance with lower serving complexity. For semantic retrieval, an embedding model creates vectors that can rank related passages; similarity still needs relevance and access checks. For text or code generation, a language model can draft an output, but fluent generation does not guarantee factual support or executable correctness. Model selection should begin with the output contract and cost of failure.

Media tasks add preprocessing and rights questions. A vision-language model may accept a chart image, but the application may resize or crop it before inference. An audio model may transcribe speech but omit an important name or number. A text-only model cannot be credited with image understanding because a user interface displays an image next to its answer. Evaluate the exact modality path and preserve the source asset when its details matter.

A published context-window size describes input capacity under documented settings, not reliable use of every token. Long-document questions should test retrieval, truncation, position sensitivity, and citation support. A model that handles a synthetic long prompt may still miss a policy clause buried in a real document. The [context windows](../articles/context-windows.md) article treats those tests in more detail.

## Distinguish Dense Computation From Expert Routing

A dense model applies its parameterized blocks to each token under its architecture. A mixture-of-experts (MoE) model routes a token through selected expert subnetworks, so total parameter count and active parameters per token describe different quantities. Active count does not equal total storage or memory need: the available experts and other weights still have to be managed by the runtime. Hardware capacity also depends on precision, cache, context, and concurrency.

OpenAI's gpt-oss card describes two text-only MoE variants. It lists 116.8 billion total and about 5.1 billion active parameters for gpt-oss-120b, and 20.9 billion total and about 3.6 billion active parameters for gpt-oss-20b (OpenAI, 2025). Those are publisher specifications for those releases, not measured resource use on this wiki's infrastructure. The same card describes reasoning effort and tool-use settings that can affect task results.

Qwen's April 2025 Qwen3 release includes both dense models and two MoE models, including Qwen3-30B-A3B and Qwen3-235B-A22B (Qwen Team, 2025). The suffixes indicate approximate total and activated parameter scales in the publisher's naming. The post-trained and base checkpoints have different intended behavior, and Qwen documents thinking-mode settings. A useful comparison must name the exact artifact and template, not just “Qwen3.”

![Dense execution and expert routing use different parameter paths while both require checkpoint and runtime context](../media/diagrams/ai-model-families-architecture.svg)

*Figure 2. Total and active parameter counts answer different capacity questions. Credit: Wiki of Ohara Editorial, original diagram. Provenance: conceptual comparison based on OpenAI (2025) and Qwen Team (2025); no memory or speed measurement is shown.*

## Read Named Model Profiles With Exact Variant Details

The wiki has separate profiles for [gpt-oss](../articles/gpt-oss-model-family.md), [Qwen3](../articles/qwen3-model-family.md), and [Gemma 3](../articles/gemma-3-model-family.md). They cover version-specific details beyond this decision guide. The table preserves a few publisher-described distinctions without treating a benchmark or download format as universal quality evidence.

| Family | Publisher-described variants | Boundary to check |
| --- | --- | --- |
| gpt-oss | 20b and 120b text-only MoE releases | Active versus total parameters; reasoning and tool settings |
| Qwen3 | Dense and MoE checkpoints, including 30B-A3B and 235B-A22B | Base versus post-trained variant; thinking mode and template |
| Gemma 3 | 1B, 4B, 12B, and 27B sizes | Text versus image support and size-specific results |

Google's Gemma 3 model card reports results by size and checkpoint type rather than one score for the whole family (Google, n.d.). Check each variant's documented input modalities before designing an image workflow. A smaller checkpoint may satisfy a constrained extraction task, while a larger one can be justified only by better target-task results after cost and latency are included. The table is a route to the specific profiles, not a procurement recommendation.

Open weights describe access to checkpoint artifacts, not identical license terms or unrestricted use. Read the official model card and license for the exact artifact. A community quantization, fine-tuned branch, or runtime conversion can retain the family name while changing numerical behavior or safety characteristics. Record both the original publisher and the conversion lineage when a derived artifact is deployed.

## Interpret Benchmarks Without Erasing Test Conditions

A benchmark result needs the exact checkpoint, prompt template, sampling or reasoning setting, tool availability, scoring harness, and date. OpenAI's model card shows results under distinct tool conditions; Google's card separates sizes and training stages (OpenAI, 2025; Google, n.d.). These are publisher-reported tests. They can help shortlist candidates, but they are not measurements of another organization's documents, codebase, or access policy.

Benchmark names indicate different tasks. Academic question sets, expert science questions, coding harnesses, and image understanding tests sample different abilities. None alone measures citation accuracy, long-document reliability, prompt-injection resistance, or maintenance burden. An apparently superior aggregate number can conceal failures on the cases that matter most to the application.

Build a local held-out suite with representative and difficult tasks, plus unacceptable error classes. Keep retrieval corpus, tool permissions, and evaluation conditions equivalent unless the experiment deliberately changes one of them. Measure latency, memory, throughput, and human correction time on the intended hardware. The [model evaluation practice](../articles/model-evaluation-practice.md) article explains a fuller comparison protocol.

![A model comparison retains checkpoint, prompt, tools, task set, and runtime details beside each reported result](../media/diagrams/ai-model-families-evidence.svg)

*Figure 3. A score is interpretable only with its configuration and test set. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original evaluation checklist informed by the cited model cards; no score was reproduced.*

## Inventory Checkpoints, Conversions, and Runtime Changes

For every deployment, record publisher, full model ID, revision or hash, license, modality, tokenizer, context setting, chat template, quantization, and serving runtime. Include the evaluation report and rollback artifact. A successful model load proves the files were accepted by the runtime, not that behavior matches the publisher's card. Recheck the target task after a template, kernel, precision, or model update.

Separate the model from its manager. Ollama, LM Studio, or another server may package and serve a checkpoint, while the checkpoint family defines weights and architecture. Runtime configuration still affects throughput, context handling, data paths, and security. A deployment comparison that changes both model and serving stack should report both changes rather than attributing every result to the model family.

The practical choice is conditional. Start with a task, error tolerance, privacy boundary, and hardware budget; then compare a simple baseline and a small set of exact candidate artifacts. Escalate size or complexity only when measured gains justify the operational cost. This article's family details were source checked, but no local hardware, quality, or security evaluation was completed.

## What's Next?

Pick one workload and list its input modalities, expected output, unacceptable errors, latency target, and data boundary. Use the linked model profiles to shortlist exact checkpoints, then record their licenses and serving requirements. Test all candidates on the same held-out tasks and intended hardware.

Preserve the full configuration and inspect failures before choosing a deployment. Publisher cards can support specifications and reported benchmark conditions, but only local evidence can establish suitability for the target application. Independent model-card review and hands-on comparison remain pending for this revision.

## Related Articles

- [gpt-oss model family](../articles/gpt-oss-model-family.md) — exact MoE releases and reported tests.
- [Qwen3 model family](../articles/qwen3-model-family.md) — dense and expert-routed variants.
- [Gemma 3 model family](../articles/gemma-3-model-family.md) — size and modality distinctions.

## Sources and References

Google. (n.d.). *Gemma 3 model card.* Gemma Documentation. https://gemma.ai/models/gemma-3/

OpenAI. (2025, August 5). *gpt-oss-120b & gpt-oss-20b model card.* OpenAI Deployment Safety Hub. https://deploymentsafety.openai.com/gpt-oss

Qwen Team. (2025, April 29). *Qwen3: Think deeper, act faster.* https://qwenlm.github.io/blog/qwen3/

## About the Author

Wiki of Ohara Editorial prepared this researched draft from the cited publisher model cards. No individual author, credential, or independent reviewer is asserted. Independent technical review remains pending.
