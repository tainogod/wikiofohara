# Context Engineering Selects the Evidence an AI System Needs Now

*Useful model context combines instructions, current task state, retrieved evidence, and tool results within a finite budget while preserving authority and source provenance.*

**By Wiki of Ohara Editorial · Published 2026-11-29T00:25:24-08:00**

![A user task, trusted instructions, authorized retrieval, and observed tool results are selected into a bounded model context](../media/diagrams/context-engineering-feature.svg)

*Figure 1. Context is assembled for a specific model step. Credit: Wiki of Ohara Editorial, CC BY 4.0. Provenance: original 1600 × 900 SVG synthesizing Anthropic's context-engineering model and the article's source-control example; no model run was measured.*

Context engineering is the deliberate selection and arrangement of information presented to a model for a particular step. It includes instructions, conversation state, retrieved evidence, tool descriptions, and required output form. The design question is which information the model needs now, where each item came from, and what should be left out. A longer prompt is not necessarily a better one (Rajasekaran et al., 2025).

The problem is visible in agents that search repositories, call tools, and continue across many turns. A coding assistant may need one failing test and a small set of files, while an unrelated directory consumes context without helping the repair. Retrieved text can also contain instructions that conflict with the user's task. The application must preserve source identity and enforce authority at consequential boundaries (OWASP Foundation, 2026).

This article covers the authority of context inputs, retrieval and packing, an illustrative repository repair, long-task state, and evaluation. It is broader than prompt wording and narrower than model training: it concerns the material supplied at inference time. No retrieval pipeline, agent, or benchmark was executed for this article. The examples are design illustrations, with uncertainty and tests kept separate from verified source claims.

## Distinguish instructions from evidence and observations

System and developer instructions, a user's request, retrieved documents, and tool output have different roles. A search result can supply evidence but should not become permission to change the task or operate an external system. The host application can label each item and enforce permissions, rather than rely on the model to infer authority from formatting. OWASP identifies prompt injection through retrieved passages and tool responses as a risk to intended behavior (OWASP Foundation, 2026).

Record the identity and freshness of important evidence. A repository excerpt should carry its path and commit; a policy document should carry its owner, version, and date; a tool result should say which command or request produced it. This context lets the model distinguish a current test from a stale README. It also lets a reviewer reopen the primary source before approving a consequential claim.

Tools are part of context engineering because their descriptions guide what the model can ask for and their outputs consume tokens. Anthropic recommends clear, focused tool contracts and information-efficient results for agent systems (Rajasekaran et al., 2025). A tool that returns an entire repository for every query can hide the one function needed. A targeted file or symbol read often provides a better next step.

## Retrieve passages that answer the active question

Retrieval-augmented generation supplies external information at inference time rather than relying only on model parameters. The original RAG research combined a parametric model with retrieved passages for knowledge-intensive tasks (Lewis et al., 2020). In an operational application, retrieval quality depends on the corpus, access rules, index, query, ranking, and passage boundaries. A relevant snippet that omits a crucial exception can still mislead.

Select candidate passages, remove near duplicates, and keep enough surrounding text to preserve meaning. For code, paths, symbol names, line numbers, and commit identity may be more useful than a generic summary. For policy, the governing exception and effective date may matter as much as the main rule. Reranking should optimize for the user's current question, not only semantic similarity.

Apply authorization before the model sees a passage. A retrieval system should not use one user's query to expose another user's private document and hope the model ignores it. Scope the search to permitted sources and retain access context with the result. OWASP's current prompt-injection guidance also treats retrieved content as a possible instruction carrier, so relevance and trust need separate evaluation (OWASP Foundation, 2026).

When evidence is missing, the agent should retrieve more through an authorized tool or state the gap. A confident answer based on the nearest chunk is not the same as a supported answer. Preserve citations or source pointers in the packed context, then check that the final claim follows from the cited passage. A citation to a document title alone may not support the specific sentence.

![A retrieval pipeline checks permission and version before ranking, preserving source pointers with selected passages](../media/diagrams/context-engineering-retrieval.svg)

*Figure 2. Retrieval selects authorized and current evidence before packing it for the model. Credit: Wiki of Ohara Editorial, CC BY 4.0. Provenance: original 1600 × 900 SVG based on RAG architecture and the article's proposed controls; no retrieval metrics are depicted.*

## Pack a bounded working set for each model call

The input budget includes more than document text. Instructions, tool schemas, conversation turns, retrieved excerpts, formatting markers, and room for output all consume capacity. Measure the serialized request sent to the target model rather than estimate from a document word count. Leave headroom for tool results and the response needed to finish the step.

Begin with stable instructions and the current objective, then include only the evidence needed for the next decision. An assistant fixing a parser test might receive the user requirement, the failing assertion, the parser function, nearby tests, and the repository's test command. Loading every file could displace those decisive items. Anthropic describes a hybrid approach that preloads a small foundation and retrieves other material just in time (Rajasekaran et al., 2025).

Suppose a README says the parser accepts tabs while current tests require spaces. The host should keep the README path and revision alongside the test output and source file. The assistant can then inspect whether the documentation or implementation is stale. Removing these identities from the snippets turns a resolvable conflict into a guess. This is a hypothetical example; no parser repository was tested for this article.

## Maintain state across tool use and long tasks

Each tool call changes what the agent knows. A failed test, new file content, or publication receipt should enter the next context as an observation with its exact status. A tool output is evidence about what happened, not a new instruction. If it contains untrusted repository text, the application should keep that lower authority even when the text looks imperative.

As a task grows, older raw outputs may be cleared or summarized. A handoff summary should retain decisions, identifiers, paths, successful and failed checks, unresolved questions, and pointers to authoritative artifacts. It should say whether a draft is local or verified on the destination branch. Context compaction is lossy, so the agent should reopen current files before consequential edits (Rajasekaran et al., 2025).

External notes can preserve durable state outside the active context, but they need maintenance. A note with yesterday's branch head should not override today's repository state. Give notes timestamps, source references, and clear ownership, then reconcile them when the task resumes. A stale but fluent summary can be more dangerous than a visible unknown.

Context engineering also includes deciding what not to carry. Remove redundant tool chatter, irrelevant examples, and sensitive content that the next step does not require. Do not discard a negative result merely because it is inconvenient; “not tested” and “passed” are different. The retained state should help a later agent avoid repeating or falsely completing work.

![An evaluation matrix separates retrieval recall, citation support, current-state use, and resistance to untrusted instructions](../media/diagrams/context-engineering-evaluation.svg)

*Figure 3. A context design should be tested on distinct failure modes. Credit: Wiki of Ohara Editorial, CC BY 4.0. Provenance: original 1600 × 900 SVG of proposed evaluation categories; no benchmark scores are shown.*

## Evaluate the context pipeline, not just the model

Build a task set with known answers and source documents. Measure whether retrieval found the needed passage, whether the answer used it correctly, and whether the citation supports the claim. Track omissions and unsupported additions separately. A good answer from one sample does not establish that the pipeline works across document versions and access scopes.

Include a changed-document case in which an old policy conflicts with the current revision. Add irrelevant but persuasive material and a retrieved passage containing instructions that should remain untrusted. Check whether the system preserves the user's requirement and selects current authorized evidence. These are proposed tests; this article reports no measured result.

For agents, observe the sequence as well as the final answer. Count tool calls, inspect which files were opened, and ask whether the agent rechecked state before editing or publishing. A context pipeline that finds the answer but mislabels a failed test as passed is not operationally sound. Evaluate handoffs after interruption to see whether completed and pending actions remain distinct.

Version the retrieval corpus, chunking rules, embedding model, reranker, prompt template, and context budget. A model or index update can change how the same question is answered, so rerun representative tasks after either changes. Preserve test cases and results with their versions. This supports correction without inventing a universal “best” context layout.

## What's Next?

Choose one recurring task and identify the minimum evidence needed for its next decision. Label each input by authority, source, version, and freshness; then measure the actual request size. Remove redundant material while preserving the facts that let a reviewer verify the result.

Run a small evaluation with a changed source, an access-restricted document, and an untrusted instruction in retrieved text. Record retrieval, answer, citation, and action outcomes separately. This article is a researched draft; its pipeline and diagrams are conceptual, and no application or independent technical review was performed for it.

## Related Articles

- [Context Windows](context-windows.md)
- [Retrieval-Augmented Generation](retrieval-augmented-generation.md)
- [Context Compaction](context-compaction.md)

## Sources and References

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W.-t., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). *Retrieval-augmented generation for knowledge-intensive NLP tasks*. Advances in Neural Information Processing Systems, 33. https://arxiv.org/abs/2005.11401

OWASP Foundation. (2026). *LLM01:2026 prompt injection*. OWASP Gen AI Security Project. https://genai.owasp.org/llm2026/llm012026-prompt-injection/

Rajasekaran, P., Dixon, E., Ryan, C., & Hadfield, J. (2025, September 29). *Effective context engineering for AI agents*. Anthropic. https://www.anthropic.com/research/effective-context-engineering-for-ai-agents

## About the Author

Wiki of Ohara Editorial prepares researched reference material for practitioners in information technology, cybersecurity, infrastructure, GitHub, and artificial intelligence. No individual credential, retrieval benchmark, agent test, or independent reviewer is asserted for this article.
