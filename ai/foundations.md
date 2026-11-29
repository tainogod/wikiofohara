# AI foundations

> **Last updated:** 2026-11-29 10:52 UTC

Artificial intelligence is a broad field of systems that perform tasks involving perception, language, prediction, planning, or decisions. Machine learning is one approach: learn patterns from data instead of writing every rule by hand.

The term describes both a research field and deployed software. A model is one component of an AI system. The deployed system also includes data collection, preprocessing, prompts, interfaces, access controls, operators, and a way to measure outcomes. This distinction matters because a capable model can be used in an unreliable application, and a narrow model can be useful when the task and operating conditions are well defined (National Institute of Standards and Technology [NIST], 2023).

- **Training** adjusts model parameters using data and an objective.
- **Inference** uses a trained model on new input.
- **Supervised learning** learns from examples with target answers.
- **Self-supervised learning** creates learning signals from the data itself.
- **Generative AI** produces text, images, audio, code, or other content.
- A **model** is a parameterized function; an **AI system** also includes prompts, data, tools, interfaces, policies, and operators.

Models can be useful without guaranteeing truth. Their behavior depends on training, input context, and the surrounding system. Evaluate the whole system against its task and failure costs.

## Major approaches

**Symbolic AI** represents facts and rules explicitly. A rules engine can apply a known policy with traceable decisions, but maintaining a large rule base is difficult when the world is uncertain or constantly changing. **Statistical machine learning** fits a model to examples and estimates patterns that were not written as individual rules. Decision trees and linear models remain useful for tabular prediction. Deep neural networks use layered learned representations and dominate many language, image, and speech tasks. Modern systems often combine approaches: a language model may interpret a request, while deterministic code enforces permissions and business rules.

Learning methods differ in the signal available. In supervised learning, examples include a target label or value. In self-supervised learning, the training task is derived from the data, such as predicting masked or next tokens. Reinforcement learning uses feedback about actions and outcomes. These methods are not interchangeable labels for a product. A deployed model can pass through several training stages; the [language-model training pipeline](../articles/ai-training-pipeline.md) describes one such sequence.

## Models, data, and generalization

Training minimizes an objective on observed data. The model then runs **inference** on new input. A system is useful when performance generalizes to inputs that matter in its intended environment. Training accuracy alone cannot establish that. Data can be unrepresentative, labels can be inconsistent, and conditions can change after deployment. A model trained on one organization's network traffic may fail on another organization's infrastructure even when its architecture is unchanged.

For a generative model, a fluent output is not a calibrated truth claim. A language model predicts tokens under its learned distribution and current context; it does not automatically query a current source. Retrieval, tools, and human review can provide evidence and correction, but each adds failure paths. The [context engineering](../articles/context-engineering.md) and [model evaluation](../articles/model-evaluation-practice.md) articles explain how to test the full system.

## From research result to deployed system

```mermaid
flowchart LR
  D[Data and provenance] --> M[Trained model]
  U[User task] --> A[Application and policy]
  M --> A
  A --> E[Evaluation and monitoring]
  E --> C[Correction or rollback]
```

*Figure 1. A deployed AI system includes more than the learned model. Data, policy, measurement, and correction determine whether its behavior remains useful.*

Start with a concrete user task and a non-AI baseline. A support team that wants to route tickets can first measure its current manual or rules-based process. Define the acceptable error rate, latency, privacy boundary, and cost of a misroute. Build a representative held-out set with ordinary and difficult cases. Compare candidate systems on the same cases, including their abstention behavior. A more complex model is justified only if it improves the result that matters to users and operators.

Deployment adds authentication, versioning, logs, monitoring, rollback, and a response to changed conditions. The model's published benchmark and context length are inputs to the decision, not a substitute for local evidence. NIST's AI Risk Management Framework organizes governance, mapping, measurement, and management as connected functions. The [AI threat modeling](../articles/ai-threat-modeling.md) article shows how to map risks across data, model, retrieval, and tools.

## Worked example: document question answering

An employee asks, “When is the expense report due?” A language model may know a general policy pattern, but the answer must come from the employer's current policy. A retrieval system finds a passage that the employee is allowed to read, preserves its revision and location, and passes it to the model. The model drafts an answer with a citation. The application verifies that the citation identifies a real passage and that the user has access. If the policy is absent or conflicting, a useful response states the limit of the evidence. This example shows why model choice, data provenance, authorization, and evaluation are separate design decisions (Lewis et al., 2020).

## References

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W.-t., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). *Retrieval-augmented generation for knowledge-intensive NLP tasks*. Advances in Neural Information Processing Systems, 33. https://arxiv.org/abs/2005.11401

National Institute of Standards and Technology. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)*. https://doi.org/10.6028/NIST.AI.100-1

**Practice:** Define one prediction task. Identify input, desired output, data source, success measure, and consequence of a wrong answer.

[← Index](../README.md) · [Machine learning →](machine-learning.md)

