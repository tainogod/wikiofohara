# Machine learning

> **Last updated:** 2026-11-29 11:08 UTC

Machine learning fits a function to examples. The central challenge is **generalization**: performing well on new cases rather than memorizing training data.

## Workflow

1. Define the task, target population, and measurable outcome.
2. Collect data and document provenance, consent, and gaps.
3. Split training, validation, and held-out test data without leakage.
4. Establish a simple baseline before a complex model.
5. Train and tune using only permitted splits.
6. Evaluate errors by subgroup and realistic conditions.
7. Monitor drift and failures after deployment.

**Overfitting** captures quirks of training examples that do not generalize. **Data leakage** lets information unavailable at prediction time influence training or evaluation. Both make performance claims misleading.

Common tasks include classification, regression, ranking, clustering, and generation. Choose metrics based on the cost of each error, not convenience alone.

## Learning problem and data

A machine-learning project begins with an input, target, unit of prediction, and decision that will use the result. A fraud classifier may score a transaction, an account, or a sequence of events; those are different problems with different labels and error costs. Data must be collected from sources the organization is allowed to use. Record when each feature was available. A feature created after the event being predicted can make a retrospective model look accurate while making it impossible to run at decision time. This is **data leakage**.

Split data to resemble deployment. Randomly splitting rows can put near-duplicate records from one customer in both training and test sets. For a system that predicts future events, a time-based split is often more informative. For a system deployed to new sites, hold out sites. Keep the final test set separate from decisions about feature selection and hyperparameters. Reusing it for tuning gradually turns it into a development set.

## Training and generalization

Training minimizes a loss function over observed examples. A model with too little capacity may underfit; a highly flexible model can memorize patterns that do not recur. Regularization, better features, and more representative data can help, but the real test is performance on held-out cases that resemble future use. Different model classes impose different assumptions. A linear classifier can be interpretable and strong on a well-designed tabular task. A transformer can model complex language structure but may require more compute and careful evaluation. See [AI model families](models.md) and [transformer architecture](../articles/transformer-architecture.md).

For classification, a decision threshold converts a score into an action. Changing the threshold changes false positives and false negatives. The best threshold depends on the cost of each error and the prevalence of the target event. Accuracy can be misleading when the positive class is rare. Examine precision, recall, confusion matrices, and calibration on relevant subgroups. A model can rank cases correctly while producing probabilities that are poorly calibrated.

## Deployment and drift

The model artifact is one part of a pipeline. Preprocessing at inference must match training. A changed field definition, missing-value rule, or tokenizer can silently alter inputs. Version the artifact, code, feature definitions, and data source. Monitor input distributions, delayed ground-truth outcomes, error rates, and the decisions made from predictions. A change in the world can make a previously good model stale. Retraining should be triggered by evidence and evaluated against a fixed baseline, not performed on a calendar alone.

## Worked example: support-ticket routing

A support team wants to route tickets to one of four queues. The baseline is its current rules and human triage. Collect historical tickets with queue assignments and review a sample for inconsistent labels. Split by time so the test set reflects newer terminology. Compare a keyword baseline, a conventional classifier, and an embedding-based approach. Measure correct routing, incorrect routing that delays urgent work, abstention, and reviewer time. Test ambiguous tickets and new product names. If the model is uncertain, route to human triage rather than invent a confident queue. The whole workflow, including how staff correct a misroute, determines usefulness.

## Model selection and maintenance

A production choice should consider the cost of collecting labels, explaining decisions, serving latency, and how often the input distribution changes. A complex model may improve a public benchmark while making the deployed workflow harder to maintain. Compare against simple baselines and measure the whole process, including human correction. Store the training code, dataset version, artifact hash, and evaluation report together. When new labels arrive, investigate whether a drop in quality comes from the model, changed definitions, or a new user population before retraining.

## Documentation of limitations

A model card or internal release note should state intended use, data origin, evaluation distribution, known weak cases, and monitoring owner. It should identify whether the model was trained, fine-tuned, or only prompted for the task. A claim that it “uses machine learning” conveys little about reliability. Readers need to know how labels were obtained, when the model was last tested, and what happens when input falls outside the tested range.

## References

National Institute of Standards and Technology. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)*. https://doi.org/10.6028/NIST.AI.100-1

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://doi.org/10.6028/NIST.AI.600-1

[← Index](../README.md) · [Model families →](models.md)
