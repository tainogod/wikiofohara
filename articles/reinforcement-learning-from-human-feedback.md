# How Reinforcement Learning From Human Feedback Shapes Language Model Behavior

*Trace demonstrations, preference labels, reward models, and policy updates, then evaluate where the resulting assistant still needs independent checks.*

**By Wiki of Ohara Editorial · Published 2026-11-29T00:25:24-08:00**

![Three stage RLHF pipeline showing demonstrations, ranked candidate replies, and reward guided policy optimization](../media/diagrams/reinforcement-learning-from-human-feedback-feature.svg)

*Figure 1. The InstructGPT-style pipeline has distinct supervised, preference, and reinforcement stages. Credit: Wiki of Ohara Editorial, original diagram. Provenance: conceptual synthesis of Ouyang et al. (2022), checked 2026-12-04; it does not represent every model's training process.*

Reinforcement learning from human feedback (RLHF) is a method for changing a model's behavior using judgments about its outputs. In the well-documented InstructGPT implementation, people supplied examples and ranked responses, a reward model learned from the rankings, and a language-model policy was optimized against that reward (Ouyang et al., 2022). The method follows pretraining, without directly testing every statement for truth.

The distinction matters to practitioners selecting or operating an assistant. A response that looks helpful may reflect annotator preference, a training rubric, and the prompts sampled for training. Those signals can improve usefulness while leaving factual mistakes, rare failures, and application-specific security boundaries unresolved. It does not certify a deployment.

This article follows the three stages of a representative RLHF pipeline, explains what the reward score measures, and shows how to evaluate the final model. It contrasts reward-model optimization with direct preference optimization without treating the methods as interchangeable. No model was trained or benchmark rerun for this revision.

## Turn Demonstrations Into an Instruction Following Starting Policy

A pretrained language model learns to predict text over a broad corpus, but that objective does not specify the best response to a particular user's instruction. InstructGPT began its post-training process with demonstrations written by trained labelers for prompts, including prompts derived from API use (Ouyang et al., 2022). Supervised fine-tuning then adjusted the model toward those example replies. The result served as a starting policy for later comparison and optimization.

Demonstration quality depends on the task and rubric. If a security assistant is expected to say when evidence is missing, its examples must show that behavior in the relevant contexts. Examples that reward a polished answer regardless of support can teach a different default. A team evaluating a provider's model should ask which behaviors were demonstrated and which were left to later preference judgments, when that information is available.

Supervised tuning alone is not the entire RLHF process. It maps prompts to example outputs, while preference collection asks people to compare multiple candidate outputs for the same prompt. Ouyang et al. (2022) used this distinction in their three-stage training procedure. Calling any instruction-tuned model “RLHF trained” obscures whether comparison data and reinforcement optimization were actually used.

## Learn a Reward Proxy From Paired Human Judgments

For a comparison task, the current policy produces several candidate replies to one prompt. Human labelers rank the candidates according to the study's instructions. A reward model is trained to score responses so that preferred replies tend to receive higher scores than less-preferred replies (Ouyang et al., 2022). The score approximates preferences in the collected sample; it is not a ground-truth measurement of truth, safety, or universal human values.

Consider a fictional incident-summary prompt. One candidate is concise but omits uncertainty about the affected system; another is longer and states both what is known and what remains unconfirmed. A rubric that values evidentiary discipline should prefer the second. If labelers instead favor brevity without examining evidence, the reward model may learn that shortcut. This example illustrates a possible failure mode, not an observed experiment.

Record the prompt source, candidate-generation model, labeler instructions, ranking scheme, and disagreement policy when auditing a preference dataset. Those details determine which judgments the reward model can learn and what its score means. Stiennon et al.'s summarization work also used human comparisons to train a reward function for policy optimization, showing the same basic pattern in a narrower task (Stiennon et al., 2020). Those results do not establish cybersecurity performance.

![Preference comparison diagram showing two responses, a documented rubric, a human ranking, and a learned reward score](../media/diagrams/reinforcement-learning-from-human-feedback-preferences.svg)

*Figure 2. The reward model learns from labeled comparisons, including the rubric's omissions and biases. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original illustration based on Ouyang et al. (2022) and Stiennon et al. (2020); candidate responses are fictional.*

## Optimize a Policy Without Confusing Score With Quality

In the InstructGPT procedure, reinforcement learning used proximal policy optimization to increase the policy's expected learned reward (Ouyang et al., 2022). A penalty for divergence from a reference supervised policy constrained how far the model moved while seeking a higher score. That constraint matters because a policy can find outputs that a learned scorer rates highly for reasons that do not match human intent. The specific loss and reference choice should be recorded rather than reduced to “human feedback improves the model.”

The optimization target is a proxy with finite training data. If the reward model favors extra detail, the policy may produce needlessly long replies; if it favors confident phrasing, unsupported certainty can become attractive. These are plausible mechanisms, not specific model findings. Hold-out human judgments and factual checks are needed to see whether a higher reward score corresponds to better answers in the intended setting.

An operator cannot infer the entire training recipe from a product label. Model providers may use different mixtures of supervised examples, preference data, optimizers, and other post-training methods. Ask for a model card or technical report that identifies the stages and their evaluation conditions. If that evidence is unavailable, describe the provider's claim as unverified rather than assigning a particular optimizer or reward architecture.

## Separate Preference Gains From Generalization and Safety

Ouyang et al. (2022) reported that human evaluators on their prompt distribution preferred outputs from a 1.3-billion-parameter InstructGPT model to those of a 175-billion-parameter GPT-3 base model. That comparison supports a finding about the tested models, prompts, and evaluators. It does not establish that smaller models generally outperform larger ones or that the preferred replies are always factual. The paper itself reports remaining mistakes and investigates performance on other benchmarks.

Evaluation should separate several outcomes. Measure task completion and factual support on held-out domain prompts; test refusal and boundary behavior with the application's actual tools and retrieved material; inspect regressions on general tasks; and preserve examples of disagreement among reviewers. A single win rate collapses these different risks into one number. For teams serving models through a retrieval or agent workflow, end-to-end tests are particularly important because the training study may not include those application boundaries.

Preference tuning also does not prevent [prompt injection](prompt-injection.md) by itself. An attacker-controlled document or tool result can present instructions at runtime that compete with the user's request. A model's tendency to refuse familiar harmful requests does not prove it will respect source boundaries in every context. Evaluate the assembled application, not only the model's standalone response to a test prompt.

![Evaluation matrix contrasting preference win rate with factual support, boundary behavior, and task completion on held out prompts](../media/diagrams/reinforcement-learning-from-human-feedback-evaluation.svg)

*Figure 3. A preference score and an application release decision answer different questions. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original evaluation framework informed by Ouyang et al. (2022); no scores or test results are shown.*

## Compare RLHF With Other Preference Optimization Methods

Direct preference optimization (DPO) uses preference pairs to train the policy without first fitting a separate explicit reward model and running the same reinforcement-learning loop described above (Rafailov et al., 2023). Both approaches depend on the quality and coverage of preference data, but their training objectives and implementation costs differ. A report should name the method used. “Preference aligned” does not tell an auditor whether PPO-based RLHF, DPO, or another method produced the model.

For an application team, the method comparison is useful background, not the release criterion. Version the model, prompts, retrieval corpus, tools, and evaluation set together. Recheck cases involving uncertainty, citations, refusals, and permissions after a model revision. Post-training can shift behavior without application-code changes.

When a provider reports a preference improvement, inspect the comparison baseline, prompt distribution, evaluation rubric, and whether the evaluators were independent of the training labels. Ask whether factuality and safety measures were assessed separately. If the evidence is limited, state that limit plainly. The [model evaluation practice article](model-evaluation-practice.md) addresses how to build a deployment-specific test set, while [training data poisoning](training-data-poisoning.md) covers a different threat to the data that shapes behavior.

## What's Next?

Treat RLHF as a documented way to steer behavior through examples, comparisons, a learned reward, and constrained policy optimization. Keep the stages distinct when describing a model, and check the provider's own technical evidence before making claims about its training. A reward gain is meaningful only against the task and human judgments it represents.

For a deployment, define the decisions the assistant must make, then test them on held-out cases with independent factual and boundary checks. Preserve disagreement and failure examples, compare model revisions under the same application configuration, and record what was actually measured. This article was checked against the cited primary papers and structurally validated; no training run, preference study, or independent technical review was performed for this revision.

## Related Articles

- [AI training pipeline](ai-training-pipeline.md) — the broader sequence from data preparation through post-training.
- [Model evaluation practice](model-evaluation-practice.md) — deployment-specific tests beyond a preference score.
- [Prompt injection](prompt-injection.md) — runtime instruction conflicts that post-training alone cannot settle.

## Sources and References

Ouyang, L., Wu, J., Jiang, X., Almeida, D., Wainwright, C. L., Mishkin, P., Zhang, C., Agarwal, S., Slama, K., Ray, A., Schulman, J., Hilton, J., Kelton, F., Miller, L., Simens, M., Askell, A., Welinder, P., Christiano, P. F., Leike, J., & Lowe, R. (2022). Training language models to follow instructions with human feedback. *Advances in Neural Information Processing Systems, 35*. https://proceedings.neurips.cc/paper_files/paper/2022/hash/b1efde53be364a73914f58805a001731-Abstract.html

Rafailov, R., Sharma, A., Mitchell, E., Ermon, S., Manning, C. D., & Finn, C. (2023). Direct preference optimization: Your language model is secretly a reward model. *Advances in Neural Information Processing Systems, 36*. https://proceedings.neurips.cc/paper_files/paper/2023/hash/a85b405ed65c6477a4fe8302b5e06ce7-Abstract-Conference.html

Stiennon, N., Ouyang, L., Wu, J., Ziegler, D. M., Lowe, R., Voss, C., Radford, A., Amodei, D., & Christiano, P. F. (2020). Learning to summarize with human feedback. *Advances in Neural Information Processing Systems, 33*. https://proceedings.neurips.cc/paper/2020/hash/1f89885d556929e98d3ef9b86448f951-Abstract.html

## About the Author

Wiki of Ohara Editorial prepared this researched draft from the cited primary research. No individual author, credential, or independent reviewer is asserted. Independent technical review remains pending.
