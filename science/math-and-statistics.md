# Math and statistics for AI and security

> **Last updated:** 2026-11-29 11:08 UTC

You do not need every theorem before building, but a few ideas make claims easier to test.

- **Linear algebra:** vectors represent features or embeddings; matrices transform them. A dot product measures one kind of alignment.
- **Calculus:** derivatives describe how an output changes; gradients guide many optimization methods.
- **Probability:** models uncertainty. Conditional probability asks how a belief changes given evidence.
- **Statistics:** estimates patterns from samples while accounting for variation and bias.
- **Information theory:** entropy measures uncertainty; related ideas help describe compression and prediction.

## A security example

Suppose an alerting system catches 90% of real incidents but also flags 1% of harmless events. If incidents are rare, many alerts may still be false positives. You need the base rate, not just sensitivity, to estimate the chance an alert indicates an incident.

## A model example

An embedding maps text into vectors. Nearby vectors may represent semantically similar passages, but closeness alone does not prove that a passage is true, authorized, or useful for the user's question.

**Practice:** For any reported percentage, ask for the denominator, sampling method, uncertainty, and population it applies to.

## Probability and uncertainty

Probability describes uncertainty under a specified model. A predicted probability should be interpreted in light of calibration: among cases assigned about 0.7 probability, roughly 70% should be positive over a suitable test set. Calibration does not make a model useful if its target is wrong or its data are biased. Conditional probability matters when the base rate is low. A detector with a strong true-positive rate can still produce many false alerts if the event is rare. Report the confusion matrix and prevalence with any claimed accuracy.

## Optimization and learning

Many models are trained by minimizing a loss function. A gradient points in the direction of local change in that loss; an optimizer updates parameters based on gradients and its state. The objective is a proxy for the real task. A lower training loss can accompany overfitting or poorer real-world decisions. Separate the training set, development set, and final held-out test. For a neural network, the number of parameters affects storage and computation but does not alone determine generalization. Data quality, architecture, training procedure, and task distribution matter.

## Similarity and high-dimensional vectors

An embedding maps an input to a vector. Cosine similarity compares the angle between vectors, while dot product and Euclidean distance respond differently to magnitude. If vectors are normalized to unit length, cosine similarity and dot product rank candidates the same way. A high similarity score means “near under this representation and metric,” not “factually correct” or “authorized for this user.” See [embeddings](../articles/embeddings.md) and [vector search](../articles/vector-search.md).

## Experimental design

Report sample size, selection method, baseline, metric, uncertainty, and subgroup results. Averages can hide a rare severe error. If many prompts or model variants are tried against one test set, the best observed score can reflect selection noise. Reserve a final evaluation set and record every configuration tested. Repeated runs help when sampling or training is stochastic. For high-impact claims, have another reviewer reproduce the measurement from source data and code.

## A base-rate example

Suppose a security alert detects 90% of actual incidents and falsely flags 1% of ordinary events. If only one in 1,000 events is an incident, then among 100,000 events there are about 100 incidents. The detector flags about 90 of those and about 999 of the 99,900 ordinary events. Roughly 90 of 1,089 alerts are true incidents, or about 8.3%. The arithmetic is illustrative; real rates require measurement. It shows why a high detection rate can still leave analysts with many false leads when the event is rare. Report the base rate, false-positive rate, and review workload with a detection score.

## Error bars and repeated tests

A measured score is an estimate from sampled cases. Report how many cases were tested and how they were selected. A difference of two percentage points on a small test set may be sampling noise. Repeated model runs also reveal variability from stochastic generation. Use a paired comparison when two systems can be tested on the same cases, then inspect which cases changed from correct to incorrect. A single aggregate percentage hides whether the difference matters to the users and decisions in scope.

## Distribution shift

A model is evaluated under one distribution of inputs. New users, products, languages, or attack techniques can change that distribution. Monitor input characteristics and delayed outcomes after release. Retraining or prompt changes should be tested against both recent cases and a stable regression set. A rise in average accuracy can still coincide with worse performance on a rare but high-impact group. Statistical reporting should therefore include slices that follow the risk model, not only convenient demographics or overall means.

## References

National Institute of Standards and Technology. (n.d.). *NIST/SEMATECH e-handbook of statistical methods*. Retrieved November 29, 2026, from https://www.itl.nist.gov/div898/handbook/

National Institute of Standards and Technology. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)*. https://doi.org/10.6028/NIST.AI.100-1

[← Index](../README.md) · [Research methods →](research-methods.md)
