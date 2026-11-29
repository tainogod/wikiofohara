# Evaluating AI systems

> **Last updated:** 2026-11-29 11:08 UTC

An evaluation is a repeatable test of whether a system meets a defined need. Start with the real task and the cost of failure.

- Include common, difficult, ambiguous, and out-of-scope inputs.
- Keep a held-out set separate from prompt and model tuning.
- Record expected behavior or a scoring rubric, not just preferred wording.
- Include relevant safety, privacy, and security cases.
- Track versions of prompts, models, retrieval data, and tools.

For classification, examine precision, recall, calibration, and subgroup errors. For generation, use task-specific rubrics and human review where automatic scores are weak. For tool-using systems, measure action validity, permission compliance, and failure recovery. Track cost and latency alongside quality.

A benchmark score is evidence for that benchmark, not proof of production behavior. Test realistic workflows and monitor outcomes after release.

## Define the decision

Evaluation begins with a product decision: whether to deploy a model, change a prompt, replace a retriever, or grant an agent another tool. Define what result would justify that decision before examining scores. For a question-answering system, the key outcomes may be supported answers, correct citations, and appropriate abstention. For a coding assistant, they may be functional patches, tests, maintainability, and security. A generic knowledge score cannot answer either question by itself. The [model evaluation practice](../articles/model-evaluation-practice.md) article gives a detailed protocol.

## Construct the test set

Sample real tasks with permission to use them, remove private information where necessary, and preserve the structure that makes them difficult. Include routine cases, rare but consequential failures, ambiguous requests, and inputs for which the correct response is to ask for more information. Keep a development set for prompt iteration and a held-out set for the release decision. For a time-sensitive system, include recent examples that were not present when the model or index was built.

Each case needs an expected result or a rubric. Exact-answer tasks can be scored automatically when the answer format is constrained. Open-ended answers often require a human rubric that distinguishes correctness, completeness, and unsupported claims. If an AI judge is used, measure its agreement with human reviewers and inspect where it fails. A fluent answer can receive a high stylistic score while citing the wrong source.

## Compare systems fairly

Record model revision, prompt, temperature or sampling settings, tool access, retrieval corpus, quantization, context limit, and serving endpoint. Two systems cannot be fairly compared if one has web access and the other does not unless tool access is part of the question being tested. Report denominators and error categories, not only a single average. A 95% success rate across 20 cases represents one failure and substantial uncertainty; it does not establish reliability for a high-impact process.

Measure operational performance alongside quality: latency, throughput, cost per completed task, human correction time, and resource use. For an agent, record tool-call count, retries, side effects, and interventions. A model that answers faster but repeatedly needs a human to correct citations may increase total work.

## Release and monitoring

Define a gate that includes task quality and unacceptable failure types. Run the same suite after changing weights, runtime, prompt, retrieval, tools, or access rules. Preserve cases from prior incidents as regressions. In production, monitor outcomes and user corrections while respecting privacy and retention policy. A distribution shift can invalidate a prior score. When performance degrades, compare source data, input patterns, and configuration before assuming the base model is at fault (NIST, 2023, 2024).

## A worked comparison

Suppose a team compares two models for extracting invoice totals. Use the same 200 held-out invoices and the same OCR output for both. Score exact total, currency, and abstention on unreadable documents separately. Inspect failures by document type, scan quality, and language. Record processing time and human correction time. If Model B has a slightly higher exact-match score but fails on high-value invoices, the aggregate number is not the complete decision. Define how the system routes uncertain cases for review and test that route with actual users. The final report should include the examples that drove the release choice, not only the winner's average.

## Citation and provenance test

For every answer in a source-grounded test, record the exact document revision the system retrieved. A citation is correct only if that passage supports the associated claim. Count missing citations, citations to obsolete versions, and cases where the right source was retrieved but ignored. These categories lead to different fixes: ingestion, ranking, context presentation, or answer generation. A model that quotes a source title without the supporting passage has not passed a grounding test.

## References

National Institute of Standards and Technology. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)*. https://doi.org/10.6028/NIST.AI.100-1

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://doi.org/10.6028/NIST.AI.600-1

[← Index](../README.md) · [Advanced concepts →](advanced-concepts.md)
