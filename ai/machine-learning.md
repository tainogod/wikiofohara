# Machine learning

> **Last updated:** 2026-11-29 08:34 UTC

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

[← Index](../README.md) · [Model families →](models.md)
