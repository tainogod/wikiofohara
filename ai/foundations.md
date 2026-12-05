# AI Foundations Connect Models, Data, Decisions, and Operating Controls

*Distinguish the learned model from the deployed system, then trace training, inference, evidence, authorization, and measurement through one practical application.*

**By Wiki of Ohara Editorial · Published 2026-11-28T21:37:09-08:00**

![A deployed AI system connects data and model to application policy, user task, monitoring, and correction](../media/diagrams/ai-foundations-feature.svg)

*Figure 1. The model is one component of an AI system with data, policy, and operational feedback. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of Tabassi (2023) and Lewis et al. (2020); no system was deployed.*

Artificial intelligence (AI) describes systems that produce predictions, recommendations, decisions, or generated content for defined objectives. The term spans explicit rules, statistical learning, and applications that combine both. A model is a learned or specified computational component, while a deployed AI system also includes input handling, interfaces, policies, operators, and feedback. NIST treats AI systems as engineered systems whose outputs can influence real or virtual environments (Tabassi, 2023).

The distinction matters to a GitHub and security practitioner. A capable language model can still answer from an obsolete document, receive data it should not see, or produce a change that fails tests. A narrow classifier can be valuable when its task, population, and error consequences are clear. Product quality depends on the full path from data and request to action and review, not a model label or benchmark alone.

This article introduces major approaches, explains training and inference, traces a document-answering example, and defines operational checks for a deployed system. It focuses on practical boundaries rather than cataloging every AI research field. The NIST framework and primary model research were checked; no model was trained, evaluated, or placed in production for this revision. All examples and diagrams are conceptual.

## Compare Rules, Statistical Learning, and Generative Models

Symbolic systems represent facts, relationships, or decision rules explicitly. A rule can express a known eligibility condition and expose which condition led to a result. Its maintenance burden rises when exceptions multiply or inputs are uncertain. Statistical machine learning instead estimates a function from examples and an objective; its decisions may generalize to cases not written as individual rules, but the fitted relationship depends on training data and evaluation.

Linear models and decision trees remain useful for structured prediction. Deep neural networks learn layered representations and can process language, images, or audio. The Transformer is one architecture built around attention, not a synonym for all AI (Vaswani et al., 2017). A generative model produces a sequence or other artifact based on its learned parameters and current input; fluency alone does not certify truth, permission, or task completion.

Deployed applications often combine these methods. A language model may interpret a user request, while deterministic code checks a schema, account authorization, or payment threshold. A retrieval system may locate source material before generation, and a human may review a consequential output. The architectural question is where each decision is made and what evidence supports it, not whether every stage is labeled “AI.”

## Separate Training Signals From Runtime Inference

Training adjusts parameters using examples and an objective. Supervised learning uses target labels or values; self-supervised learning derives a target from the data itself, such as predicting missing or next tokens. Reinforcement learning uses feedback linked to actions and outcomes. One deployed model may have passed through several stages, so these terms describe learning signals rather than mutually exclusive product categories. The [training pipeline](../articles/ai-training-pipeline.md) covers one detailed language-model sequence.

Inference applies a trained model to a new input under a particular configuration. The output can change with prompts, sampling settings, context, preprocessing, or tool results without any new weight training. A team comparing two outputs should record the checkpoint and these runtime conditions. Otherwise a difference attributed to “the new model” may come from a different retrieval corpus or prompt template.

Generalization is the central test. Low training error does not prove the model works on the people, documents, devices, or events it will encounter later. Data may omit rare cases, encode inconsistent labels, or drift after deployment. NIST emphasizes that measurements of accuracy and robustness should use realistic test sets and account for different consequences of errors (Tabassi, 2023).

![Training fits parameters from data and objectives, while inference uses a fixed checkpoint with current input and context](../media/diagrams/ai-foundations-training.svg)

*Figure 2. Training and inference have different inputs and verification records. Credit: Wiki of Ohara Editorial, original diagram. Provenance: conceptual explanation informed by Vaswani et al. (2017) and Tabassi (2023); no training run is shown.*

## Trace a Source-Grounded Question Through the System

Imagine an employee asks when an expense report is due. A language model might produce a plausible general answer, but the employer's current policy is the relevant authority. A retrieval component should locate the policy passage the employee is permitted to read, identify its revision, and supply it as evidence. The model can draft a response, while the application checks that the citation points to a real passage that supports the claim. This scenario is hypothetical and was not executed.

Retrieval-augmented generation (RAG) combines generation with external memory or retrieved passages; Lewis and colleagues (2020) studied one early formulation. Retrieval can address knowledge freshness only if ingestion, ranking, and source identity work. The correct passage may be absent, obsolete, or inaccessible to the user. A system should represent those cases honestly rather than treating a nearby vector or plausible text as a verified answer.

Authorization remains an application responsibility. A model prompt that says “do not reveal private policies” is not a reliable substitute for filtering at retrieval and checking current source permissions. Preserve document identity and revision through the citation path. If two policies conflict or no authoritative passage is available, the response should state that limitation or route the question for review. The system design must make such a result possible.

## Evaluate the Full Application Against Its Task

Begin with a non-AI baseline, such as the current manual routing or search process. Define the expected user benefit and the cost of a wrong result. For document answers, measure supported claims, correct citations, appropriate abstention, latency, and human correction time. A generic knowledge benchmark may help shortlist models but cannot decide whether this particular policy assistant works for its users.

Use representative held-out cases with ordinary, difficult, ambiguous, and out-of-scope inputs. Include revised documents and requests from users with different access rights. Keep the test set separate from prompt tuning and record the model, prompt, corpus, and policy versions. NIST's AI Risk Management Framework organizes governance, context mapping, measurement, and management as connected activities over the lifecycle (Tabassi, 2023).

Watch for changes after release. A policy may be revised, a retrieval index may lag its source, or a new user group may use the application differently from the evaluation sample. Monitor corrections and incidents under appropriate privacy rules, then rerun relevant cases after a model, data, or permission change. The [AI evaluation](evaluation.md) article details release gates and error-category reporting.

![A source-grounded answer is checked for current source revision, user access, claim support, and post-release correction](../media/diagrams/ai-foundations-evidence.svg)

*Figure 3. A plausible answer needs source and permission checks before it becomes a supported response. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original workflow informed by Lewis et al. (2020) and Tabassi (2023); no accuracy result is depicted.*

## Map Security and Responsibility Across the Lifecycle

Input data and training data can contain errors or malicious material. At inference, prompts, retrieved pages, and tool outputs can influence model behavior. The model may also be allowed to call tools that change systems. Map each boundary and name which component enforces permissions. A single “AI safety” setting cannot replace source access control, validation, or ordinary software security.

Assign owners to the data, checkpoint, retrieval index, application policy, and monitoring process. Record how each can be updated, rolled back, or disabled when evidence changes. A high-performing model can still be unsuitable if no one can explain which data it saw or stop a faulty action path. NIST describes AI risk as tied to the system's social and technical context, not only an isolated algorithm (Tabassi, 2023).

Use [machine learning](machine-learning.md) for more on data-driven methods and [AI threat modeling](../articles/ai-threat-modeling.md) for adversarial paths across the system. The foundational principle is to keep claims proportional to evidence: a test of model output does not prove the tool action was authorized, and a permission check does not prove the answer was factually supported. Review the complete workflow and retain uncertainty where it remains.

## What's Next?

Choose one AI use case and draw the path from input and data source through model, application decision, and user-visible result. Name the baseline, the failure costs, and the controls that enforce access and validate output. Build a small held-out set that includes missing evidence and denied access, not only easy successes.

Then record the model and source versions and test the complete workflow in a controlled environment. This article checked its primary sources and wiki links but did not run that experiment. Independent technical review, measured results, and a deployed-system assessment remain open work.

## Related Articles

- [Machine learning](machine-learning.md) — data-driven training and generalization.
- [AI evaluation](evaluation.md) — task-specific evidence and release decisions.
- [AI threat modeling](../articles/ai-threat-modeling.md) — adversarial paths across AI components.

## Sources and References

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). *Retrieval-augmented generation for knowledge-intensive NLP tasks.* Advances in Neural Information Processing Systems, 33. https://arxiv.org/abs/2005.11401

Tabassi, E. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)* (NIST AI 100-1). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.AI.100-1

Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., & Polosukhin, I. (2017). *Attention is all you need.* Advances in Neural Information Processing Systems, 30. https://papers.nips.cc/paper/7181-attention-is-all-you-need

## About the Author

Wiki of Ohara Editorial prepared this researched draft from the cited primary research and NIST framework. No individual author, credential, or independent reviewer is asserted. Independent technical review remains pending.
