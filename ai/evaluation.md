# Evaluating AI systems

> **Last updated:** 2026-11-29 08:34 UTC

An evaluation is a repeatable test of whether a system meets a defined need. Start with the real task and the cost of failure.

- Include common, difficult, ambiguous, and out-of-scope inputs.
- Keep a held-out set separate from prompt and model tuning.
- Record expected behavior or a scoring rubric, not just preferred wording.
- Include relevant safety, privacy, and security cases.
- Track versions of prompts, models, retrieval data, and tools.

For classification, examine precision, recall, calibration, and subgroup errors. For generation, use task-specific rubrics and human review where automatic scores are weak. For tool-using systems, measure action validity, permission compliance, and failure recovery. Track cost and latency alongside quality.

A benchmark score is evidence for that benchmark, not proof of production behavior. Test realistic workflows and monitor outcomes after release.

[← Index](../README.md) · [Advanced concepts →](advanced-concepts.md)
