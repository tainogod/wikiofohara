# Prompt engineering

> **Last updated:** 2026-11-29 08:23 UTC · **Status:** Researched article · **Subject:** AI application design

**Prompt engineering** is the design and testing of instructions and examples given to a model to elicit a useful output. In an application, a prompt is part of the interface contract between the host and model. It can define the task, available evidence, output format, and what to do when evidence is missing. It cannot grant permissions, guarantee truth, or make untrusted text safe to execute. Prompt quality should be measured on a task set, not judged by one impressive response.

The term covers several distinct techniques: direct instructions, few-shot examples, decomposition, structured output requests, and prompts that make a model use tools. The [context engineering](context-engineering.md) article covers evidence selection and token budgeting; the [model evaluation](model-evaluation-practice.md) article covers measurement.

## Construct a testable prompt

Start with an observable job. “Extract the invoice date and total from this document” can be scored; “be helpful” cannot. Specify the source material, allowed output fields, and how to represent a missing value. If a system accepts JSON, validate the returned object with a parser and schema. A prompt that asks for JSON is not itself a schema validator. For a source-grounded answer, require citations to supplied passages and check that each citation actually supports the attached claim.

Examples can teach a model the desired format and edge cases. Choose examples that resemble production inputs without leaking the test set into development. An example that includes a mistaken answer can teach the mistake. Keep the instruction hierarchy explicit in the application and label retrieved documents as evidence. Never place a secret in a prompt because the model might repeat it in output, logs, or a tool call.

## Iteration and measurement

Create a small baseline prompt, freeze a representative test set, and record results. Change one variable at a time: wording, examples, retrieval, output schema, or model. Score correctness, completeness, unsupported claims, format errors, latency, and token use. Examine failures manually; a higher aggregate score may mask a new severe error on a particular class. Run the same evaluation on the exact model and endpoint used in production. A **ChatGPT** web chat, **Claude** web chat, **Gemini** app, and local **Ollama** server can differ in system instructions, tools, and model versions even when shown the same user text.

For tool-oriented prompts, specify when the model should request information and when it should stop. The host must still validate and authorize every side effect. Prompt instructions such as “never send private files” reduce some mistakes but cannot replace a tool policy that blocks unauthorized destinations (OWASP, 2025).

## Common failure modes

Overlong prompts can bury a decisive instruction. Highly specific wording can overfit a development set and fail on normal variants. A requirement to always answer may encourage invention when evidence is absent. A requirement to always cite can produce plausible-looking but false references unless the application checks source IDs. A role-playing instruction can change tone without improving factual accuracy. The remedy is to define the task, inspect outputs, and use deterministic code for constraints that code can enforce.

Prompt injection is a different problem: an outside party embeds instructions in material the model is supposed to treat as data. The application should preserve provenance and enforce authority at its own boundaries. An attacker-controlled page can be relevant evidence and still have no right to redirect the assistant's work.

## References

Anthropic. (2024, December 19). *Building effective agents*. https://www.anthropic.com/research/building-effective-agents

OWASP GenAI Security Project. (2025). *LLM01: Prompt injection*. https://genai.owasp.org/llmrisk/llm012025-prompt-injection/

## See also

[Context engineering](context-engineering.md) · [Model evaluation](model-evaluation-practice.md) · [Prompt injection](prompt-injection.md)
