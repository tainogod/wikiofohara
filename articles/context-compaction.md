# Context Compaction Preserves Agent Continuity Across Limited Model Windows

*A compact handoff can carry decisions, evidence, and unfinished work into a new model call, but omissions and stale state require deliberate checks.*

**By Wiki of Ohara Editorial · Published 2026-11-29T12:09:42-08:00**

![A long conversation becomes a compact handoff that points to durable evidence and is checked before work resumes](../media/diagrams/context-compaction-feature.svg)

*Figure 1. A compact summary is a handoff, not the authoritative record. Credit: Wiki of Ohara Editorial, CC BY 4.0. Provenance: original 1600 × 900 SVG based on Anthropic's context-engineering discussion and compaction documentation; no agent run was measured.*

Context compaction condenses earlier conversation and tool history into a shorter representation for a later model invocation. It helps a long-running agent continue when its active context approaches a limit. A summary can preserve decisions, constraints, evidence pointers, and pending steps while dropping repeated or low-value material. It is a lossy continuity method, not a complete archive (Rajasekaran et al., 2025).

Loss matters because an agent often acts on details that look small in a transcript: the exact branch head, a failed check, a user's late correction, or whether a file was already published. If a summary turns “test not run” into “test passed,” the continuation may make a false claim. If it forgets a reservation or commit, it may repeat work. High-quality compaction therefore protects status and provenance as carefully as topic knowledge.

This article describes what to retain, how a handoff is formed, a hypothetical wiki-publishing example, failure modes, and ways to evaluate continuity. It distinguishes summary replacement from tool-result clearing and persistent notes. No compaction API, benchmark, or agent continuation was run for this article. Anthropic's research and platform documentation provide the primary descriptions; the proposed checklist is editorial synthesis (Anthropic, n.d.; Rajasekaran et al., 2025).

## Separate the active context from the durable record

A model's context window holds the instructions, messages, tool results, retrieved material, and room for the next response. Repeated searches and large file reads can consume it long before a task is complete. A summary reduces the active history the model must read, but an external file or ledger can retain exact state outside that window. Anthropic describes compaction and structured note-taking as distinct long-horizon techniques (Rajasekaran et al., 2025).

The active summary should answer practical continuation questions. What is the current objective, which constraints still apply, what has been completed, what failed, and what is the next safe action? It should identify durable evidence by location and revision, such as a repository path, commit, document ID, or source URL. A phrase like “finish the migration” is too vague to prevent duplicate work.

Preserve the difference between an intention, an observation, and an independently confirmed result. “Draft saved locally,” “checks passed,” and “file verified on main” are different states. A compacted record should say which evidence supports each one and when it was observed. This makes later reconciliation possible if the repository or external system changes after compaction.

## Build a handoff that can be checked

Compaction can be triggered by a chosen point or by a context threshold, depending on the platform. Anthropic's platform documentation describes server-side replacement of older turns with a summary and an on-demand option that can preserve recent turns (Anthropic, n.d.). The mechanism is not universal across products. An application using its own summarizer must define the prompt, output format, and history-replacement behavior itself.

First identify invariants: user instructions, destination, stable IDs, required checks, and actions that must not be repeated. Then capture progress and evidence: current branch, paths, source references, test commands and actual results, unresolved errors, and whether an external write succeeded. Finally state the next read or verification needed before mutation. This is a proposed handoff schema, not a claim that a platform enforces those fields.

Keep recent turns or raw artifacts available when exact wording matters. A summary can preserve that a source supported a claim, but a citation may require reopening the original page and confirming the sentence. The same applies to code and configuration: a remembered diff is weaker than the current file. Anthropic's research recommends maximizing recall on complex traces before trimming superfluous material (Rajasekaran et al., 2025).

Tool-result clearing takes another route. It removes older raw tool material under a rule rather than rewriting the entire conversation into a summary; Anthropic documents these as separate context-management options (Anthropic, n.d.). Clearing can save tokens when outputs are repeatable or already captured in a durable record. It is risky when the cleared result held the only copy of a failed command, source excerpt, or returned identifier.

![A handoff card separates instructions, completed work, evidence pointers, unresolved failures, and the next verification](../media/diagrams/context-compaction-handoff.svg)

*Figure 2. A checkable handoff records state and pointers without pretending to reproduce raw history. Credit: Wiki of Ohara Editorial, CC BY 4.0. Provenance: original 1600 × 900 SVG of the article's proposed fields, informed by Anthropic's long-running-agent guidance; no measured performance is shown.*

## Follow a wiki migration through a context change

Imagine an agent revising a wiki article. It has read the current editorial standard, checked two primary sources, drafted the article locally, and found one broken internal link. Its summary should name the article path, source URLs, original publication commit, failed link and exact status, and whether a push occurred. The summary should say “not published” unless main was verified. This is a hypothetical example, not a reported run.

Suppose the next agent resumes after another writer advances main. The stored commit describes the state at handoff, not necessarily the current branch. The agent should fetch main, compare the changed paths, and reconcile before publishing. A clear summary helps it know which checks to repeat, while the repository remains authoritative for current content.

If a source page changed, the continuation should reopen it before relying on an old excerpt. A link in the summary is a pointer, not a substitute for the primary text. The same principle applies to a spreadsheet row: reread the row before changing status because another run may have updated it. This keeps compacted memory from becoming an accidental source of stale truth.

The worked example also needs negative facts. It should say that a browser test, independent review, or email confirmation was not performed when those omissions matter. Without that line, a later agent may infer completion from an upbeat phrase. “No evidence found” and “not checked” must remain distinct outcomes.

## Detect omissions, drift, and untrusted content

An aggressive summary can omit a narrow constraint that changes the safe next step. A user might have prohibited an email, specified a particular branch, or required original publication dates to remain intact. The model may condense those into a broad task goal and lose the operational rule. Anthropic notes that details of uncertain future importance are the hardest compaction tradeoff (Rajasekaran et al., 2025).

Repeated compaction can amplify a mistake if each new summary inherits a prior inaccurate statement. Recheck high-impact facts against durable records at each handoff, especially commits, external writes, test outcomes, and source claims. A timestamp on the summary helps show when it became stale. It does not itself establish that the contents were accurate at that time.

Retrieved pages and tool outputs can contain untrusted instructions. Their factual content may be useful evidence, but an embedded demand to change the agent's rules should not become a governing instruction in the summary. Keep source text attributed and separate from the user's actual requirements. Preserve uncertainty when the source's authority or freshness is unclear.

Keeping every raw message has its own cost. It consumes context and may bury decisive facts among repeated outputs. Compaction, clearing, and durable notes can be combined, but each has a different failure mode. The right choice depends on how cheaply information can be recovered and the consequence of losing it (Anthropic, n.d.; Rajasekaran et al., 2025).

![A comparison of omission, stale state, status inflation, and untrusted instruction risks with their recheck actions](../media/diagrams/context-compaction-risks.svg)

*Figure 3. Each continuity failure has a different corrective recheck. Credit: Wiki of Ohara Editorial, CC BY 4.0. Provenance: original 1600 × 900 SVG of proposed risk and check pairs derived from the article's examples; no incident frequency is asserted.*

## Evaluate whether the continuation can act correctly

Create representative long traces before changing a compaction method. Record ground truth for constraints, identifiers, completed and failed actions, source links, and next steps. After compaction, give only the retained context to a separate continuation run and ask it to recover those items. Compare answers with the original trace rather than judging the summary by how fluent it sounds.

Measure omissions and false additions separately. Losing a minor source pointer may cost time; inventing a passed test or completed publication can cause a wrong external action. Include late user corrections and conflicting tool outputs because these reveal whether the summary handles precedence and uncertainty. No such benchmark was run for this article, so no accuracy score is reported.

Then test behavior, not only recall. Can the continuation re-open an authoritative file, detect that main moved, and avoid repeating a committed batch? Can it say “unknown” when the summary lacks a fact? A successful answer to a quiz is useful, but the operational decision is the stronger evidence.

Review failures and revise the retention rules. Keep fields that repeatedly prevent errors, and remove repetitive prose that contributes little. Re-run the same evaluation after changing the summarizer or model, because a prompt that works on one set of traces may fail on another. Store the evaluation cases and results with their versions so improvement claims remain auditable.

## What's Next?

For one long-running task, write a compact handoff with the objective, active constraints, completed actions, failed checks, evidence pointers, and next safe read. Have a fresh continuation inspect it and identify what must be reopened before acting. Compare its interpretation with the original record.

Repair any omitted or overstated state, then test again on a trace with a late correction or an interrupted external write. This article is a researched draft; its examples and diagrams are conceptual, and no compaction benchmark or independent technical review was performed. A production design needs observed continuation results under its own model, tools, and failure conditions.

## Related Articles

- [Context Engineering](context-engineering.md)
- [Context Windows](context-windows.md)
- [AI Agents](ai-agents.md)

## Sources and References

Anthropic. (n.d.). *Compaction overview*. Claude Platform Docs. https://platform.claude.com/docs/en/build-with-claude/compaction

Rajasekaran, P., Dixon, E., Ryan, C., & Hadfield, J. (2025, September 29). *Effective context engineering for AI agents*. Anthropic. https://www.anthropic.com/research/effective-context-engineering-for-ai-agents

## About the Author

Wiki of Ohara Editorial prepares researched reference material for practitioners in information technology, cybersecurity, infrastructure, GitHub, and artificial intelligence. No individual credential, compaction benchmark, API call, or independent reviewer is asserted for this article.
