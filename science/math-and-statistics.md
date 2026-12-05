# Mathematical and Statistical Tools for Evaluating AI and Security Claims

*Vectors, gradients, probability, and sampling explain how systems learn and how evidence can mislead. This guide connects the mathematics to practical evaluation decisions.*

**By Wiki of Ohara Editorial · Published 2026-11-28T21:37:09-08:00**

![Five mathematical lenses connecting vectors, optimization, probability, sampling, and deployment decisions](../media/diagrams/math-statistics-feature.svg)

*Figure 1. Five mathematical lenses answer different questions about an AI or security system. Credit: Wiki of Ohara Editorial. Provenance: original teaching diagram grounded in NIST (n.d.) and National Institute of Standards and Technology (2023); no third-party artwork incorporated.*

Math and statistics help practitioners ask what a model output or security metric actually means. Linear algebra describes representations, calculus describes local change, probability handles uncertainty, and statistics connects finite samples to a wider population. None of those tools establishes that a system is safe or useful without a defined task and credible data.

A detector can have high sensitivity and still burden analysts with mostly false alerts when true incidents are rare. A retrieval system can return a nearby vector that is irrelevant or inaccessible to the user. An evaluation can report a precise average that hides uncertainty or a severe subgroup failure.

This article develops five connected ideas: vector geometry, optimization, conditional probability, evaluation design, and distribution shift. Numerical cases are illustrative and their arithmetic is checked below; they are not measurements of a deployed detector or model. For a practical companion, see [embeddings](../articles/embeddings.md), [model evaluation practice](../articles/model-evaluation-practice.md), and [vector search](../articles/vector-search.md).

## Vectors and similarity encode choices about representation

A feature vector is an ordered collection of numbers, and a matrix can transform one collection into another. Text embeddings place documents and queries in a vector space learned from training data. The coordinates do not themselves carry a guarantee of meaning; interpretation depends on the training objective, input preprocessing, and evaluation task. Two texts can be numerically close for reasons that are unhelpful to a specific user.

A dot product sums pairwise coordinate products, while cosine similarity divides that dot product by the vectors' lengths. If both vectors have unit length, cosine similarity equals their dot product; their rankings therefore agree for the same candidate set. Euclidean distance measures geometric separation and can react differently to vector magnitude. The choice of metric must match the embedding model and retrieval objective.

Suppose a query asks for the current access policy. A vector store may retrieve a semantically similar draft policy rather than the approved one. The numerical score does not establish document authority, freshness, or the caller's entitlement. Search should apply explicit metadata and permission filters before retrieved text enters a model's context. This is a system rule outside the similarity calculation.

## Gradients optimize a chosen objective, not the real task

A derivative describes local change in one quantity as another changes. In machine learning, a gradient collects the local sensitivities of a loss function to model parameters. An optimizer uses that information and its own state to update parameters over repeated training steps. The update can lower training loss without improving the decision a user actually cares about.

The loss function is a proxy. A model trained to predict the next token can become good at that objective while still producing unsupported answers on a particular professional workflow. A detector tuned to minimize aggregate error may neglect rare but costly incidents. Training choices therefore need an evaluation criterion tied to the task, the population, and the cost of different mistakes.

Training, development, and final test data play different roles. The development set guides architecture and threshold choices; a repeatedly consulted test set gradually becomes part of development. Preserve a held-out evaluation set and log the configurations considered. NIST's AI Risk Management Framework calls for defined, repeatable measurement and monitoring appropriate to the deployment context (National Institute of Standards and Technology, 2023).

For an illustrative classifier, lowering loss from one training run to another is evidence only about that objective on those samples. It is not proof of better calibration, lower analyst workload, or robustness against new attack patterns. Record the data split and model version, then compare task-level outcomes on cases the optimizer did not use.

![Training and evaluation loop separating optimization data from development and held-out evidence](../media/diagrams/math-statistics-evaluation.svg)

*Figure 2. Optimization and evaluation answer different questions. Credit: Wiki of Ohara Editorial. Provenance: original conceptual diagram based on NIST's evaluation guidance (National Institute of Standards and Technology, 2023); it depicts no measured model.*

## Conditional probability exposes the base-rate problem

Sensitivity is the fraction of true incidents that trigger an alert; the false-positive rate is the fraction of ordinary events that trigger one. Precision asks a different question: among alerts, how many are true incidents? Precision depends on prevalence as well as both detector rates. Scikit-learn's model-evaluation documentation distinguishes these metrics and their confusion-matrix counts (scikit-learn developers, n.d.-a).

Consider 100,000 events with an illustrative incident prevalence of 0.1%. There are 100 incidents and 99,900 ordinary events. At 90% sensitivity, the detector raises 90 true alerts; at a 1% false-positive rate, it raises 999 false alerts. Precision is therefore 90 divided by 1,089, or approximately 8.26%, despite the apparently strong sensitivity.

This is an arithmetic example, not a real detector benchmark. It assumes fixed rates, independent counting, and a known prevalence for the population under discussion. In deployment, incident labels can be incomplete and prevalence can change by environment or time. Report the review workload, denominator, label process, and uncertainty before using the figure to plan staffing or response.

Probability scores require calibration as well as discrimination. For cases assigned roughly 0.7 probability, a calibrated classifier should have about 70% positives over a suitable set of comparable cases. A calibration curve compares predicted probability with observed frequency; it does not prove that the target label is correct or that the sample matches production (scikit-learn developers, n.d.-b). A threshold should be selected against the actual error costs and reviewer capacity.

## Sampling and intervals limit claims from evaluations

A sample estimate varies with which cases were observed. State sample size, selection process, time period, label quality, and relevant subgroups before presenting a percentage. A confidence interval expresses uncertainty under assumptions about sampling and estimation; it does not repair biased labels or an unrepresentative test set. The NIST/SEMATECH handbook explains how interval width depends on sample size and variability (NIST, n.d.).

Comparing two systems on the same cases can reveal which requests changed from correct to incorrect. This paired view is more informative than comparing two rounded aggregate scores alone. When generation is stochastic, repeat runs with documented settings so readers can see whether a difference is stable. Avoid choosing the best of many prompt variants on the final test and then presenting that score as an untouched estimate.

Aggregate metrics hide tail risks. A service may improve on common English questions while worsening on rare emergency instructions or a low-volume tenant. Define slices from the risk model before inspecting results, and report both counts and rates for each slice. A perfect percentage on a tiny slice should not be described with the same confidence as a large, representative measurement.

NIST's AI RMF ties measurement to realistic conditions of expected use and ongoing monitoring (National Institute of Standards and Technology, 2023). The evaluator should therefore preserve the exact model, prompt, retrieval index, and reference answers used. An independent reviewer can inspect whether the metric measures the intended construct. This article has not independently reviewed or reproduced a model evaluation.

![Base-rate matrix showing 90 true alerts and 999 false alerts among 100000 hypothetical events](../media/diagrams/math-statistics-base-rate.svg)

*Figure 3. In the stated hypothetical, the alert queue is dominated by ordinary events. Credit: Wiki of Ohara Editorial. Provenance: original diagram from the arithmetic in this article; numbers are illustrative, not observed incident data.*

## Distribution shift changes the meaning of past results

An evaluation describes a particular distribution of inputs, labels, and operating conditions. New users, languages, product versions, or attack techniques can change that distribution after release. A metric from the old population may no longer predict performance for the new one. Monitor both incoming characteristics and delayed outcomes, while respecting privacy and label-quality constraints.

Not every shift requires retraining. First establish whether the problem arose from data collection, routing, retrieval, the model, a threshold, or the evaluation labels. Compare recent cases with a stable regression set before changing prompts or weights. A change that lifts recent average accuracy can still damage a rare but consequential category.

For security alerts, review the prevalence of real incidents and the false-alert burden over time. For retrieval-augmented AI, review source freshness, entitlement failures, and citation support alongside answer quality. For an agent, measure authorized versus blocked actions and inspect any side effects. These signals should be tied to an explicit operational decision rather than gathered because they are easy to count.

The practical habit is to ask four questions of any percentage: what was counted, from which population, with what uncertainty, and for which decision? Document the answer beside the result. Statistics makes a claim more inspectable; it cannot substitute for honest scope, a valid outcome definition, or review of harms that an average conceals.

## What's Next?

Take one reported model or detector score and reconstruct its denominator, base rate, labels, and decision threshold. Recalculate the alert queue or error counts from a confusion matrix where possible. If those inputs are missing, treat the percentage as a limited description rather than evidence for deployment.

Then design a small evaluation plan that records versions, held-out cases, uncertainty, subgroup counts, and change criteria. The equations in this article were checked as arithmetic, but no model training or production measurement was performed. Revisit the plan when the user population or threat environment changes.

## Related Articles

- [Embeddings](../articles/embeddings.md)
- [Model evaluation practice](../articles/model-evaluation-practice.md)
- [Vector search](../articles/vector-search.md)

## Sources and References

National Institute of Standards and Technology. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)* (NIST AI 100-1). https://doi.org/10.6028/NIST.AI.100-1

NIST. (n.d.). *NIST/SEMATECH e-handbook of statistical methods*. https://www.itl.nist.gov/div898/handbook/

scikit-learn developers. (n.d.-a). *Metrics and scoring: Quantifying the quality of predictions*. https://scikit-learn.org/stable/modules/model_evaluation.html

scikit-learn developers. (n.d.-b). *Probability calibration*. https://scikit-learn.org/stable/modules/calibration.html

## About the Author

Wiki of Ohara Editorial is the editorial byline recorded for this revision. No individual author identity or professional credentials were established from the available page and repository history. Independent technical and visual review remains pending.
