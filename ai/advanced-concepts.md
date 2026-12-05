# Advanced AI Techniques Solve Different Problems and Need Separate Evidence

*Choose retrieval, adaptation, compression, multimodal processing, or tool use by the observed failure, then evaluate the changed system against a fixed baseline.*

**By Wiki of Ohara Editorial · Published 2026-11-28T21:37:09-08:00**

![Five AI intervention paths branch from a diagnosed failure to retrieval, adaptation, compression, multimodal processing, or agent workflow](../media/diagrams/advanced-concepts-feature.svg)

*Figure 1. Different interventions address different model-system failures. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of Lewis et al. (2020), Hu et al. (2022), Dettmers et al. (2023), and Autio et al. (2024); no comparative experiment was run.*

Advanced AI techniques should be selected for a defined problem rather than stacked because they sound sophisticated. Retrieval can supply current evidence; weight adaptation can alter behavior; quantization changes numerical representation to reduce deployment demands; multimodal components accept new input types; and agents can choose actions through tools. Each intervention changes a different part of the system and creates a different failure surface.

For example, a model that cites an outdated manual may need a current retrieval source, while a model that sees the correct passage but repeatedly violates a response format may need a better prompt, schema, or adaptation. A model that does not fit available hardware presents a capacity problem, not a knowledge-freshness problem. Tool access adds permissions and side effects rather than simply improving answer fluency. Measuring the wrong outcome can make an intervention appear successful while the actual user problem persists.

This article compares these choices and explains what evidence is needed before declaring improvement. It draws on primary research on retrieval, low-rank adaptation, quantized fine-tuning, and official risk guidance. The examples are hypothetical and the diagrams are conceptual. No model was fine-tuned, quantized, benchmarked, or connected to a tool for this revision.

## Diagnose the Failure Before Selecting an Intervention

Start with representative tasks and classify the observed error. Was the necessary fact absent from the model's available context, present but ignored, or correctly used with the wrong output form? Was the failure caused by model behavior, retrieval quality, input preprocessing, tool permissions, or insufficient compute? Save the input, model and system versions, expected output, actual output, and human judgment criteria. Without that record, a later improvement may reflect changed examples rather than a better method.

Set a baseline that matches the proposed change. Compare retrieval against an answer without retrieved evidence on the same questions; compare an adapted checkpoint against its base model under the same prompts; compare a compressed checkpoint against the original on the same hardware and tasks. For an agent, compare a tool-using sequence against a fixed workflow with the same data and permissions.

Use held-out cases and failure categories. An evaluation set should include normal tasks, ambiguous questions, absent answers, changed documents, and cases where a confident response would be harmful. NIST's generative AI profile emphasizes measurement, provenance, and risk management across the system lifecycle (Autio et al., 2024). A single attractive demonstration does not establish calibration, robustness, or permission safety for the deployment distribution.

## Separate Retrieval, Prompting, and Weight Adaptation

Prompting changes instructions and examples at inference time without changing model weights. Retrieval-augmented generation (RAG) supplies external passages that can be updated independently of the model checkpoint. Lewis and colleagues (2020) studied a formulation combining parametric generation with a non-parametric document index. In practice, retrieval can help with changing facts only when the relevant passage is found, authorized, current, and used correctly in the answer.

Fine-tuning changes trainable model parameters using additional examples. Low-rank adaptation (LoRA) freezes pretrained weights and trains smaller low-rank matrices in selected layers; Hu and colleagues (2022) studied it as a parameter-efficient approach. This can be useful for a repeated task behavior or domain pattern, but it does not turn an evolving manual into a live database. The base checkpoint, adapter, data lineage, and serving configuration all need versioned records.

Consider a hypothetical assistant answering questions about a policy revised last week. First test whether it can retrieve the current policy and cite the correct revision. If the passage is present but the answer format is wrong, test a clearer instruction or schema with held-out questions before training. If behavior remains weak despite adequate evidence, compare an adapter against the same baseline. This sequence isolates a plausible cause instead of treating RAG and training as interchangeable fixes.

![A diagnosis of stale facts, format errors, and repeated task behavior points to retrieval, prompting, or adaptation with different checks](../media/diagrams/advanced-concepts-choice.svg)

*Figure 2. The decision path identifies a first experiment, not a universal ranking of methods. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Lewis et al. (2020) and Hu et al. (2022); no accuracy gain is depicted.*

## Evaluate Compression and Student Models on the Target Workload

Quantization represents weights or activations with reduced numerical precision to lower storage or serving cost. Its quality effect depends on model, method, hardware, and task. QLoRA combines a quantized pretrained model with low-rank adaptation for memory-efficient fine-tuning; Dettmers and colleagues (2023) reported results for their studied setup. That paper does not establish that every four-bit conversion preserves behavior or that all serving stacks have the same speed.

Distillation trains a student model to reproduce selected behavior of a teacher or target distribution. A smaller student can be easier to deploy, but its performance is bounded by the examples, objective, and model capacity. It may imitate the teacher's mistakes or lose abilities outside the selected tasks. Compare both routine and consequential edge cases, and keep the teacher, student, and training data versions distinct.

Define the deployment constraint before choosing either approach. Measure memory, latency, throughput, and quality on the intended hardware and query mix. Include difficult cases such as long context, rare identifiers, multilingual inputs, or code if those matter to users. If a smaller model passes only an average benchmark but fails a critical class, the cost reduction may not meet the service's actual acceptance rule.

## Test Uncertainty and Multimodal Inputs at the Pipeline Boundary

A fluent answer can be wrong even when it includes a detailed explanation. Repeating a prompt or asking the same model for confidence may reveal instability, but agreement among samples is not independent evidence. Calibration concerns how reported confidence relates to observed correctness on a defined distribution. For factual work, check source support; for code, run tests and inspect changes; for safety-critical decisions, use appropriate human and system review.

Multimodal systems add input transformations that text-only tests do not exercise. A vision pipeline may resize or crop an image before the model sees it; an audio pipeline may omit a name or number; a video workflow may sample only some frames. Preserve source assets and preprocessing settings when evaluating a claim.

Separate evidence provenance from model confidence. Record which retrieved document, image crop, audio segment, or tool output supported a conclusion, along with its revision and access status. NIST's generative AI profile discusses provenance tracking and evaluation as parts of risk management (Autio et al., 2024). These records do not make an answer automatically correct, but they let reviewers check what the system actually used and identify a failing pipeline stage.

![Evaluation traces model output to source passage or media input, preprocessing, and an independent task-specific check](../media/diagrams/advanced-concepts-evidence.svg)

*Figure 3. Task-specific evidence and input provenance support review of uncertain outputs. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original evaluation model informed by Autio et al. (2024); no calibration experiment was performed.*

## Give Agent Workflows Narrow Authority and Clear Stop Rules

An agentic system chooses steps, calls tools, observes results, and may continue toward a goal. Anthropic's engineering guidance distinguishes predefined workflows from agents that dynamically choose their own process (Anthropic, 2024). Greater flexibility can help with variable tasks, but it also increases the number of possible actions and failure paths. Describe the actual loop and tool permissions rather than calling any chatbot with a tool an autonomous agent.

Keep authorization outside the model's generated text. A tool response, retrieved page, or document can contain instructions from a less trusted party; the application must treat them as data rather than policy. Limit tools to necessary scopes, set budgets and stop conditions, and require approval for consequential actions. Evaluate complete sequences, including partial failure and recovery, not only the final written answer.

Connect the result to neighboring wiki subjects. [AI agents](../articles/ai-agents.md) explains the broader system, [tool calling](../articles/tool-calling.md) covers the invocation boundary, and [AI threat modeling](../articles/ai-threat-modeling.md) addresses attacker influence. An agent can also use retrieval or an adapted model, but each component needs its own evidence. Combining them without separate tests makes it difficult to tell whether a gain or failure came from the model, context, or action policy.

## What's Next?

Choose one observed failure and state a measurable acceptance rule. Preserve a baseline and change one component first: retrieval source, instruction, adapter, precision, preprocessing, or tool permission. Run the same held-out cases, record the complete configuration, and inspect both improvements and regressions.

If the workflow takes actions, add a test of authorization, stop rules, and recovery from an erroneous tool result. This article's sources and links were checked, but none of its proposed model or agent experiments were executed. Independent technical review remains pending, and any claimed deployment benefit must be measured on the target task.

## Related Articles

- [Retrieval-augmented generation](../articles/retrieval-augmented-generation.md) — external evidence for generation.
- [Low-rank adaptation](../articles/low-rank-adaptation.md) — parameter-efficient weight adaptation.
- [AI agents](../articles/ai-agents.md) — tool-using task loops and control boundaries.

## Sources and References

Anthropic. (2024, December 19). *Building effective agents.* https://www.anthropic.com/research/building-effective-agents

Autio, C., Schwartz, R., Dunietz, J., Jain, S., Stanley, M., Tabassi, E., Hall, P., & Roberts, K. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.AI.600-1

Dettmers, T., Pagnoni, A., Holtzman, A., & Zettlemoyer, L. (2023). *QLoRA: Efficient finetuning of quantized LLMs.* Advances in Neural Information Processing Systems, 36. https://arxiv.org/abs/2305.14314

Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., Wang, L., & Chen, W. (2022). *LoRA: Low-rank adaptation of large language models.* International Conference on Learning Representations. https://arxiv.org/abs/2106.09685

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). *Retrieval-augmented generation for knowledge-intensive NLP tasks.* Advances in Neural Information Processing Systems, 33. https://arxiv.org/abs/2005.11401

## About the Author

Wiki of Ohara Editorial prepared this researched draft from the cited primary papers and official guidance. No individual author, credential, or independent reviewer is asserted. Independent technical review remains pending.
