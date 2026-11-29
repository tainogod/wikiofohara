# Advanced AI concepts

> **Last updated:** 2026-11-29 08:23 UTC

## Optimization and adaptation

**Fine-tuning** changes model weights using additional training. **Prompting** changes instructions or examples at inference. **RAG** supplies external context. Choose based on the problem: behavior, knowledge freshness, privacy, and maintenance cost differ.

**Quantization** represents weights or activations with fewer bits, often reducing memory and compute. Measure quality after conversion. **Distillation** trains a smaller model to imitate a larger one on selected behavior; it can lose capabilities outside that target.

## Reasoning and uncertainty

Longer generated reasoning does not guarantee correctness. Verify answers with external evidence, deterministic checks, or domain experts when needed. Calibration asks whether stated confidence matches observed correctness; it must be measured for the specific task.

## Multimodal and autonomous systems

Image, audio, and video inputs introduce modality-specific errors and data rights questions. Tool-using systems add state, side effects, and permission boundaries. Evaluate sequences of actions, not only individual responses.

## Open questions

Robust generalization, interpretability, reliable uncertainty estimates, data provenance, and safe autonomy remain active research areas. Avoid treating one benchmark or demonstration as a settled answer.

[← Index](../README.md) · [Research methods →](../science/research-methods.md)
