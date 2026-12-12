# Direct Preference Optimization Trains Language Models from Chosen and Rejected Answers

*Preference pairs shape a policy relative to a reference model, but data quality, distribution shift, and evaluation determine whether alignment improves.*

**By Wiki of Ohara Editorial · Published 2026-12-12T00:15:49-08:00**

![A prompt and two ranked responses feed a policy update measured against a fixed reference model](../media/diagrams/direct-preference-optimization-feature.svg)

*Figure 1. DPO learns from a preferred and dispreferred response to the same prompt. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Conceptual interpretation of Rafailov et al. (2023); no training run is depicted.*

Direct preference optimization, or DPO, fine-tunes a language model using examples in which one response is preferred over another for the same prompt. It adjusts the trained policy to favor the chosen answer relative to a fixed reference policy. The original method derives a classification-style objective from a preference model and a KL-constrained reinforcement learning formulation (Rafailov et al., 2023).

The attraction is operational: a team can train on preference pairs without first fitting a separate reward model and then running a reinforcement learning loop. That simplification does not remove the need for careful data collection, a reference checkpoint, compute, or evaluation. A model can learn to satisfy the labels in a dataset while becoming less useful on tasks that the dataset did not represent.

This article explains the pair format, the relative log-probability objective, data and evaluation controls, and where DPO differs from conventional RLHF. Examples are illustrative rather than measurements. The original DPO paper and the current Hugging Face TRL trainer documentation were checked on December 12, 2026; no model was trained for this entry.

## Start with a Comparable Preference Pair

A training record contains a prompt, a chosen response, and a rejected response. Both responses must answer the same prompt under the same task context for the comparison to be meaningful. If one answer saw a different system instruction or source document, the label may reflect a context difference rather than a preference for response quality. The original DPO formulation assumes paired comparisons drawn from a preference distribution (Rafailov et al., 2023).

The preference criterion should be explicit. For a security assistant, a rater may prefer the answer that cites a documented mitigation, distinguishes confirmed behavior from inference, and avoids unsupported exploit claims. That is different from preferring a shorter or more confident tone. A dataset with mixed, unexplained criteria gives the optimizer a noisy target and makes later failures hard to diagnose.

Pair provenance matters as much as pair format. Record the prompt source, response-generating model, annotation instructions, rater process, date, and permitted data use. Remove confidential information according to the organization's policy before training. Split evaluation by source and scenario so near-duplicate prompts do not make the model appear better than it is on genuinely new tasks.

## Understand the Policy and Reference Comparison

DPO evaluates how likely the trainable policy is to produce each response and compares those log probabilities with a reference model. The relevant signal is a difference of differences: how much the policy favors the chosen response over the rejected one, relative to how the reference favors them. A scale parameter commonly called beta controls the influence of the reference-relative preference margin. The objective uses a logistic loss on that margin (Rafailov et al., 2023).

The reference model constrains the interpretation of the update. Without it, raising the chosen response's likelihood would not show whether the policy moved too far from the starting behavior. The reference is usually a fixed checkpoint, while the policy weights change during training. Hugging Face TRL exposes a trainable model, an optional reference model, beta, and a preference dataset in its DPO trainer interface (Hugging Face, n.d.).

Imagine a prompt asking how to verify a backup after a restore. The chosen response describes a restore test and checks the application state; the rejected response merely says that a successful backup job is sufficient. DPO can push the policy toward the first response relative to the reference. This does not prove the trained model will follow that preference on unfamiliar recovery questions or that either answer is factually correct.

![The policy margin is compared with a reference margin for chosen and rejected responses](../media/diagrams/direct-preference-optimization-mechanism.svg)

*Figure 2. The loss depends on a reference-relative margin, not a standalone quality score. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Original explanatory diagram based on the DPO objective in Rafailov et al. (2023); no numeric training result is shown.*

## Distinguish DPO from Reward-Model RLHF

In a common RLHF pipeline, preference data first train an explicit reward model, and a policy is optimized against that learned reward under a constraint on drift. DPO substitutes a direct optimization of the policy on paired examples under assumptions linking preferences and an optimal policy. The original paper presents this as a simpler alternative, not as proof that a reward model is useless in every training design (Rafailov et al., 2023).

DPO is often described as offline because its standard form uses an existing collection of labeled comparisons rather than repeatedly sampling new responses during the optimization loop. That reduces one source of complexity but introduces dependence on the coverage of the static dataset. A policy may move into regions where the collected comparisons offer little guidance. Online variants exist, but they change the data and evaluation story and should not be collapsed into the original method.

Compute and memory requirements remain material. Training still needs forward passes for chosen and rejected responses and access to reference log probabilities, whether computed live or precomputed. Long responses, large batches, and model size can dominate resource use. A claimed cost advantage must specify the compared RLHF setup, hardware, data volume, and quality target rather than treating “no explicit reward model” as “free.”

## Audit Labels, Bias, and Failure Modes

Preference labels are observations from a process, not universal truths. Raters can disagree, annotation instructions can favor one style, and generated response pairs can contain shared factual errors. A model may learn to be verbose, cautious, or agreeable because those features correlate with labels, even when they are not the intended criterion. Review a sample of disagreements and compare labels against the written rubric.

Data contamination can hide weakness. If prompts or near duplicates from the training set appear in evaluation, measured win rates may reflect memorization or familiarity. Keep held-out tasks separate by source, topic, and time where practical. Include adversarially phrased but safe tasks and cases where the preferred behavior is to state uncertainty or decline an unsupported claim.

The beta setting, reference checkpoint, response length, and dataset balance can change the resulting behavior. A metric that improves on pairwise preference tests may coexist with worse factual accuracy, calibration, or tool-use behavior. Evaluate those dimensions separately. Do not infer security gains from a preference win rate without testing the security behaviors directly.

![Evaluation compares preference agreement with factuality, generalization, and safety outcomes](../media/diagrams/direct-preference-optimization-evaluation.svg)

*Figure 3. Preference agreement is one outcome among several required checks. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Proposed evaluation matrix informed by the DPO paper and TRL documentation; no benchmark was performed.*

## Run a Reproducible Training Review

Before training, freeze the base model identifier, reference checkpoint, tokenizer, dataset version, annotation rubric, and exclusion rules. Inspect pairs for prompt mismatch, duplicates, sensitive content, and contradictory labels. Define metrics that reflect the intended deployment: pairwise preference agreement, answer correctness, refusal quality, calibration, and operational cost. Record the baseline scores for the starting model.

During training, log the software version, beta, sequence limits, batch configuration, optimizer, random seed, and checkpoint cadence. Inspect samples from both high-loss and low-loss pairs rather than relying only on a mean loss curve. A lower training loss shows fit to the selected pairs, not a general improvement. Re-run evaluation at selected checkpoints so a later step does not silently undo an earlier gain.

After training, compare the policy with its reference and an appropriate non-DPO baseline on held-out tasks. Human review should examine a representative sample and record disagreement, not invent a single universal quality score. The related [RLHF](reinforcement-learning-from-human-feedback.md), [model evaluation](model-evaluation-practice.md), and [evaluation data leakage](model-evaluation-data-leakage.md) entries cover adjacent questions. No training or independent review was conducted for this article.

## What's Next?

Build a small, permissioned preference dataset with a written rubric and examples of legitimate disagreement. Check that each pair shares the same prompt and that the held-out evaluation set has independent sources. Train only after the baseline and the intended success criteria are recorded.

Treat DPO as a method for shifting behavior under explicit assumptions, not a certification of truth or safety. Compare the trained model on the tasks it must actually perform, and revisit the labels when the deployment context changes. This researched entry remains pending independent technical review and a reproduced training experiment.

## Related Articles

- [Reinforcement learning from human feedback](reinforcement-learning-from-human-feedback.md)
- [Model evaluation practice](model-evaluation-practice.md)
- [Model evaluation data leakage](model-evaluation-data-leakage.md)

## Sources and References

Hugging Face. (n.d.). *DPO trainer*. TRL documentation. https://huggingface.co/docs/trl/dpo_trainer

Rafailov, R., Sharma, A., Mitchell, E., Manning, C. D., Ermon, S., & Finn, C. (2023). *Direct preference optimization: Your language model is secretly a reward model*. Advances in Neural Information Processing Systems, 36. https://arxiv.org/abs/2305.18290

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
