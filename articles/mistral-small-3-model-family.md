# Mistral Small 3 Branches Change Vision and Context Without Changing Model Size

*The 24 billion parameter family spans text and vision releases; versioned cards, artifact provenance, and measured workload behavior determine deployment fit.*

**By Wiki of Ohara Editorial · Published 2026-12-06T12:16:00-08:00**

![A timeline connects Mistral Small 3.0, 3.1, and 3.2 while distinguishing text capability, vision, and context length](../media/diagrams/mistral-small-3-feature.svg)

*Figure 1. The published branches add capabilities while retaining a 24B family identity. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Mistral release notes and model documentation; dates and limits are publisher statements, not measurements.*

Mistral Small 3 names a family of 24-billion-parameter dense language models, not one immutable checkpoint. Mistral released 3.0 in January 2025, 3.1 in March, and 3.2 in June, with distinct API identifiers and downloadable artifacts (Mistral AI, 2025a, 2025b, 2025c). This entry covers those branches and the practical consequences of choosing among them. It does not treat every later model named “Small” as a continuation of the same checkpoint.

The versions differ more than their suffixes suggest. The initial 3.0 release is described as a low-latency text model with a 32K context window; 3.1 added image understanding and a published 128K context; 3.2 updated the multimodal branch (Mistral AI, 2025a, 2025b, 2025c). A team that writes only “Mistral Small 3” in a system inventory loses the information needed to reproduce prompts, compare outputs, or reconstruct a security incident. API aliases and community conversions add another level of uncertainty.

The 24B count describes model weights, not the full memory footprint or a guarantee of response quality. Runtime, weight precision, KV cache, image preprocessing, batching, and serving implementation all influence cost and behavior. The specifications below are checked against Mistral's published material; no checkpoint was downloaded or benchmarked for this article. The deployment examples are proposed tests, not observed results.

## Trace the Releases and Artifacts

Mistral announced Small 3.0 on January 30, 2025 as a 24B open model intended for low latency, with a 32K context window (Mistral AI, 2025a). The publisher presented both pretrained and instruction-oriented uses, and identified Apache 2.0 for the open weights. That is a meaningful license starting point, but a practitioner still needs the license file attached to the exact artifact. Hosted API terms and a community quantization have separate operational and licensing questions.

Small 3.1 followed on March 17, 2025. Mistral described image understanding and a 128K context as additions to the Small 3 architecture, while retaining the 24B footprint (Mistral AI, 2025b). The update creates a real branch distinction: an application that accepts screenshots or diagrams cannot infer equivalent capability from the original text release. Nor does the advertised context length prove accurate recall at every position in a long file.

Small 3.2 was released June 20, 2025 as a multimodal, multilingual 24B update with a published 128K context and Apache 2.0 open weights (Mistral AI, 2025c). Mistral later made it available through its API under `mistral-small-2506` (Mistral AI, 2025d). The official Hugging Face repository identifies the downloadable instruct checkpoint, but a moving `main` revision is not a reproducible artifact (Mistral AI, n.d.). Pin a repository revision or digest before evaluating or converting it.

## Understand the Architecture and Serving Boundary

The model documentation lists 24B total and 24B active parameters for these Small 3 variants (Mistral AI, 2025e). This is a dense-weight distinction from sparse mixture-of-experts families where active and total counts diverge. Dense does not mean every token has the same serving cost: longer attention history increases cache use, and multimodal inputs add preprocessing and visual tokens. Compare actual runtime memory under the intended batch, context, and precision rather than multiplying a parameter count by a single byte estimate.

For 3.1 and 3.2, image understanding depends on the complete model package and a runtime that supports the documented input format. A text-only conversion can preserve the family name while discarding the image path. The image encoder, tokenizer, chat template, and model revision should be recorded with the weights. If an application analyzes a network diagram or a security screenshot, verify that the same image transforms and prompt roles are used in test and production.

The 128K published context is an input envelope, not an accuracy or throughput score. A long incident archive can fit within that number yet still contain contradictory notes, irrelevant material, or instructions embedded in an attachment. Test evidence retrieval at the beginning, middle, and end, and measure whether the answer cites the correct span. Separately measure first-token latency and peak cache memory as context grows; neither follows from the model card alone.

![A comparison matrix separates the 3.0 text release from 3.1 and 3.2 multimodal releases and their stated context windows](../media/diagrams/mistral-small-3-variants.svg)

*Figure 2. The release label changes the supported input path and stated context envelope. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Mistral's 2025 release notes and model documentation; matrix does not compare benchmark scores.*

## Choose a Branch for a Specific Workload

For text classification, short summarization, or a constrained local assistant, 3.0 remains a coherent candidate if its artifact and runtime meet the task. Its 32K published context may be sufficient for a short ticket or repository file. A team should compare it with 3.1 and 3.2 on the same held-out examples and record error categories, latency, and memory. A later version is not automatically the best fit when hardware, prompt behavior, or licensing workflow changes.

For an application that reads images, compare 3.1 and 3.2 using the exact image types the application receives. Include small labels, cropped figures, diagrams with arrows, and images that contradict accompanying text. Score the evidence the model used, not just whether the final sentence sounds plausible. Mistral reports capabilities and publisher benchmarks, but these are not independent measurements of a private dataset or a particular conversion (Mistral AI, 2025b, 2025c).

An agent that uses Small 3 to call tools requires application controls independent of model choice. Treat tool arguments as proposed actions; validate resource, method, recipient, and authority in code. A model can answer a harmless question well while still following malicious text in a retrieved document. Include adversarial documents and denied actions in evaluation, and inspect whether the host rejects unsafe calls before any side effect.

## Examine Limits, Forks, and Failure Modes

Mistral's official branches should be distinguished from third-party fine-tunes, quantizations, and format conversions. A derivative may change weights, tokenizer files, chat template, vision support, or safety behavior while retaining “Small 3” in its title. Record upstream revision, conversion command, quantization format, license, checksum, and any downstream modifications. If that chain is incomplete, mark provenance unknown instead of inheriting upstream claims by name.

Apache 2.0 is permissive, yet a deployment still must comply with its notice and license conditions and review any additional files or service terms. Mistral's model documentation and release notes describe the open weights, while the hosted API is a distinct service (Mistral AI, 2025c, 2025d). A company planning redistribution should inspect the exact package's license files. An inference provider's model identifier does not prove the downloadable artifact is identical to the served version.

The family is not a substitute for retrieval, access control, or a source-grounding design. A 128K prompt can carry more sensitive data and more attacker-controlled text than a short prompt. Context size does not enforce document permissions or provenance. Measure omission, unsupported claims, and unauthorized action attempts as separate outcomes; average quality scores can hide a small number of high-impact failures.

![Four deployment gates show artifact identity, input support, workload evaluation, and action authorization as separate decisions](../media/diagrams/mistral-small-3-gates.svg)

*Figure 3. A family label passes none of the deployment gates by itself. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of Mistral model documentation and the wiki's model evaluation and agent permission articles; gates are proposed checks, not completed tests.*

## Make the Comparison Reproducible

Start a comparison manifest with the full model name, upstream repository and revision, license file, tokenizer and template versions, runtime build, precision, hardware, and context cap. If a hosted API is used, record the exact API identifier and date because a provider can update service behavior. Keep prompts and input files under version control without exposing secrets. This inventory allows a reviewer to explain why two runs differ.

Build a held-out task set that reflects real use: ordinary examples, ambiguous cases, long evidence, images if applicable, and questions where “insufficient information” is correct. Keep a separate set for prompt tuning so the final evaluation is not contaminated. For document answers, require a source span and have a human judge whether it supports the claim. For coding, run the generated change through tests and inspect the diff rather than accepting the model's explanation.

Report results by branch and failure class, with both quality and resource costs. Include the number of examples, scoring rubric, runtime, and uncertainty; avoid turning a handful of hand-picked prompts into a population success rate. No such test was conducted for this article. Its purpose is to make the publisher specifications and the decisions they inform clear enough for a team to run its own comparison.

## What's Next?

Choose the branch whose documented input support matches one narrow use case, then pin the exact artifact before tuning. Run a small but representative evaluation under the target runtime and access controls. Save failures, especially unsupported citations, missed visual details, and unsafe proposed tool actions.

Revisit the manifest when a model card, runtime, API alias, or derivative checkpoint changes. Keep publisher specifications distinct from local measurements in every report. An independent technical review of this article is pending, and the absence of a local benchmark remains an explicit limit.

## Related Articles

- [Llama 4 Scout and Maverick](llama-4-model-family.md) — compare a sparse multimodal model family.
- [Model quantization](model-quantization.md) — understand memory and quality tradeoffs in converted weights.
- [Model evaluation practice](model-evaluation-practice.md) — design task-specific comparison sets.

## Sources and References

Mistral AI. (2025a, January 30). *Mistral Small 3 released*. https://docs.mistral.ai/resources/release-notes/2025-01-30-mistral-small-3-release

Mistral AI. (2025b, March 17). *Mistral Small 3.1 released*. https://docs.mistral.ai/resources/release-notes/2025-03-17-mistral-small-3-1-release

Mistral AI. (2025c, June 20). *Mistral Small 3.2 released*. https://docs.mistral.ai/resources/release-notes/2025-06-20-mistral-small-3-2-release

Mistral AI. (2025d, June 23). *Mistral Small 3.2 available on the API*. https://docs.mistral.ai/resources/release-notes/2025-06-23-mistral-small-3-2-api-available

Mistral AI. (2025e). *Mistral Small 3.2* [Model documentation]. https://docs.mistral.ai/models/model-cards/mistral-small-3-2-25-06

Mistral AI. (n.d.). *Mistral-Small-3.2-24B-Instruct-2506* [Model card]. Hugging Face. https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
