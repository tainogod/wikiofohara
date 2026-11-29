# Context engineering

> **Last updated:** 2026-11-29 08:23 UTC · **Status:** Researched article · **Subject:** AI application design

**Context engineering** is the design of the information a model receives for a particular step. It includes instructions, conversation state, retrieved evidence, tool descriptions, and output requirements. The practical question is which information the model needs now, where it came from, and how to fit it within a finite context window. A long prompt is not necessarily a good context. Irrelevant material consumes tokens, can hide important evidence, and expands the surface for prompt injection (Anthropic, 2025).

Context engineering becomes especially visible in agents. A coding assistant may need a repository map, the relevant files, a failing test, and a user requirement. Supplying the entire repository is often impossible and can be less useful than finding the right few files. The [context windows](context-windows.md), [retrieval-augmented generation](retrieval-augmented-generation.md), and [AI agents](ai-agents.md) articles explain the underlying constraints.

## Context as a bounded working set

The model sees tokens, not a filesystem or database unless tools expose them. The application must choose what to include. Separate durable instructions from task-specific facts. Record the source and freshness of each retrieved item. A statement from a system owner, a user request, a repository comment, and a web search snippet have different authority. A model may nevertheless respond to all of them as instructions, so authority must be enforced by application code at consequential boundaries.

One workable design begins with a short task specification and tool descriptions. The agent retrieves files just in time, reads only relevant ranges, and summarizes earlier observations when context becomes crowded. Anthropic describes this combination of preloaded instructions and on-demand retrieval for coding agents (Anthropic, 2025). The summary must be checked against authoritative files when a detail is consequential; summarization can omit a caveat or merge two versions of a fact.

## Retrieval and packing

A retrieval pipeline selects candidates, reranks them, deduplicates near-identical passages, and packs evidence into the prompt. Relevance is only one criterion. The application should also check user permissions, document version, source quality, and whether the passage has enough surrounding text to preserve meaning. A chunk cut from the middle of a policy can reverse an exception. For a code task, file path, symbol name, line numbers, and current commit often matter more than a generic prose summary.

The ordering and presentation of context can affect output. Use clear source labels and preserve citations. Keep untrusted excerpts visually and structurally distinct from instructions. Do not claim that delimiters alone create a security boundary. When a task needs facts that were not retrieved, the model should say which evidence is missing or call an authorized tool to get it.

## Evaluation

Test context engineering independently from the base model. Build questions with known answers and known source documents. Measure retrieval recall, answer correctness, citation precision, and the rate of unsupported claims. Include a changed-document test to see whether the system uses the latest revision. Include irrelevant but persuasive material to see whether it distracts the model. For an agent, also measure how many tool calls and tokens it uses before finding the needed evidence.

Context changes should be versioned like code. Record chunking rules, embedding model, reranker, maximum token budget, prompt template, and source corpus revision. A model upgrade can change how well the same packed context is used, so rerun the task set after changing either component.

## References

Anthropic. (2025). *Effective context engineering for AI agents*. https://www.anthropic.com/research/effective-context-engineering-for-ai-agents

Lewis, P., et al. (2020). *Retrieval-augmented generation for knowledge-intensive NLP tasks*. arXiv. https://arxiv.org/abs/2005.11401

## See also

[Context windows](context-windows.md) · [Prompt engineering](prompt-engineering.md) · [RAG security](rag-security.md)
