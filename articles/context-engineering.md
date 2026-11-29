# Context engineering

> **Last updated:** 2026-11-29 08:34 UTC · **Status:** Researched article · **Subject:** AI application design

**Context engineering** is the design of the information a model receives for a particular step. It includes instructions, conversation state, retrieved evidence, tool descriptions, and output requirements. The practical question is which information the model needs now, where it came from, and how to fit it within a finite context window. A long prompt is not necessarily a good context. Irrelevant material consumes tokens, can hide important evidence, and expands the surface for prompt injection (Anthropic, 2025).

Context engineering becomes especially visible in agents. A coding assistant may need a repository map, the relevant files, a failing test, and a user requirement. Supplying the entire repository is often impossible and can be less useful than finding the right few files. The [context windows](context-windows.md), [retrieval-augmented generation](retrieval-augmented-generation.md), and [AI agents](ai-agents.md) articles explain the underlying constraints.

## Context as a bounded working set

The model sees tokens, not a filesystem or database unless tools expose them. The application must choose what to include. Separate durable instructions from task-specific facts. Record the source and freshness of each retrieved item. A statement from a system owner, a user request, a repository comment, and a web search snippet have different authority. A model may nevertheless respond to all of them as instructions, so authority must be enforced by application code at consequential boundaries.

One workable design begins with a short task specification and tool descriptions. The agent retrieves files just in time, reads only relevant ranges, and summarizes earlier observations when context becomes crowded. Anthropic describes this combination of preloaded instructions and on-demand retrieval for coding agents (Anthropic, 2025). The summary must be checked against authoritative files when a detail is consequential; summarization can omit a caveat or merge two versions of a fact.

## Retrieval and packing

A retrieval pipeline selects candidates, reranks them, deduplicates near-identical passages, and packs evidence into the prompt. Relevance is only one criterion. The application should also check user permissions, document version, source quality, and whether the passage has enough surrounding text to preserve meaning. A chunk cut from the middle of a policy can reverse an exception. For a code task, file path, symbol name, line numbers, and current commit often matter more than a generic prose summary.

The ordering and presentation of context can affect output. Use clear source labels and preserve citations. Keep untrusted excerpts visually and structurally distinct from instructions. Do not claim that delimiters alone create a security boundary. When a task needs facts that were not retrieved, the model should say which evidence is missing or call an authorized tool to get it.

## Evaluation

### Worked design: repository repair

A user asks an assistant to fix a failing parser test. The assistant first needs the user requirement, test failure, relevant parser files, and the repository's build command. Loading every file in the repository can displace those facts. A practical host starts with a small repository map and permits targeted filename and text searches. When the assistant finds the parser, it reads the exact function and adjacent tests, then runs the failing test. The test output becomes new context; the host should label it as observed tool output, not as a new instruction. If the test prints untrusted file content, that content still has lower authority than the user's request.

Suppose a README says the parser uses tabs while the current tests require spaces. The answer cannot simply choose the most recent passage in the prompt. The assistant should check the current code and test revision, identify the conflict, and report it. Context engineering has to preserve source identity and freshness so the model can make that distinction. An application that strips filenames and dates from chunks loses the evidence needed to resolve the conflict.

### Memory and compaction

Long tasks require pruning. A summary should preserve decisions, unresolved questions, paths, test results, and citations to the underlying artifacts. It should not replace authoritative files. Before editing a file after several steps, the agent should re-read its current contents and confirm the branch or revision. This prevents a stale memory from overriding a new user change. Test a compaction strategy by interrupting a task midway and checking whether the resumed agent can reconstruct the exact state without inventing completed work.

Test context engineering independently from the base model. Build questions with known answers and known source documents. Measure retrieval recall, answer correctness, citation precision, and the rate of unsupported claims. Include a changed-document test to see whether the system uses the latest revision. Include irrelevant but persuasive material to see whether it distracts the model. For an agent, also measure how many tool calls and tokens it uses before finding the needed evidence.

Context changes should be versioned like code. Record chunking rules, embedding model, reranker, maximum token budget, prompt template, and source corpus revision. A model upgrade can change how well the same packed context is used, so rerun the task set after changing either component.

Context budgets should be measured in the serialized request sent to the target model. Tool descriptions, role delimiters, and reserved output space can consume capacity that is invisible in a document word count. Record which passages were omitted and why. If an application chooses a summary over source text, keep the source ID so a later step can verify the summary against the original. This is particularly important when a user asks about an exception or change in policy.

## References

Anthropic. (2025). *Effective context engineering for AI agents*. https://www.anthropic.com/research/effective-context-engineering-for-ai-agents

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W.-t., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). *Retrieval-augmented generation for knowledge-intensive NLP tasks*. Advances in Neural Information Processing Systems, 33. https://arxiv.org/abs/2005.11401

## See also

[Context windows](context-windows.md) · [Prompt engineering](prompt-engineering.md) · [RAG security](rag-security.md)
