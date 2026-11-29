# Evaluating AI models for real workloads

> **Last updated:** 2026-11-29 08:23 UTC · **Status:** Researched article · **Subject:** AI measurement

**Model evaluation** is the process of measuring whether a model and its surrounding application perform an intended task under specified conditions. A benchmark score is one measurement under one protocol. An operational decision requires evidence about the actual task, users, input distribution, model configuration, and consequences of error. NIST's AI Risk Management Framework treats measurement as an ongoing part of risk management, not a one-time leaderboard lookup (NIST, 2023, 2024).

## Define the unit of success

Start with the work product. For a repository assistant, the unit may be a correct patch that passes tests and meets a reviewer rubric. For document question answering, it may be a claim supported by the cited document revision. For extraction, it may be an exact field value with an allowed abstention. State who judges correctness and which mistakes matter most. A model can score well on broad knowledge questions and fail on a narrow regulatory document or an unfamiliar codebase.

Separate **model-level** tests from **system-level** tests. A model may answer a supplied passage correctly, yet a retrieval system may fail to find that passage. A tool-calling model may choose the right action, yet the host may pass the wrong account ID. Test each layer, then test the full task. Record the model revision, endpoint, prompts, context construction, sampling settings, tools, and data snapshot.

## Build a defensible test set

Collect representative cases from real tasks, redact sensitive material, and preserve the important structure. Include easy cases, ambiguous cases, long inputs, unsupported requests, adversarial content, and cases where the correct answer is “insufficient evidence.” Keep development and held-out sets separate. A team that repeatedly edits prompts against the same test items is tuning to the test, even if no model weights change.

For subjective outputs, write a rubric before scoring. Use multiple reviewers for a sample and resolve disagreements. Blind the reviewers to model identity where practical. For automated judges, check agreement with human decisions and inspect systematic errors. Report sample size and uncertainty, especially for rare failures. One failure in ten prompts is weak evidence about a one-in-a-thousand security event.

## Metrics and reporting

Report a vector of measures: task success, unsupported claims, citation accuracy, harmful or unauthorized actions, latency, token use, peak memory, and cost per completed task. Slice results by language, source type, input length, user group, and risk level. A single average can hide the cohort that most needs help. For a local model, include cold-start time and performance at expected concurrency. For a tool-using agent, count retries, tool errors, and human interventions.

Published benchmarks require their conditions. The [gpt-oss model card](gpt-oss-model-family.md) reports different AIME results with and without tools. A fair comparison must align those conditions. The benchmark itself may also be contaminated by pretraining data or become less representative as models are optimized for it. Use public results for screening, then make the final choice on a held-out local workload.

## Regression and release gates

Store cases, expected outcomes, scoring code, and configuration under version control. Run the suite after changing the model, prompt, retrieval index, tool list, quantization, or runtime. Review failed examples before promoting a build. Add a canary period and rollback condition for production use. Monitoring should capture error categories and drift without retaining more private content than necessary. A result is reproducible only when another reviewer can identify exactly what ran and how it was scored.

## References

National Institute of Standards and Technology. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)*. https://doi.org/10.6028/NIST.AI.100-1

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://doi.org/10.6028/NIST.AI.600-1

## See also

[gpt-oss](gpt-oss-model-family.md) · [Context engineering](context-engineering.md) · [Self-hosted AI](self-hosted-ai.md)
