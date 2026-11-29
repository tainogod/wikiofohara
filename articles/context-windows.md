# Context windows in language models

> **Last updated:** 2026-11-29 08:34 UTC · **Status:** Researched article · **Subject:** Model inference

A model's **context window** is the maximum sequence of tokens it can process in one invocation under a specified configuration. It may include system and user messages, retrieved passages, tool descriptions, previous assistant output, and space reserved for the next response. The limit is measured in tokens, not words or characters. A published 128K-token capacity does not mean the application can always send 128K input tokens and also receive a long output. Runtime and endpoint limits may be lower than the model's architectural maximum.

The number is only one aspect of long-context performance. A model can accept a long sequence while failing to use a small fact buried in the middle. Liu et al. (2024) found position-related degradation in long-context question answering. Application teams should test retrieval and answer quality at the lengths they actually use, rather than infer reliability from the stated token limit.

## What occupies the window

A chat application serializes roles and content into model-specific tokens. Tool schemas and system instructions consume capacity before the user supplies a document. A coding agent may add file excerpts, test output, and earlier reasoning. A retrieval application may place several chunks with citations in the same request. The serving runtime must also reserve room for generated output, and some models allocate tokens to intermediate reasoning. Count with the exact tokenizer and template used by the target checkpoint. A rough words-to-tokens conversion can be wrong for code, non-English text, or structured data.

## Computational cost

Long input increases prefill work and often the memory consumed by the KV cache. The exact cost depends on architecture, attention pattern, precision, batch size, and serving implementation. With concurrent users, each active sequence can add cache pressure. The [gpt-oss](gpt-oss-model-family.md) profile describes a 131,072-token native limit; that specification alone does not say whether a 16 GB host can sustain multiple requests at that length. Measure maximum stable input length and latency on the deployed hardware.

## Managing long tasks

Use retrieval to select relevant evidence, keeping source location and revision. Summarize earlier state when necessary, but retain links to the underlying record because a summary can omit an exception. For code, load the files and line ranges implicated by the task and tests. For policy or legal documents, preserve enough surrounding text to avoid severing conditions from rules. If a document exceeds the window, process it in sections and consolidate claims with traceable references.

Some systems use a sliding window, sparse attention, or external memory. Those approaches change the accessible information and its cost; they do not create perfect memory. A long-running agent should periodically re-read authoritative files or tool state before a consequential action. See [context engineering](context-engineering.md) and [AI agents](ai-agents.md).

## Evaluation protocol

### Truncation as a product failure

Suppose an internal policy assistant receives a 70,000-token policy bundle and a question about a clause near the end. The client library may reserve output tokens, add tool schemas, and silently trim older messages. The model then answers from a clause it can see, but the user has no indication that the governing exception was removed. The fix begins with instrumentation: count tokens after serialization, record which sources were included, and reject or explicitly restructure a request that exceeds the configured budget. A plausible answer after silent truncation is more dangerous than an explicit “document too long” error.

The system can split the bundle into sections, retrieve relevant passages, and retain stable section IDs. It can ask the model to identify which clauses support the answer, then verify those IDs in application code. This process trades extra retrieval work for traceability. It also creates new failure cases: an index may omit a clause, a chunk boundary may sever a condition, or an old revision may outrank a current one. A long context window and a good retrieval pipeline are complementary tools; neither alone establishes correctness.

### Output reservation

When measuring capacity, include the maximum response length and any model-specific reasoning tokens. A 128K context does not mean an application should send 128K tokens of source text. Set an input budget that leaves room for the answer and system overhead. Test whether the server rejects excess input, truncates it, or changes the requested output cap. These behaviors are runtime-specific and should be recorded for the deployed endpoint.

Place answer-bearing evidence near the beginning, middle, and end of otherwise comparable long inputs. Measure answer correctness and citation precision at each position. Repeat with realistic distractors and changed documents. Record input token count, output tokens, latency, memory, truncation behavior, and model settings. If a request is silently truncated by the client, a plausible answer can conceal missing evidence.

### Operational limit record

Document four separate limits: the model's published context, the server's configured context, the client library's request cap, and the application's own input budget. They may differ. Test an over-limit request and record whether it fails, truncates, or silently changes the output allowance. A production monitor should report the serialized token count and truncation decision with a request ID. This evidence makes a wrong answer diagnosable instead of leaving operators to guess whether the model saw the relevant passage.

## References

Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., & Liang, P. (2024). *Lost in the middle: How language models use long contexts*. Transactions of the Association for Computational Linguistics, 12, 157–173. https://doi.org/10.1162/tacl_a_00638

OpenAI. (2025). *gpt-oss-120b & gpt-oss-20b model card*. https://deploymentsafety.openai.com/gpt-oss/architecture

## See also

[Context engineering](context-engineering.md) · [Inference performance](inference-performance.md) · [RAG](retrieval-augmented-generation.md)
