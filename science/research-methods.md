# Research methods

> **Last updated:** 2026-11-29 11:08 UTC

A useful technical claim needs a clear question, evidence, and a way for someone else to check it.

## Read a study

1. Identify the question and measured outcome.
2. Inspect the sample, data source, and exclusion rules.
3. Find the baseline and comparison method.
4. Check whether test data was held out and whether experiments were repeated.
5. Read limitations and look for independent replication.
6. Separate the authors' measured result from your intended use.

**Correlation** does not by itself establish causation. An **ablation** removes one component to estimate its contribution. A **confidence interval** describes uncertainty under stated assumptions; it is not a guarantee about every future result.

For AI benchmarks, check contamination, prompt selection, scoring method, cost, and whether tasks resemble production. For security reports, distinguish observed incidents from hypothetical attack paths.

**Practice:** Take one model claim and write the exact evidence that would change your mind.

## Frame a falsifiable question

A research claim should identify a population, intervention or method, comparator, outcome, and conditions. “Model A is better” is too vague. “On this held-out set of 200 repository issues, Model A solved more tasks than Model B under the same tools and budget” can be tested. State how tasks were selected and what counted as solved. Predefine the main outcome where possible, especially when many metrics could be chosen after results are seen.

## Baselines and controls

Compare against a useful baseline, not a deliberately weak one. For retrieval, a keyword search baseline may reveal whether a dense index adds value. For an agent, a fixed workflow may complete the same task with fewer failures. Hold constant prompts, tool permissions, time budgets, and data access when the goal is to compare models. If one condition differs, report it and explain what the comparison can still establish.

## Reproducibility and uncertainty

Record code revision, data snapshot, model ID and revision, preprocessing, prompt, sampling settings, hardware, and scoring rubric. Preserve raw outcomes where licensing and privacy permit. Report denominators and variation across repeated runs. A p-value or confidence interval cannot repair a biased sample or a contaminated test set. Inspect individual failures and subgroup effects; an aggregate gain can hide a serious regression for a small group.

## Source review and ethics

Prefer primary papers, standards, official model cards, and direct incident records for technical claims. A vendor benchmark is a primary source for what that vendor reported, but it is not independent validation of a procurement decision. Respect licenses and data rights, avoid copying source prose, and separate fact from inference. For experiments with user data, document access, consent or other lawful basis, retention, and how results may affect people. An operational evaluation should be repeatable without unnecessarily exposing private records (NIST, 2023).

## Reporting a negative result

If a new model does not outperform the baseline, report the result with the same care as a positive one. State whether the test had enough examples to detect a useful difference, whether the model received the intended inputs, and whether the scoring code was checked. A null result can show that a simpler system is adequate for this workload. Avoid changing the primary metric after viewing results to make an experiment appear successful. Preserve the test configuration and error analysis so another team can learn from the attempt without repeating it.

## Replication package

A useful technical article should identify the question, source evidence, method, results, and limits. If the claim depends on software, publish or preserve the code revision and exact run command. If a dataset is private, describe the sampling frame and access rules without disclosing records. A table should state units and denominators. A diagram should identify which relationships are observed and which are inferred. This makes the work inspectable by another practitioner even when they cannot repeat every experiment.

In an incident analysis, preserve a timeline and distinguish direct evidence, witness report, and analyst inference. If a source later corrects a claim, update the article with the date and reason. An After Action Report should explain how a control failed and what changed afterward. Avoid using a dramatic narrative to fill gaps in the record. Uncertainty is useful information when the available logs do not establish a precise sequence.

## Source independence

Several articles repeating the same vendor announcement do not constitute independent confirmation. Prefer direct documentation for a product's stated behavior and an independent evaluation for real-world performance when available. Check publication and event dates; a later article may summarize an older event. For a benchmark, inspect the model revision and test conditions. For a security bulletin, use the vendor or coordinating authority's advisory and verify the affected versions before naming a fix.

## References

National Institute of Standards and Technology. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)*. https://doi.org/10.6028/NIST.AI.100-1

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://doi.org/10.6028/NIST.AI.600-1

[← Index](../README.md) · [Notable milestones →](../reference/milestones.md)
