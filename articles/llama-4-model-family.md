# Llama 4 Scout and Maverick Bring Sparse Multimodal Models to Deployment Decisions

*Meta's Llama 4 releases differ in expert count, total weights, context claims, and serving cost; a family label alone cannot establish deployment fit.*

**By Wiki of Ohara Editorial · Published 2026-12-06T00:15:11-08:00**

![Two Llama 4 branches diverge from a shared multimodal mixture-of-experts design into different expert and context budgets](../media/diagrams/llama-4-family-feature.svg)

*Figure 1. Scout and Maverick share a family design but have different resource and context envelopes. Credit: Wiki of Ohara Editorial, original diagram. Provenance: synthesized from Meta's Llama 4 announcement and official model cards; proportions are schematic, not measured memory use.*

Llama 4 is Meta's open-weight family of autoregressive, multimodal language models introduced in April 2025. The initial downloadable branches were Scout and Maverick, while Meta described Behemoth as a larger teacher still in training at announcement (Meta, 2025). This entry focuses on those named branches, their documented architecture, and the decisions a practitioner must make before serving or evaluating one.

The headline parameter number needs care. Both released branches activate about 17 billion parameters per token, but Scout has roughly 109 billion total parameters and Maverick roughly 400 billion total parameters in Meta's account (Meta, 2025). Sparse activation reduces computation compared with using every weight on each token; it does not make the full checkpoint fit in the memory required for a dense 17-billion-parameter model.

These models can accept text and visual input, but a model card is a capability description rather than a deployment test. Image preprocessing, runtime support, prompt format, context settings, and the exact checkpoint can change an application's behavior. The comparisons below distinguish publisher claims from checks a local team would have to run; no Llama 4 checkpoint was downloaded or benchmarked for this entry.

## Follow the Release History and Branches

Meta presented Scout and Maverick as its first Llama 4 releases and Behemoth as a teacher model, not a generally downloadable third checkpoint at that point (Meta, 2025). Its announcement describes distillation from Behemoth as part of the development story. That history matters because a family name does not identify which artifact, tokenizer, instruction tuning, or license a deployment uses. Record the repository and immutable revision rather than an informal label such as “Llama 4.”

Scout's official instruct card identifies a 17B-active, 16-expert mixture-of-experts model and lists the Llama 4 license (Meta, n.d.-a). Maverick's instruct card identifies 17B active parameters with 128 experts (Meta, n.d.-b). The larger expert pool is a different capacity and serving proposition, not simply a longer context setting. A community quantization or fine-tune is another derived artifact whose conversion and terms must be checked separately.

Meta advertises a 10-million-token context for Scout and describes Maverick as a general-purpose multimodal model (Meta, 2025). That maximum is a supported configuration claim, not evidence that every position in a ten-million-token document will be retrieved accurately or cheaply. Context claims should be read alongside runtime limits, cache growth, latency, and task-specific long-context tests. A short prompt can be evaluated on smaller hardware than a saturated maximum-context workload.

## Understand Sparse Routing and Multimodal Input

A mixture-of-experts layer routes a token through selected expert components rather than applying every expert to that token. The router and shared model components still need consistent execution, while the checkpoint must make the expert weights available to the serving system. Consequently, active parameters approximate some per-token work; total parameters and implementation details drive storage, memory placement, and transfer costs. A vendor benchmark cannot replace a memory measurement under your intended batch and context size.

Meta describes early fusion of text and vision tokens in a shared backbone and a separately trained vision encoder (Meta, 2025). This makes image handling part of the model system rather than a promise that a text-only runtime can accept an image. The preprocessing path determines what resolution, crops, and image order the model actually sees. For a security screenshot or chart, test small text, cropped legends, and contradictory visual and textual cues.

The model cards are also deployment boundaries. Their named repositories, license identifiers, and stated model behavior provide a starting inventory, but do not establish an organization's allowed commercial use or downstream safety (Meta, n.d.-a, n.d.-b). Check the license agreement for the actual artifact and record any host platform restrictions. A fork may change weights or package files while retaining a similar public name, so hash and provenance matter.

![Comparison matrix shows Scout and Maverick active weights, total weights, expert counts, and the distinction between context claim and tested task](../media/diagrams/llama-4-family-variants.svg)

*Figure 2. Published specifications have different meanings for inference planning. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Meta (2025) and the official Scout and Maverick cards; the figure does not claim measured throughput.*

## Match Strengths to Measurable Workloads

Scout is a plausible candidate when the task benefits from a large advertised context or a smaller total checkpoint than Maverick. A legal or incident archive workflow, for example, might shortlist it for long-document question answering. The meaningful test is whether it cites the right passage under the actual prompt, retrieval method, and document length. Measure answer support and omissions at multiple document positions instead of using a single demonstration at the context ceiling.

Maverick is positioned by Meta as the stronger general-purpose multimodal branch, with a larger total expert pool and publisher-reported results on coding, reasoning, and image tasks (Meta, 2025). These reported comparisons are useful for shortlisting, not a guarantee of superiority on private workloads. Evaluate the exact instruct checkpoint using held-out examples, a fixed prompt, and consistent scoring against alternatives. Include latency, memory, failed outputs, and human correction effort, not only answer quality.

An agent using either branch adds a separate risk. A model may produce an apparently sensible tool call to the wrong repository, file, or recipient. The host must validate action type, target resource, arguments, and authority before a side effect, regardless of model score. Use the same permission boundary for Scout, Maverick, and a fine-tuned fork; a model change is not an authorization change.

## Account for Limits, License, and Failure Modes

Meta's context and benchmark numbers are publisher claims under stated evaluations, and they may not transfer to a local runtime or data distribution (Meta, 2025). Long context can amplify a retrieval problem: relevant evidence may be present yet overlooked, contradicted, or overwhelmed by unrelated text. A team should compare full-context prompting with retrieval plus a shorter prompt on the same labeled questions. Include a no-answer case so apparent fluency does not hide unsupported claims.

The 109B and 400B total-weight figures also rule out naive sizing from the 17B active figure alone. Quantization changes weight storage but can change quality and may not solve cache, communication, or multimodal preprocessing costs. Measure peak memory and throughput under concurrent requests, then repeat with the chosen context limit. A successful single-user load does not establish production capacity or reliability.

The Llama 4 license is a custom license, not an unrestricted public-domain grant (Meta, n.d.-a, n.d.-b). Check redistribution, attribution, and other applicable conditions before packaging a model or fork. Model cards can change, and the latest repository may differ from the revision evaluated here. Keep an artifact manifest with source URL, revision, license file, conversion path, and evaluator notes so later reviewers can reproduce what was actually selected.

![Deployment gate separates artifact provenance, runtime capacity, task quality, and independent action authorization](../media/diagrams/llama-4-family-gates.svg)

*Figure 3. Four independent gates govern a Llama 4 deployment decision. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of Meta's model documentation and the wiki's agent security controls; no gate is reported as passed.*

## Build a Reproducible Comparison and Review

Begin with a fixed artifact identifier for each branch and document the serving stack, precision, hardware, context cap, and input modalities. Construct a held-out set that reflects the intended work: ordinary cases, rare edge cases, contradictory inputs, and examples where the correct response is uncertainty. If images are used, preserve the original image and the exact preprocessing configuration. This makes a later model upgrade a comparison rather than a guess.

Score evidence quality separately from task completion. For a document question, record the cited source span and whether it actually supports the claim. For code generation, run tests and inspect the diff; a model's narrative explanation does not verify the patch. For an agent, inspect proposed and executed tool calls and require approval for consequential actions. These tests assess the application around the model as well as the model itself.

Finally, compare the two branches under a budget the organization can operate. Track time to first token, complete response latency, throughput under concurrency, peak memory, and human review time. No such measurements were performed for this article; these are proposed checks. A team may reasonably choose Scout, Maverick, a smaller model, or no model at all depending on accuracy, cost, licensing, and control requirements.

## What's Next?

Select one narrow use case and obtain the official Scout or Maverick instruct artifact with its license and revision recorded. Run a small, held-out evaluation before tuning prompts or converting weights, and preserve failures as carefully as successes. If the application handles sensitive data, add provenance checks and access controls around both prompts and generated actions.

Revisit the comparison whenever Meta changes a card, the serving runtime changes, or a fork enters the pipeline. Keep the measured deployment profile tied to the exact artifact. An independent reviewer should check the technical claims and visual interpretation before this entry is treated as technically reviewed.

## Related Articles

- [Model evaluation practice](model-evaluation-practice.md) — build task-specific, reproducible comparisons.
- [Model quantization](model-quantization.md) — examine precision and memory tradeoffs.
- [Agent permission boundaries](agent-permission-boundaries.md) — constrain model-directed actions.

## Sources and References

Meta. (2025, April 5). *The Llama 4 herd: The beginning of a new era of natively multimodal AI innovation*. https://ai.meta.com/blog/llama-4-multimodal-intelligence/

Meta. (n.d.-a). *Llama-4-Scout-17B-16E-Instruct* [Model card]. Hugging Face. https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E-Instruct

Meta. (n.d.-b). *Llama-4-Maverick-17B-128E-Instruct* [Model card]. Hugging Face. https://huggingface.co/meta-llama/Llama-4-Maverick-17B-128E-Instruct

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
