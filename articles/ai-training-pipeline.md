# Training a language model

> **Last updated:** 2026-11-29 08:34 UTC · **Status:** Researched article · **Subject:** Model development

**Training** adjusts a model's parameters using data and an objective function. For a modern language model, pretraining often optimizes next-token prediction over a large corpus. Later stages may teach instruction following, tool-use patterns, or preferred responses. Each stage changes different properties, and each has separate data, compute, evaluation, and governance requirements. A deployment that only downloads and runs a checkpoint performs inference; it has not trained the model.

## Data pipeline

Collect sources with documented rights and provenance. Parse them, detect corruption, normalize formats, deduplicate, and split data so that evaluation examples do not leak into training. Record source date, license, retention rules, and removal requests. For code, repository licensing and the presence of secrets need attention. For private organizational data, access controls and contractual terms matter before any training job begins. Poisoned or low-quality records can affect output even when the training code is correct (NIST, 2024; OWASP, 2025).

Tokenization turns text into model units. A tokenizer change alters sequence lengths and may require a different embedding layer. The training loop groups token sequences into batches, runs a forward pass, computes loss, calculates gradients through backpropagation, and updates weights with an optimizer. Checkpoints capture weights and enough training state to resume. A reproducible experiment also records data snapshot, preprocessing code, random seeds, hyperparameters, hardware, software versions, and evaluation protocol.

## Pretraining and post-training

Pretraining gives a model general statistical structure and broad capabilities. Supervised fine-tuning uses examples of desired task behavior. Preference-based or reinforcement-learning stages can adjust how a model chooses among plausible answers. OpenAI's gpt-oss model card describes supervised fine-tuning followed by a high-compute reinforcement-learning stage (OpenAI, 2025). The exact training mix is often incompletely disclosed, so a model card should be read for what it actually states rather than filling gaps by inference.

For a small organization, full pretraining is usually a different scale of project from adapting an existing checkpoint. Parameter-efficient methods such as [LoRA](low-rank-adaptation.md) can train a small set of adapter parameters. Retrieval-augmented generation changes the evidence supplied at inference time and may solve a knowledge-update problem without modifying weights. Choose among these by the failure being addressed: missing facts, wrong format, narrow domain behavior, or a fundamentally unsuitable base model.

## Evaluation and safety

### Worked decision: adaptation or retrieval

Imagine a support assistant that answers from a product manual revised every week. Fine-tuning a model on each manual revision would put the facts into weights that are difficult to inspect and remove. A retrieval system can select the latest authorized manual passages at request time and cite them. If the assistant consistently formats answers badly despite having the correct passage, a small supervised dataset or adapter may help. The first problem is evidence freshness; the second is behavior. Measure them separately before paying for a training run.

For an adapter experiment, create a training split and a held-out split by source document or time period, not by randomly dividing near-duplicate sentences. Record the base model hash, adapter rank and target layers, data version, optimizer settings, and every evaluation run. Compare the adapted model with the untouched base and a retrieval-only baseline. Check whether the adapter improved the target format while degrading general reasoning or increasing disclosure risk. Stop if the result cannot be reproduced from the saved configuration.

Use held-out data after each stage, with separate tests for capability and unacceptable behavior. Examine subgroup performance and rare severe errors. Keep a private final test set so repeated tuning does not overfit the evaluation. Before release, test the actual serving checkpoint, including quantization and template, because training metrics do not guarantee deployment behavior. Document known limitations and a rollback route.

### Checkpoints and experiment lineage

A checkpoint is meaningful only with its lineage. Store the exact data snapshot, code revision, tokenizer, model configuration, optimizer state if resumption is needed, and evaluation outputs. A later team should be able to answer which examples entered a training run and which did not. This is important for reproducibility, removal requests, licensing, and investigation of a suspected poisoned record. A checksum proves that a file has not changed since it was recorded; it does not prove that the original content was safe or properly licensed.

Training dashboards should show both optimization and task measures. A declining training loss indicates that the model is fitting its objective on the training data. It does not establish factuality, instruction following, or resistance to prompt injection. A held-out loss can reveal some overfitting, but task-specific tests are still needed. For preference or reinforcement-learning stages, measure whether gains on a reward signal transfer to independent human or task evaluations. Keep failed runs in the experiment log rather than retaining only the best checkpoint.

### Release boundary

Before distributing weights or an adapter, document intended use, excluded uses, training data categories, evaluation conditions, known failure modes, and license. Test the exact artifact that will be served. A post-training conversion or quantization can change behavior. Treat the artifact and tokenizer as a pair, and preserve a rollback copy. See [model quantization](model-quantization.md) and [self-hosted AI](self-hosted-ai.md).

## References

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://doi.org/10.6028/NIST.AI.600-1

OpenAI. (2025). *gpt-oss-120b & gpt-oss-20b model card*. https://deploymentsafety.openai.com/gpt-oss/architecture

OWASP GenAI Security Project. (2025). *LLM04: Data and model poisoning*. https://genai.owasp.org/llmrisk/llm042025-data-and-model-poisoning/

## See also

[LoRA](low-rank-adaptation.md) · [Model evaluation](model-evaluation-practice.md) · [RAG](retrieval-augmented-generation.md)
