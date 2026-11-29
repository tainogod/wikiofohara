# Reinforcement learning from human feedback

> **Last updated:** 2026-11-29 08:34 UTC

> **Status:** Researched draft; independent review pending. **Source check:** 2026-11-28. **Scope:** Preference-based post-training of language models.

**Reinforcement learning from human feedback** (RLHF) is a family of methods that uses human judgments to steer a model's behavior after initial pretraining. In the InstructGPT pipeline, researchers collected demonstrations, trained a supervised model, gathered rankings of model outputs, trained a reward model on those rankings, and optimized a policy against that reward with a constraint that discouraged excessive departure from a reference model (Ouyang et al., 2022). The term *RLHF* is sometimes used loosely for all preference-based post-training, but the exact objective and optimizer should be named when technical precision matters.

## Pipeline and objective

Pretraining usually teaches a language model to predict text. That objective can produce useful capabilities without specifying what a particular user wants in a response. Supervised fine-tuning supplies examples of desired replies. Preference data then compare candidate replies to the same prompt. A reward model learns to assign higher scores to preferred replies. Policy optimization updates the assistant to increase expected reward while controlling how far it moves from a reference distribution.

```mermaid
flowchart LR
  A[Pretrained model] --> B[Demonstrations]
  B --> C[Supervised model]
  C --> D[Candidate replies]
  D --> E[Human rankings]
  E --> F[Reward model]
  F --> G[Constrained policy optimization]
  C --> G
```

*Figure 1. Original schematic of the InstructGPT-style sequence. The boxes show training stages, not a universal recipe for every modern assistant.*

A simplified preference loss can compare a preferred response `y⁺` and a less-preferred response `y⁻` by encouraging `r(x,y⁺) > r(x,y⁻)`. The reward model is a proxy for judgments in its collected data, not a ground-truth measure of truth or safety. If the policy exploits quirks of the proxy, reward can increase while real response quality falls. Constraining divergence from a reference model is one way to limit this drift, though it does not solve data bias or reward misspecification.

## Evidence and limitations

Ouyang et al. (2022) reported human preference results on their prompt distribution, including preference for a smaller InstructGPT model over a much larger base GPT-3 model. This supports the value of the training pipeline for the evaluated setting. It does not imply that smaller models generally outperform larger models, or that preference optimization guarantees factual accuracy. Rater instructions, prompt sampling, cultural assumptions, and the mix of tasks shape the learned behavior.

Assess RLHF with more than a single preference score. Use held-out prompts, factuality tests, task completion, harmful-request handling, calibration where relevant, and subgroup analysis. Separate policy compliance from correctness: an answer can be polite and wrong, or factually accurate but fail a required boundary. Version the preference data and rater rubric; audit disagreement rather than erasing it in a single majority label.

RLHF also affects security analysis. A model may learn to refuse known attack patterns yet still be vulnerable when malicious instructions arrive through retrieved content or tool output. [Prompt injection](prompt-injection.md) must therefore be evaluated at the application boundary as well as the model output. Related topics include [AI evaluation](../ai/evaluation.md), [AI model families](../ai/models.md), and [low-rank adaptation](low-rank-adaptation.md).

### Practical evaluation question

Consider two answers to a user: one is concise but omits a necessary caveat; the other is longer and factually complete. A preference label can encode the annotator's judgment, but the reasons may be hidden unless the rubric is explicit. When a reward model is trained from such comparisons, it can learn superficial correlates of preference, such as length or tone, alongside actual usefulness. A policy optimized against that reward can exploit the reward model's errors. This is why post-training evaluation must include independent factual and task measures, not just a higher preference score.

For an application team consuming an RLHF-trained model, the practical consequence is modest: do not infer that a pleasant or confident response is correct. Create tests for the decisions the system actually makes, including abstention, citation support, and tool-call permissions. Compare model revisions on the same held-out cases. The provider's training method is relevant background, but the operator's release gate is evidence from the deployed configuration.

### Audit the preference task

A preference dataset should record the question shown to raters, candidate answers, rubric, and how disagreements were handled. If raters prefer polished but unsupported answers, a reward model may encode that preference. Independent factual checks can detect the mismatch. When a provider reports a win rate, inspect the comparison model, prompt distribution, rater population, and confidence interval. The result can be meaningful for those conditions while leaving a specialized deployment unmeasured.

### Limits of a reward model

A reward model compresses many human judgments into a learned scoring function. It can miss minority preferences, domain-specific requirements, or rare but severe errors. Optimization can then increase the score without improving the real task. Inspect the candidate responses behind a win-rate statistic, especially refusals, unsupported factual claims, and unusually verbose answers. For a regulated or high-impact deployment, pair preference evaluation with independent factual, security, and human review. The model provider's post-training process informs risk analysis but does not certify the application built on top of it.

## References

Ouyang, L., Wu, J., Jiang, X., Almeida, D., Wainwright, C. L., Mishkin, P., Zhang, C., Agarwal, S., Slama, K., Ray, A., Schulman, J., Hilton, J., Kelton, F., Miller, L., Simens, M., Askell, A., Welinder, P., Christiano, P., Leike, J., & Lowe, R. (2022). *Training language models to follow instructions with human feedback*. Advances in Neural Information Processing Systems, 35. https://arxiv.org/abs/2203.02155

## Verification record

The paper's training stages, claim scope, title, and authors were checked against its primary PDF. The diagram and explanatory loss are original synthesis. No model was trained or benchmark reproduced. Independent review remains pending.
