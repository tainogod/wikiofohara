# Training Data Poisoning Turns Untrusted Examples Into Persistent Model Behavior

*Trace how altered sources enter training or adaptation, distinguish dataset inclusion from measured model effects, and build defensible lineage and evaluation controls.*

**By Wiki of Ohara Editorial · Published 2026-11-29T05:36:16-08:00**

![Untrusted source content moves through collection, dataset preparation, training, and evaluation with provenance checks at each boundary](../media/diagrams/training-data-poisoning-feature.svg)

*Figure 1. Poisoning requires a path from controlled source material to learned behavior. Credit: Wiki of Ohara Editorial, original diagram. Provenance: conceptual synthesis of Vassilev et al. (2025) and Carlini et al. (2023); no model effect is asserted.*

Training data poisoning is an attempt to alter a model's learned behavior by manipulating examples or labels used in pretraining, fine-tuning, or other adaptation. An attacker might control a public page, a contributed dataset row, an annotation, or an internal training file. The intended effect may be a targeted wrong answer, a trigger-dependent response, or degraded performance. The risk differs from prompt injection, which tries to redirect behavior through material processed at use time rather than through a changed training set (Vassilev et al., 2025).

For a defender, finding suspicious content is only the first part of the investigation. A web page may have been changed without entering the dataset; a poisoned row may enter the dataset without meaningfully changing the trained model. A measured behavioral difference may also arise from ordinary training variance rather than the suspect examples. NIST's adversarial machine learning taxonomy distinguishes attack lifecycle, attacker capability, objective, and observed effect (Vassilev et al., 2025).

This article follows the source-to-model chain, explains a published research demonstration without treating it as a production compromise, and outlines a fictional fine-tuning investigation. It focuses on data integrity and lineage, not on instructions for preparing a malicious payload. The cited primary research and guidance were checked; no dataset, checkpoint, or training run was examined for this revision.

## Locate Control Points Along the Data Pipeline

A training pipeline can crawl or import sources, take snapshots, filter and deduplicate records, assign labels, split evaluation data, and mix the resulting examples for training. Each transition can lose information about who supplied an item or which version was reviewed. A contributor may change one document while a later job fetches a newer copy. A useful defense records source identity, retrieval time, content digest, transformation version, and review decision for each accepted sample or batch.

The attacker's control can be narrow or broad. A public-web author may edit only a small page, while a compromised dataset account may change many rows or labels. An insider with pipeline access may alter selection or filtering rules without editing raw content. NIST's taxonomy separates capabilities and goals because the same training outcome could arise through different entry points (Vassilev et al., 2025). A threat model should specify the actual boundary the attacker could cross.

Some failures occur before the optimizer sees an example. A label can be wrong, an annotation guideline can systematically misclassify cases, or a filter can preferentially retain attacker-controlled material. The resulting model behavior depends on dataset size, mixture, repetitions, training objective, and evaluation. There is no universal fraction of poisoned examples that guarantees either success or safety. Document the actual data and model versions before comparing outcomes.

## Separate Source Compromise, Inclusion, and Model Effect

Carlini and colleagues studied ways mutable web content and time-limited edits could be used to introduce malicious examples into web-scale datasets (Carlini et al., 2023). Their paper is a research demonstration and feasibility analysis, not proof that a named production model was compromised by those methods. Its practical lesson is that a source reviewed at one time can differ from what a later consumer downloads. Snapshot identity and provenance matter across that gap.

An investigation should distinguish three evidentiary claims. Source compromise means an attacker changed a candidate input; dataset inclusion means a particular version of that input survived collection and preparation; model effect means a controlled comparison found a behavior plausibly attributable to it. Each stage needs separate records. Calling a source edit a successful model attack skips the most important causal checks.

Dataset inclusion alone may still be ambiguous. The row might be in a training manifest but receive negligible weight, be filtered during tokenization, or appear only in a validation split. Compare immutable snapshots, processing logs, sample IDs, labels, and training-run manifests. Preserve a known-good checkpoint or baseline run if available, but do not claim causation from a single different answer. Repeat evaluation with documented seeds and sampling settings where the training setup allows it.

![Evidence ladder separates altered source, accepted dataset item, and controlled behavioral comparison](../media/diagrams/training-data-poisoning-evidence.svg)

*Figure 2. Stronger impact claims require evidence from later stages of the pipeline. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial interpretation of NIST’s attack taxonomy and Carlini et al.’s research; no observed attack is shown.*

## Examine a Fictional Support-Model Fine-Tune

Imagine a fictional team fine-tuning an internal support model on a shared repository of troubleshooting notes. A contributor changes several examples so a particular error message is repeatedly paired with the wrong diagnosis. The team notices an unexpected response in a held-out evaluation. This scenario is hypothetical; it does not describe an actual compromised model or include the altered examples.

The team first checks whether the suspect file revision entered the accepted dataset. It compares source commit, snapshot digest, annotation history, filtering output, and training-run manifest. Then it examines whether the examples appeared in training or only in evaluation. If they were included, the team compares behavior on the target error and neighboring errors against a documented baseline and multiple controlled runs where practical.

A response change is a lead, not automatic proof of poisoning. The team must consider ordinary model variance, other changed data, altered hyperparameters, and evaluation leakage. It records which hypotheses were ruled out and which remain open. If a malicious contribution is confirmed, remediation may require removing the samples, rebuilding affected datasets, retraining or restoring a trusted checkpoint, and reviewing outputs produced by the affected model.

## Build Lineage and Evaluate Defenses Without Overclaiming

Version source lists, accepted data, transformations, labels, and training configurations. Use immutable snapshots and content digests to identify what each run consumed. Review high-impact or unusual contributions, especially repeated examples associated with a rare trigger or sensitive task. OWASP's data and model poisoning guidance recommends tracking data origins and transformations, but no lineage system can guarantee that a dataset is free from malicious content (OWASP GenAI Security Project, 2025).

Automated anomaly filters can help prioritize inspection yet may miss subtle samples or discard legitimate rare cases. A stable URL, trusted file format, or valid license does not establish that a label is true. Human review also has limits when millions of examples are involved. A practical program combines source controls, sampling, anomaly checks, and targeted behavioral evaluations, then records what each control actually covered.

Evaluation needs a threat-informed target. A broad accuracy score may barely change even if one rare, consequential response is affected. Use held-out cases for the suspected objective and nearby benign tasks, and examine false alarms from the test itself. A clean result on one checkpoint or prompt set does not rule out effects under another model scale, training recipe, or trigger. Report uncertainty and distinguish a failed detection from proof of absence.

![Defensive workflow pairs immutable lineage, contribution review, targeted evaluation, and controlled recovery](../media/diagrams/training-data-poisoning-controls.svg)

*Figure 3. Controls support investigation and recovery at different pipeline stages. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original defensive synthesis of NIST (2025) and OWASP (2025); no effectiveness measurement is implied.*

## Respond and Preserve the Evidence Trail

If poisoning is suspected, preserve the relevant source revisions, dataset snapshots, training manifests, checkpoints, and evaluation inputs before changing the pipeline. Identify the affected run and any descendants that reused its data or checkpoint. Limit further distribution while the team investigates, but avoid declaring all outputs compromised from a source change alone. Assign an owner to each open causal question.

A corrective run should be reproducible enough to compare with the affected one. Record removed or relabeled samples, unchanged inputs, training configuration, and held-out evaluation results. If a trusted checkpoint is restored, document why it predates the suspected inclusion. Recheck downstream applications that used the model, especially those with high-impact actions or sensitive answers. The response must be grounded in actual evidence rather than a presumed universal recovery procedure.

Use the [AI training pipeline](ai-training-pipeline.md) article to inspect where sources and transformations enter, and [AI threat modeling](ai-threat-modeling.md) to define attacker control. [Prompt injection](prompt-injection.md) addresses a different time-of-use manipulation that may coexist with poisoning in an AI application. Keep the two mechanisms distinct when writing an incident report or mitigation plan. A clear boundary helps teams avoid confusing a malicious retrieved instruction with a changed trained model.

## What's Next?

Choose one dataset used for adaptation and trace a sample from source revision to accepted training manifest. Confirm that content digests, labels, transformation versions, and reviewers or review status can be recovered. Mark any step where the team cannot establish which bytes the model consumed.

Design a benign canary in a staging pipeline to test that lineage and a held-out evaluation to detect a defined behavior change. Record the actual runs and results before claiming the controls work. This article was checked against primary sources and repository validation, but no dataset, training run, behavioral effect, or independent technical review was completed.

## Related Articles

- [AI training pipeline](ai-training-pipeline.md) — collection and transformation stages.
- [AI threat modeling](ai-threat-modeling.md) — defining attacker capability and objectives.
- [Prompt injection](prompt-injection.md) — lower-trust instructions encountered at use time.

## Sources and References

Carlini, N., Jagielski, M., Choquette-Choo, C. A., Paleka, D., Pearce, W., Anderson, H., Terzis, A., Thomas, K., & Tramèr, F. (2023). *Poisoning web-scale training datasets is practical.* arXiv. https://arxiv.org/abs/2302.10149

OWASP GenAI Security Project. (2025). *LLM04:2025 data and model poisoning.* https://genai.owasp.org/llmrisk/llm042025-data-and-model-poisoning/

Vassilev, A., Oprea, A., Fordyce, A., Anderson, H., Davies, X., & Hamin, M. (2025). *Adversarial machine learning: A taxonomy and terminology of attacks and mitigations* (NIST AI 100-2 E2025). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.AI.100-2e2025

## About the Author

Wiki of Ohara Editorial prepared this researched draft from the cited primary research and security guidance. No individual author, professional credential, or independent reviewer is asserted. Independent technical review remains pending.
