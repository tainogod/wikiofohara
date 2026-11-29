# Context compaction

> **Last updated:** 2026-11-29 20:08 UTC

> **Article status:** Researched draft · **Scope:** summarizing prior agent context so work can continue within a limited model window · **Sources checked:** 2026-11-29 · **Technical review:** pending

**Context compaction** condenses an AI agent's earlier conversation and tool history into a shorter representation that can be carried into a later model invocation. It is a continuity technique for long-running work, not a lossless archive. The central engineering problem is deciding which facts, decisions, constraints, citations, and unfinished actions must survive while removing repeated or low-value material (Rajasekaran et al., 2025).

## Background and terminology

A model's **context window** limits the tokens available for instructions, conversation, retrieved documents, tool results, and new output. An agent that repeatedly searches a repository or reads long files can fill that window before the task ends. **Compaction** summarizes older material and restarts or continues with the summary. **Tool-result clearing** removes old raw tool outputs with less rewriting. **External notes** persist selected state outside the conversation and can be retrieved later. Anthropic describes these as distinct approaches to long-horizon context management (Rajasekaran et al., 2025).

The summary needs more than a vague description of the topic. For a software task, it may need the exact repository branch, affected files, commands already run, test failures, accepted design decisions, and the next safe action. For a research task, it may need source URLs, claim-to-source mapping, unresolved conflicts, and what has not been verified. A summary that says only “work on the bug” can cause the agent to repeat work or reverse a settled decision.

## Mechanism

The system selects a compaction point, gathers the current history, and instructs a summarizer to preserve high-value state. It writes a compact record and supplies that record, together with recent or retrieved details, to the next model call. The continuing agent should treat the summary as a navigational aid and re-open primary files or sources when exact text, current state, or sensitive decisions matter. A durable task log can hold facts that should not depend entirely on a generated summary (Rajasekaran et al., 2025; Anthropic, n.d.).

```mermaid
flowchart TD
  A["Conversation and tool history"] --> B["Select decisions, evidence, and open work"]
  B --> C["Compact summary"]
  C --> D["Next model context"]
  E["Persistent files and source links"] --> D
  D --> F["Recheck exact state before action"]
```

*Figure 1. Original compaction workflow. Alt text: history is distilled into a summary, combined with persistent sources, and checked again before action. Provenance: original diagram informed by Anthropic's context-engineering article and platform documentation.*

## Applications and worked example

Imagine an agent preparing seven wiki articles across several hours. Before compaction, it has reserved topic IDs, checked primary sources, drafted three files, and found one failed link check. A useful summary retains the batch ID, selected topic IDs, exact draft paths, branch head, source links, failed check and its output, and whether any commit was published. It should also state that the remaining four articles have not yet been written. If the agent later sees the summary after another writer has advanced main, it must re-read main and reconcile rather than assuming the stored head is current. This is a hypothetical workflow, not an observed agent run.

The example shows why **status** and **provenance** matter. “Draft complete” is different from “verified on main.” A citation URL is different from an unsourced remembered claim. The compacted record should preserve those distinctions so the next agent action does not turn an intention into a false result.

## Failure modes, tradeoffs, and open questions

Aggressive summaries can omit a small constraint that later becomes decisive. They can also distort a negative finding into a positive one, such as turning “test not run” into “test passed.” Repeated compaction can amplify a mistake if each new summary copies the previous one without checking the source. Untrusted tool output can contaminate a summary if the summarizer treats instructions inside retrieved content as authoritative.

Keeping the entire history avoids some summary loss but increases token use and may make relevant facts harder to find. A practical design separates stable instructions, a durable task ledger, source artifacts, and disposable tool chatter. Sensitive material should not be retained merely because it appeared in a tool result. The right retention policy depends on task risk, privacy obligations, and the cost of reacquiring evidence (Rajasekaran et al., 2025).

## Operational verification

Test a compaction method on representative long traces. Before compacting, create a checklist of decisions, identifiers, constraints, verified results, failed results, and pending actions. After compaction, ask a separate continuation run to answer each item from its retained context and to identify what it must re-open. Compare its answers with the original record, scoring omissions and invented claims separately. Include cases where a user changed a requirement late in the trace and where a tool result contained irrelevant instructions. Repeat the test after changing the compaction prompt or model. These checks are proposed; no benchmark was run for this article. The summary should carry a time and source pointer so a later reader can see when it became stale.

## Related articles

- [Context engineering](context-engineering.md)
- [Context windows](context-windows.md)
- [AI agents](ai-agents.md)

## References

Anthropic. (n.d.). *Compaction overview*. Claude Platform Docs. https://platform.claude.com/docs/en/build-with-claude/compaction

Rajasekaran, P., Dixon, E., Ryan, C., & Hadfield, J. (2025, September 29). *Effective context engineering for AI agents*. Anthropic. https://www.anthropic.com/research/effective-context-engineering-for-ai-agents

## Editorial and verification record

Anthropic's primary context-engineering article and compaction documentation were checked on 2026-11-29. The wiki batch scenario and diagram are original illustrations. No compaction benchmark or API call was run for this article. Markdown and internal links were checked automatically; independent technical review is pending.
