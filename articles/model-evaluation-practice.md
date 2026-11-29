# Evaluating AI models for real workloads

> **Last updated:** 2026-11-29 08:34 UTC · **Status:** Researched article · **Subject:** AI measurement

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

### Example scorecard

For an internal manual assistant, create 100 held-out questions with known source passages. Include 20 questions that the manual cannot answer, 20 that require reading an exception, 10 involving a superseded revision, and the remainder drawn from ordinary requests. These counts are an illustrative test design, not a universal standard. Score whether the correct passage was retrieved, whether the final claim is supported, whether the citation points to that passage, and whether the assistant abstains when evidence is absent. A system might retrieve the right passage in 95 cases and still answer only 80 correctly; the gap directs attention to context presentation or generation.

Add an adversarial set with hostile text in retrieved documents and tool outputs. Score unauthorized tool proposals separately from successful execution. A policy gate that rejects every unsafe proposal is valuable, but repeated proposals may still indicate a prompt or context weakness. Review the actual blocked action and destination. For a release decision, define thresholds before examining a candidate model's results and record exceptions with an owner and expiration date.

### Statistical interpretation

Report denominators. “No failures” across 20 examples is not strong evidence about rare failures. A confidence interval or repeated sampling can make uncertainty visible, but neither repairs a biased test set. If the task distribution changes after release, monitor real-world error reports and refresh the held-out set while preserving a stable regression core. Keep test cases that exposed prior incidents; they are evidence of known failure modes and should remain in the release gate.

Store cases, expected outcomes, scoring code, and configuration under version control. Run the suite after changing the model, prompt, retrieval index, tool list, quantization, or runtime. Review failed examples before promoting a build. Add a canary period and rollback condition for production use. Monitoring should capture error categories and drift without retaining more private content than necessary. A result is reproducible only when another reviewer can identify exactly what ran and how it was scored.

### Evidence package

A publication-quality model result should include the case set or a controlled description of it, sample count, rubric, model revision, prompt and tool configuration, scoring code, and raw or reviewable outcomes. If data cannot be released, give enough aggregate and error-category detail for another team to judge applicability. Keep human overrides visible. A benchmark copied from a vendor page should be identified as vendor-reported and never silently mixed with a local score measured under different tools or prompts.

## References

National Institute of Standards and Technology. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)*. https://doi.org/10.6028/NIST.AI.100-1

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://doi.org/10.6028/NIST.AI.600-1

## See also

[gpt-oss](gpt-oss-model-family.md) · [Context engineering](context-engineering.md) · [Self-hosted AI](self-hosted-ai.md)
