# Low-rank adaptation

> **Last updated:** 2026-11-29 08:34 UTC

> **Status:** Researched draft; independent review pending. **Source check:** 2026-11-28. **Scope:** Parameter-efficient adaptation of pretrained neural networks.

**Low-rank adaptation** (LoRA) changes a pretrained model by training small matrices that represent an update to selected weight matrices while the original weights remain frozen. Hu et al. (2021) introduced the method as an alternative to storing a full copy of model weights for each task. LoRA reduces trainable parameter count and optimizer state. It does not eliminate the need to load the underlying model during training or inference.

## Mechanism

For a frozen weight matrix `W₀ ∈ R^(d×k)`, a full fine-tune learns an unconstrained update `ΔW` of the same size. LoRA parameterizes the update as `BA`, where `B ∈ R^(d×r)` and `A ∈ R^(r×k)` and the rank `r` is much smaller than `min(d,k)`. The adapted layer computes `h = W₀x + (α/r)BAx`, with scaling convention depending on the implementation. The additional trainable parameter count is `r(d+k)` instead of `dk` for that matrix (Hu et al., 2021).

```mermaid
flowchart LR
  X[Layer input x] --> W[Frozen W0]
  X --> A[Trainable A: down projection]
  A --> B[Trainable B: up projection]
  W --> S[Sum]
  B --> S
  S --> Y[Layer output]
```

*Figure 1. Original LoRA layer schematic. Scaling and bias terms are omitted from the figure.*

The chosen target matrices matter. Adapting query and value projections differs from adapting every linear layer. Rank, scaling, dropout, data quality, training objective, and task difficulty all influence results. A small rank is a capacity constraint, not a guarantee of good generalization. The original paper reported comparable or better performance than full fine-tuning in its evaluated settings, with fewer trainable parameters. Those findings should not be generalized to every model and domain without local evaluation.

## Deployment choices

An adapter can be stored separately and combined with a base model at runtime. This can support multiple task-specific variants sharing one base weight set. Some implementations merge the update into the base matrix for inference. A merge changes operational packaging and rollback: the organization should retain the exact base model identity, adapter version, tokenizer, and any merge recipe. An adapter trained against one checkpoint may not work correctly with a different checkpoint even when dimensions match.

LoRA is often discussed alongside quantization. They address different constraints: LoRA reduces the learned update's parameter count; quantization represents weights or activations at lower precision. A training setup can combine them, but each introduces separate numerical and evaluation concerns. See [model quantization](model-quantization.md) and [AI model families](../ai/models.md).

## Evaluation and limits

### Worked parameter count

For a 4,096-by-4,096 weight matrix, a full update contains 16,777,216 trainable values. A rank-16 LoRA update uses two matrices with `16 × 4,096` values each, or 131,072 values, before any biases or other adapted layers. The ratio is about 0.78% for this matrix. That reduction lowers optimizer-state and gradient memory for the adapted parameters, but the frozen 4,096-by-4,096 base matrix still has to participate in the forward pass. A full model may contain many such matrices; the total trainable percentage depends on which modules receive adapters.

### Data and rollback

Suppose a support team adapts a model to follow a house response format. Keep the training examples separate from the final evaluation set and include cases where the correct response is to decline or ask for missing evidence. Record the exact base checkpoint, adapter artifact hash, rank, scaling, target modules, data revision, and template. If the adapter is merged into the base weights for inference, retain an unmerged copy and a known-good base so the team can roll back. Evaluate both task formatting and unrelated general tasks; an apparent gain on the narrow training distribution can accompany a loss elsewhere.

Compare adapted and base models on held-out task data, general capabilities that must remain intact, and security cases relevant to deployment. Report dataset construction, leakage checks, number of runs, parameter budget, rank, target modules, optimizer, compute, and evaluation criteria. A lower training loss alone is insufficient evidence of a useful adapter. For sensitive data, treat the adapter as a model artifact that may encode information about training examples; access control and distribution policy should be explicit.

The low-rank assumption is an empirical design choice. If the task requires a weight change poorly captured by the selected rank or modules, a LoRA configuration may underperform. Conversely, full fine-tuning can be unnecessarily expensive when a compact update suffices. The choice requires a measured comparison for the intended workload.

### Adapter compatibility

An adapter depends on the exact module names and tensor shapes of its base checkpoint. A loader may reject an incompatible base, but a technically loadable adapter can still perform badly if the base weights or tokenizer differ from training. Before deployment, run a known prompt against the base, adapter, and merged form, then compare outputs under the same decoding settings. Record whether the adapter can be disabled per request and how the service isolates multiple tenants using different adapters. The base model's license still applies to a derivative deployment.

## References

Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., Wang, L., & Chen, W. (2021). *LoRA: Low-rank adaptation of large language models* [Preprint]. arXiv. https://arxiv.org/abs/2106.09685

## Verification record

The method definition and paper metadata were checked against the authors' preprint. Parameter counts follow directly from the stated matrix dimensions. The diagram is original. No adaptation experiment was run; independent review remains pending.
