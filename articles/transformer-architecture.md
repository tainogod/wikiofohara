# Transformer architecture

> **Last updated:** 2026-11-29 08:34 UTC

> **Status:** Researched draft; independent review pending. **Source check:** 2026-11-28. **Scope:** Sequence models and the original encoder–decoder Transformer.

A **Transformer** is a neural network architecture that processes a sequence through attention and position-aware representations. Vaswani et al. (2017) introduced it for machine translation, replacing the recurrent computation common in earlier encoder–decoder systems. The name now describes a family of architectures, including encoder-only and decoder-only variants. A Transformer is an architecture, while a large language model is a trained system that may use that architecture.

## Architecture and data flow

The original design has an encoder and a decoder. The encoder maps input token representations to contextual states. The decoder generates output tokens while attending both to its earlier output positions and to the encoder states. Each layer combines multi-head attention, a position-wise feed-forward network, residual connections, and normalization. Input embeddings receive positional information because attention alone has no inherent sequence order (Vaswani et al., 2017).

```mermaid
flowchart LR
  A[Input tokens] --> B[Embeddings plus position]
  B --> C[Encoder self-attention]
  C --> D[Encoder states]
  E[Earlier output tokens] --> F[Masked decoder self-attention]
  F --> G[Cross-attention]
  D --> G
  G --> H[Next-token distribution]
```

*Figure 1. Original schematic of the encoder–decoder data path. Each labeled block stands for repeated layers and omits feed-forward and normalization operations for legibility.*

An attention head forms queries, keys, and values through learned linear projections of its inputs. For a query matrix Q, key matrix K, value matrix V, and key width dₖ, scaled dot-product attention is `softmax(QKᵀ / √dₖ)V`. The dot products measure compatibility, the scale moderates large logits, softmax produces weights, and the weighted sum mixes value vectors. Multiple heads learn distinct projections; their outputs are concatenated and projected again. These mathematical operations explain how one token representation can incorporate information from other positions, but an attention weight is not, by itself, a validated explanation of a model's decision.

The decoder's causal mask prevents a position from attending to future output tokens during training. Cross-attention is different: decoder queries attend to encoder keys and values. An encoder-only model can build bidirectional representations for classification or extraction. A decoder-only model can predict a continuation conditioned on preceding tokens. BERT is an example of an encoder-based pretraining approach (Devlin et al., 2019); the original Transformer paper itself evaluated an encoder–decoder translation system.

## Why it mattered

Self-attention lets positions within a training sequence interact without a recurrent dependency chain across time steps. This supports parallel computation during training. It does not make all costs disappear: full attention constructs relationships among pairs of sequence positions, so time and attention-state memory grow approximately quadratically with sequence length for a conventional implementation. Autoregressive generation still emits tokens sequentially because each next token depends on the prefix. Runtime depends on architecture, sequence length, hardware, batching, and kernel implementation, so an architecture label alone does not predict latency.

Vaswani et al. (2017) reported translation results on specified WMT 2014 tasks. Those measurements demonstrate the architecture under the paper's training setup; they do not establish a universal advantage for every task, language, or deployment. Model quality also depends on training data, objective, optimization, evaluation, and adaptation.

## Engineering and security implications

Tokenization sets the input units and affects sequence length. Positional design affects how order is represented. Attention masks must match the task; a missing causal mask during training can leak future tokens into predictions. Production systems must account for model weights, attention-state memory, key/value caches, and maximum supported context. A long advertised context is useful only if the model performs reliably across it.

For security, the Transformer does not inherently distinguish trusted instructions from untrusted retrieved text. Application boundaries and permissions remain outside the attention mechanism. See [prompt injection](prompt-injection.md), [retrieval-augmented generation](retrieval-augmented-generation.md), and [AI infrastructure](../infrastructure/ai-systems.md).

### From architecture to capacity

Consider a decoder model serving two simultaneous requests. Each request has its own sequence of key and value states for prior tokens, even though the model weights are shared. A larger context or more users can therefore raise memory demand without changing the checkpoint size. Attention variants, grouped-query mechanisms, and cache precision affect this cost. A claim that a checkpoint “fits” on a device should be tested at the intended context length and concurrency. See [context windows](context-windows.md) and [inference performance](inference-performance.md).

Architecture also affects how a model is adapted or served. A low-rank adapter targets particular matrices, so the mapping of attention and feed-forward layers matters. A quantization format needs compatible kernels. A mixture-of-experts model has total and active parameter counts that describe different constraints. These engineering distinctions are more useful than treating parameter count as a universal measure of intelligence. The original transformer paper introduced attention-based sequence modeling; later model families make different design choices and require their own model cards for precise specifications.

Devlin, J., Chang, M.-W., Lee, K., & Toutanova, K. (2019). *BERT: Pre-training of deep bidirectional transformers for language understanding*. Proceedings of NAACL-HLT 2019. https://doi.org/10.48550/arXiv.1810.04805

### Reading an architecture claim

A model card may state parameter count, attention style, context length, and active expert count. Each answers a different question. Parameter count approximates storage for a given precision; context length bounds a sequence; attention design affects computation; active expert count describes part of the work per token. None alone predicts answer quality. Compare architectures only after specifying training data, post-training, evaluation protocol, and serving configuration. A smaller model with better data or task adaptation can outperform a larger one on a narrow test.

## References

Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., & Polosukhin, I. (2017). *Attention is all you need*. Advances in Neural Information Processing Systems, 30. https://arxiv.org/abs/1706.03762

## Verification record

The source abstracts, bibliographic data, and architecture descriptions were checked against the original papers. The diagram and explanation are original to this wiki. No benchmark was reproduced. Independent technical review remains pending.
