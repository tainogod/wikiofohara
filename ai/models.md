# AI model families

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

**Parameters** are learned weights. A **context window** is the input capacity of a model call. A **token** is a model input or output unit, often smaller than a word. None alone predicts quality.

[← Index](../README.md) · [Evaluation →](evaluation.md)
