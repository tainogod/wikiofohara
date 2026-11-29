# Model quantization

> **Last updated:** 2026-11-29 08:34 UTC

> **Status:** Researched draft; independent review pending. **Source check:** 2026-11-28. **Scope:** Numerical precision reduction for model storage and inference.

**Quantization** maps numerical values used by a model to a smaller set of representable values. In large language models, it often reduces weight storage from a higher-precision floating-point representation to fewer bits per weight. This can reduce memory footprint and sometimes improve inference throughput, but results depend on the quantization method, kernels, hardware, and workload. Frantar et al. (2023) presented GPTQ as a post-training method for quantizing transformer weights using approximate second-order information.

## Representation and error

A simple affine quantizer maps a real value `x` to an integer `q = clamp(round(x/s) + z, qmin, qmax)`, where `s` is scale and `z` is zero point. Approximate reconstruction is `x̂ = s(q − z)`. The difference `x − x̂` is quantization error. The scale can be chosen for an entire tensor or for smaller groups. Smaller groups preserve local numerical range better but need more metadata and may complicate kernels.

```mermaid
flowchart LR
  A[Trained higher-precision weights] --> B[Calibration or error estimation]
  B --> C[Quantized values plus scales]
  C --> D[Compatible inference kernel]
  D --> E[Quality and latency evaluation]
```

*Figure 1. Original post-training quantization workflow. Specific methods differ in how they estimate and compensate for error.*

Post-training quantization modifies an already trained checkpoint. Quantization-aware training exposes the training process to approximated low-precision effects so the model can adapt. Weight-only quantization and weight-plus-activation quantization affect different parts of the execution path. A nominal “4-bit model” may still contain higher-precision embeddings, normalization layers, scales, activations, and key/value cache. Memory savings therefore cannot be inferred by multiplying total file size by `4/16` without examining the format.

GPTQ processes weights to reduce the effect of quantization error on layer outputs under its calibration assumptions. The authors reported quantizing very large models to three or four bits per weight with small degradation in their evaluated settings and speedups on particular GPUs (Frantar et al., 2023). Those results are method and hardware specific. A deployment should measure its own quality and end-to-end latency, including tokenization, prefill, decoding, batching, and memory pressure.

## Failure and evaluation

### Worked capacity estimate

Suppose a checkpoint has 20 billion parameters and all weights are stored at 16 bits. A naive weight-only estimate is 40 billion bytes, or about 37.3 GiB. Four bits per weight would suggest 10 billion bytes, or about 9.3 GiB, before scales, zero points, unquantized tensors, cache, and runtime buffers. This is an illustration of arithmetic, not a promise that an actual 20B model will fit in 10 GiB. The exact file format and architecture determine the real memory footprint. The [gpt-oss](gpt-oss-model-family.md) card, for example, reports a 12.8 GiB checkpoint for its nominal 20B member, reflecting a specific mixed-format release rather than the naive four-bit estimate.

### Deployment comparison

Prepare a held-out set with the application's normal questions and difficult cases. Run the original checkpoint and each quantized candidate through the same serving runtime and prompt template. Measure exact-answer accuracy, unsupported claims, tool-call correctness, time to first token, output throughput, and peak memory at intended concurrency. If a four-bit build gives lower latency but changes an access-control decision in an agent workflow, the aggregate speed gain does not justify deployment. Keep the model revision and quantization recipe in the release record so a reported failure can be reproduced.

Some tasks and layers are more sensitive to precision reduction than aggregate benchmark scores reveal. Evaluate rare tokens, long contexts, numerical reasoning, code, multilingual inputs, and safety behaviors when those matter to the product. Record the base checkpoint, quantizer version, calibration set, bit width, group size, kernel, hardware, and exact benchmark. Compare against an unquantized baseline with the same prompts and decoding configuration.

Quantization can make a model fit on a device while leaving no room for the context cache or concurrent requests. Conversely, low precision is not automatically faster if the device lacks efficient kernels or repeatedly dequantizes values. Test peak memory under the maximum intended context and concurrency, not only on a short single-request example. Related subjects include [transformer architecture](transformer-architecture.md), [low-rank adaptation](low-rank-adaptation.md), and [AI infrastructure](../infrastructure/ai-systems.md).

### Numerical sensitivity

Quantization error is not distributed uniformly across a network. A small error in a layer that influences a decisive token can matter more than a larger average error elsewhere. Calibration examples should resemble the intended workload, including long contexts and specialized vocabulary. Compare the same base model under multiple bit widths before declaring a format acceptable. A file-size reduction is a storage result; a quality result requires task evaluation, and a speed result requires a runtime measurement on the target device.

### Conversion and artifact integrity

A quantized artifact should have a traceable origin. Record the source checkpoint revision, converter and version, quantization method, calibration data category, output format, and hash. Validate that the converted model still uses the intended tokenizer and chat template. A filename such as `model-q4` is insufficient: several four-bit methods can use different group sizes, outlier handling, and kernels. When sharing an artifact, publish its license and conversion recipe where permitted. A later benchmark should name that artifact exactly, because the original full-precision model's score does not establish the converted model's score.

## References

Frantar, E., Ashkboos, S., Hoefler, T., & Alistarh, D. (2023). *GPTQ: Accurate post-training quantization for generative pre-trained transformers*. International Conference on Learning Representations. https://arxiv.org/abs/2210.17323

## Verification record

Paper title, authors, method description, and publication venue were checked against the primary preprint page. The equations and diagram describe a general quantization workflow and are original synthesis. No hardware benchmark was reproduced. Independent review remains pending.
