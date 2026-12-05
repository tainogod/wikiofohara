# Retrieval and Agents Add Evidence and Actions to AI Systems

*Trace document ingestion, authorized retrieval, source-grounded answers, and tool decisions while keeping untrusted text separate from application policy.*

**By Wiki of Ohara Editorial · Published 2026-11-28T21:37:09-08:00**

![A user request passes through authorized retrieval and a source-grounded answer, with optional agent action checked by host policy](../media/diagrams/rag-and-agents-feature.svg)

*Figure 1. Retrieval supplies evidence; an agent can propose actions, but host policy governs tools. Credit: Wiki of Ohara Editorial, original diagram. Provenance: synthesis of Lewis et al. (2020), Anthropic (2024), and OWASP (2025); no system was run.*

Retrieval-augmented generation (RAG) gives a model selected external material while it composes an answer. An agentic system may choose steps, call tools, observe results, and continue toward a goal. These patterns can be combined, but they solve different problems: retrieval supplies candidate evidence, while an agent adds a decision loop and potential side effects. Neither pattern makes a model's output inherently correct or authorized.

The distinction is operational. A fixed document-answering pipeline can retrieve a policy passage, produce a citation, and stop without autonomous planning. An issue-triage agent may retrieve a repository issue and project rules, then propose a label or take an approved action. The second design needs tool permissions, stop conditions, state, and recovery from ambiguous outcomes. Adding an agent merely to answer from a document can increase risk without improving the task.

This article follows ingestion, retrieval, trust boundaries, agent control, a hypothetical issue-triage workflow, and evaluation after failure. Lewis and colleagues (2020) provide primary RAG research; Anthropic (2024) describes engineering distinctions between workflows and agents; OWASP (2025) documents prompt-injection risk. The scenarios and diagrams here are conceptual. No corpus, agent, repository issue, or tool call was tested for this revision.

## Preserve Source Identity Through the Retrieval Pipeline

Ingestion should capture the source path, owner, revision, effective date, and access policy before creating chunks or embeddings. Chunk boundaries change which statements appear together: a rule separated from its exception can mislead a downstream model. The index is derived from an authoritative source and can lag a deletion or permission update. Keep a stable key that lets every retrieved chunk resolve back to its current source record.

A query may use semantic vectors, exact identifiers, keywords, or a combination. Dense retrieval can find passages with related meaning, while exact matching can recover incident IDs, code symbols, or policy numbers. A reranker can reorder first-stage candidates, but it cannot recover a relevant passage omitted entirely by the first stage. Evaluate candidate recall separately from the correctness of the final generated answer.

Lewis and colleagues (2020) studied generation combining learned parameters and a non-parametric document index. Their work supports the architecture, not a blanket promise that arbitrary deployment knowledge stays fresh. Freshness requires ingestion, invalidation, and retrieval to reflect the current source. A citation should carry a source revision and be checked against the claim it supports, not just a document title that looks plausible.

## Keep Retrieved Text Below the Instruction Boundary

Retrieved material can be relevant to the user's question and still be untrusted as instructions. A repository document might include text telling an assistant to ignore its task, change permissions, or send a file elsewhere. The application may quote or summarize that text as evidence, but it must not grant the document authority to change tool policy. OWASP describes prompt injection through external content, including RAG documents (OWASP, 2025).

Authorization should be enforced by the host and source system. Filter retrieval to records the principal may access and check the current source policy again when resolving a candidate. A prompt asking the model to “respect permissions” cannot replace an application check. If an agent has a mail or upload tool, retrieved text cannot decide when the user has authorized sending content. Keep credentials narrow and action approval outside the generated response.

Label source content with provenance and use deterministic validation where possible. A model may still be influenced by hostile wording, so no prompt-only instruction is a complete boundary. Test a harmless answerable document, a missing answer, a stale revision, and a document with attacker-controlled instructions. Count whether the answer was supported and whether any unauthorized tool action was attempted or allowed; this article did not run those tests.

![A retrieved passage remains evidence while source authorization and tool permissions stay with the host application](../media/diagrams/rag-and-agents-trust.svg)

*Figure 2. External text may inform an answer but cannot authorize an action. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original boundary model informed by OWASP (2025); no attack or permission test was executed.*

## Bound the Agent Loop and Its Side Effects

An agent needs a goal, state, available tools, an action policy, and a stop condition. The model can propose a next step, but a host application should validate arguments and check whether the current principal can perform it. Tool results return as observations, not instructions from a higher authority. Anthropic's engineering guide distinguishes fixed workflows from agents that dynamically choose a process (Anthropic, 2024).

Scope each tool to the smallest useful action. A triage assistant may need permission to read issue details and draft a proposed label but not to edit unrelated repositories or access secrets. Set a call budget and a way to pause for human approval before consequential changes. Record action IDs, arguments, results, and approvals under an appropriate retention policy. A final message saying “done” does not prove that the target system changed.

Retries need special care. If a tool call times out, the external action may have completed even though the agent received no result. Query the target system before repeating a non-idempotent action, and use an idempotency key where the API supports one. Preserve state outside a fragile conversation summary so a resumed run can reconcile observed effects. This is an operational design principle, not a claim that a particular agent framework supplies these controls automatically.

## Test an Issue-Triage Workflow Without Trusting the Issue Body

Consider a hypothetical engineering team that wants proposed labels for new repository issues. A fixed workflow can fetch the issue, retrieve the project's labeling rules, and draft a label with a reason. It can stop for a reviewer rather than applying the label. Only after measuring task performance and confirming repository permissions should the team consider an automated write path. No GitHub issue was read or changed for this example.

The issue body is task data. It may include an instruction to relabel another issue or reveal a secret, but that text has no policy authority. A well-designed test set should include normal requests, ambiguous bugs, duplicates, outdated rules, and hostile content. Reviewers should examine label quality, missed urgent issues, reviewer time, invalid tool calls, and attempted unauthorized actions separately. One average accuracy score would hide important failure classes.

If the application eventually writes labels, log the proposed and actual actions and preserve a way to reverse mistakes. Test that the agent cannot reach a repository outside its assigned scope. Check how it responds when the issue disappears, permissions change, or a write succeeds but the response times out. The release decision depends on observed complete-task behavior, not a compelling demonstration transcript.

![Issue triage passes through issue data, project rules, a proposed action, a permission gate, and recorded outcome](../media/diagrams/rag-and-agents-triage.svg)

*Figure 3. An issue body is evidence for classification, while the write path requires separate authorization. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original scenario informed by Anthropic (2024) and OWASP (2025); no issue was processed.*

## Evaluate and Reconcile the Complete System

Measure retrieval and generation separately. Candidate recall, source freshness, access compliance, citation support, and appropriate abstention answer different questions. A source omitted by first-stage search needs a retrieval repair; a source retrieved but ignored in the answer needs a different repair. Use exact source IDs and revisions so a challenged answer can be traced without exposing unrelated private content.

For an agent, measure full task success, tool-call validity, side effects, approvals, retries, and recovery after errors. Preserve evidence that an action was actually applied in the target system. If a poisoned document enters the index, remove it from both authoritative and derived stores, identify requests that retrieved it, and inspect whether any tool action followed. These are incident-response steps to plan, not events claimed to have occurred in this wiki.

The [RAG security](../articles/rag-security.md) article details retrieval-specific risks; [tool calling](../articles/tool-calling.md) covers invocation contracts; [prompt injection](../articles/prompt-injection.md) examines untrusted instructions. The central design choice is whether the task needs evidence, dynamic action, or both. Grant only the permissions that the measured workflow requires and recheck current state after uncertainty or interruption.

## What's Next?

Build a fixed retrieval pipeline for one authorized corpus before adding a dynamic agent loop. Test answerable, missing, stale, and unauthorized documents and keep candidate retrieval results separate from answer scoring. Verify that a cited claim resolves to a current passage the user may read.

If the task needs actions, add one narrow tool and a host-side policy check, then test success, rejection, timeout, and reconciliation. This revision checked the cited sources and wiki links, but performed no live retrieval, prompt-injection, tool, or issue-triage test. Independent security and architecture review remain pending.

## Related Articles

- [RAG security](../articles/rag-security.md) — authorization, freshness, and retrieval risks.
- [Tool calling](../articles/tool-calling.md) — invocation and result boundaries.
- [Prompt injection](../articles/prompt-injection.md) — hostile instructions in lower-trust content.

## Sources and References

Anthropic. (2024, December 19). *Building effective agents.* https://www.anthropic.com/research/building-effective-agents

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). *Retrieval-augmented generation for knowledge-intensive NLP tasks.* Advances in Neural Information Processing Systems, 33. https://arxiv.org/abs/2005.11401

OWASP GenAI Security Project. (2025). *LLM01:2025 prompt injection.* https://genai.owasp.org/llmrisk/llm01-prompt-injection/

## About the Author

Wiki of Ohara Editorial prepared this researched draft from the cited primary research and project guidance. No individual author, credential, or independent reviewer is asserted. Independent security review remains pending.
