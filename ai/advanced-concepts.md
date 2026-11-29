# Advanced AI concepts

> **Last updated:** 2026-11-29 11:08 UTC

## Optimization and adaptation

**Fine-tuning** changes model weights using additional training. **Prompting** changes instructions or examples at inference. **RAG** supplies external context. Choose based on the problem: behavior, knowledge freshness, privacy, and maintenance cost differ.

**Quantization** represents weights or activations with fewer bits, often reducing memory and compute. Measure quality after conversion. **Distillation** trains a smaller model to imitate a larger one on selected behavior; it can lose capabilities outside that target.

## Reasoning and uncertainty

Longer generated reasoning does not guarantee correctness. Verify answers with external evidence, deterministic checks, or domain experts when needed. Calibration asks whether stated confidence matches observed correctness; it must be measured for the specific task.

## Multimodal and autonomous systems

Image, audio, and video inputs introduce modality-specific errors and data rights questions. Tool-using systems add state, side effects, and permission boundaries. Evaluate sequences of actions, not only individual responses.

## Open questions

### Adaptation choices

Consider an assistant that gives the wrong answer about a newly revised manual. Fine-tuning may teach it a snapshot of that manual, but the facts will age as the manual changes. [Retrieval-augmented generation](../articles/retrieval-augmented-generation.md) supplies the current passage at request time and can cite it. If the correct passage is present but the assistant consistently produces the wrong format, a prompt change or [low-rank adapter](../articles/low-rank-adaptation.md) may be appropriate. Diagnose whether the failure is missing evidence, behavior, or an unsuitable base model before choosing a method.

Quantization addresses deployment cost, not knowledge freshness. A four-bit checkpoint can fit on a smaller machine, but the conversion can alter difficult-task behavior. Distillation produces a new student model trained from a teacher's examples or outputs. Its measured gains are bounded by the chosen data and objective; an omitted class of tasks can degrade. Both methods require a held-out evaluation against the original model and target workload.

### Uncertainty and evidence

A model can generate a confident false claim. Sampling the same prompt several times may reveal instability, but agreement among samples from one model is not independent proof. Calibration is a statistical relationship between stated confidence and observed correctness over a defined test distribution. For a factual answer, a more useful control may be requiring a source passage and checking whether the passage supports the claim. For a code change, run tests and inspect the diff. The form of verification should match the work product.

### Multimodal systems

A vision-language model may read text in an image, describe a scene, or answer a chart question. Its input pipeline may resize or crop the image, changing what is visible. An audio model may produce a plausible transcript with missing names or numbers. A video model may see only selected frames. Test the complete preprocessing chain and preserve the source asset when a claim matters. Benchmark scores for one modality do not establish performance on another; the [Gemma 3](../articles/gemma-3-model-family.md) model card separates text and image results.

### Agentic systems

An agent selects actions and observes tool results. It needs a stop rule, budget, and authorization boundary outside the model. A tool result can contain attacker-controlled text; it must remain evidence, not policy. Evaluate complete tasks, including side effects and recovery after a tool error. See [AI agents](../articles/ai-agents.md), [tool calling](../articles/tool-calling.md), and [AI threat modeling](../articles/ai-threat-modeling.md).

## Reproducibility across model changes

An advanced technique should have an explicit baseline. For an adapter, compare the base model and adapted model under identical prompts. For quantization, compare the original and converted checkpoint on the same tasks and hardware. For an agent, compare against a fixed workflow with the same tool permissions. Record the artifact versions and full settings. If a result improves only after changing several components at once, the experiment cannot identify which change caused it. A controlled comparison can be slower to run but yields a decision the team can defend and repeat.

## Decision matrix in practice

If the problem is stale facts, begin with retrieval and a citation test. If the problem is output format, test a prompt and schema before training. If the model lacks a specialized skill despite receiving the right evidence, compare adaptation methods against a baseline. If the model does not fit hardware, test quantization with a quality gate. If the workflow needs external action, introduce one narrowly scoped tool and a policy check. These choices solve different problems; applying all of them at once makes the result hard to attribute and maintain.

## References

Anthropic. (2024, December 19). *Building effective agents*. https://www.anthropic.com/research/building-effective-agents

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://doi.org/10.6028/NIST.AI.600-1

Robust generalization, interpretability, reliable uncertainty estimates, data provenance, and safe autonomy remain active research areas. Avoid treating one benchmark or demonstration as a settled answer.

[← Index](../README.md) · [Research methods →](../science/research-methods.md)
