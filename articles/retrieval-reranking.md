# Retrieval Reranking Improves Candidate Order After Search Finds Evidence

*A second-stage ranker can promote useful passages for retrieval-augmented generation, but it cannot recover documents missing from the candidate set.*

**By Wiki of Ohara Editorial · Published 2026-12-06T00:15:11-08:00**

![First-stage search retrieves candidates, a reranker reorders them, and a permission check guards the final evidence set](../media/diagrams/retrieval-reranking-feature.svg)

*Figure 1. Reranking changes order within a retrieved candidate pool. Credit: Wiki of Ohara Editorial, original diagram. Provenance: synthesized from Nogueira and Cho (2019), Khattab and Zaharia (2020), and Microsoft (n.d.); no measured result is shown.*

Retrieval reranking is a second-stage process that rescores a set of candidate documents or passages against a query. A first-stage search system produces a manageable pool using lexical matching, vectors, or both. The reranker then spends more computation on those candidates to improve their order before a user or generation model sees them (Nogueira & Cho, 2019; Microsoft, n.d.).

This scope is narrower than retrieval-augmented generation as a whole. It does not decide whether a user may read a document, whether a passage is factually correct, or whether a generated answer is supported. Those controls must be handled separately. A better ranking can make relevant evidence more visible, but a missing or unauthorized source remains a retrieval and access problem.

Two common designs illustrate the tradeoff. A cross-encoder jointly processes query and passage, which can model detailed interactions but must run for each pair. Late-interaction systems such as ColBERT encode query and document terms separately, then compare their contextualized token representations at retrieval time (Khattab & Zaharia, 2020). Their score semantics, index costs, and serving behavior differ.

## Place Reranking After Candidate Generation

The first stage must supply enough candidates for a second stage to matter. A lexical index can find exact identifiers, while vector retrieval can surface semantically similar language. Hybrid search combines those signals, often with a fusion rule, before reranking. If the first stage misses a relevant incident report, no second-stage score can place that report at the top. Candidate recall therefore sets the ceiling for downstream ranking quality.

Microsoft's semantic ranker is a concrete example of a secondary stage: its documentation describes taking up to the top 50 search results for semantic reranking (Microsoft, n.d.). That product limit is not a universal property of reranking. Other systems can choose a different candidate count based on latency, cost, and recall. Measure how often the labeled relevant passage enters the candidate set before comparing rankers.

Filtering order matters. Apply identity and document access rules so a ranker never exposes unauthorized content to a model or logging path. A final permission check is still useful because indexes, group membership, and document versions can change between retrieval and presentation. A relevance score is not an authorization decision, even if it was computed over a restricted index.

## Compare Cross-Encoder and Late-Interaction Scores

Nogueira and Cho (2019) demonstrated BERT passage reranking by evaluating query-passage pairs after retrieval. Joint processing lets the model consider terms in both inputs together, which may resolve ambiguity missed by independent embeddings. The cost scales with the number and length of pairs scored. For a large candidate pool or high query rate, this can dominate response latency unless the service batches, caches, or limits work.

ColBERT's late interaction moves substantial document encoding before query time and scores contextualized token matches later (Khattab & Zaharia, 2020). This can avoid a full joint forward pass for every candidate, but it increases index and retrieval complexity. The MaxSim-style token comparison can preserve useful local matches, yet the storage and query-time tradeoff depends on implementation and compression. Calling both systems “neural rerankers” conceals these operational differences.

Score values should not be interpreted as calibrated probabilities of truth. A high cross-encoder score means the model ranks a passage as relevant under its learned task, not that every claim in it is correct. A late-interaction score likewise reflects similarity, not source authority. Keep document identifiers, timestamps, and permissions attached through every stage so the final answer can be audited.

![Tradeoff matrix compares joint query-passage scoring with indexed late interaction](../media/diagrams/retrieval-reranking-methods.svg)

*Figure 2. Cross-encoders and late-interaction methods spend computation in different places. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Nogueira and Cho (2019) and Khattab and Zaharia (2020); qualitative comparison only.*

## Evaluate Relevance Before Generated Answers

Create a labeled set of realistic queries and relevant passages from the intended corpus. Include exact ticket numbers, paraphrases, ambiguous names, recent changes, and questions with no authorized answer. Split development examples from a held-out set so repeated tuning does not masquerade as general improvement. Record the corpus snapshot, query set, permission context, first-stage retrieval configuration, and ranker version.

Measure candidate recall at several pool sizes, then assess ordering with metrics such as reciprocal rank or normalized discounted cumulative gain. These metrics answer different questions: whether useful evidence entered the pool, and how prominently it appeared afterward. Also inspect the actual top passages for duplicate chunks, outdated versions, and misleading near matches. An aggregate score can hide a dangerous failure for rare security identifiers.

For retrieval-augmented generation, evaluate the answer separately. A reranker may improve passage order while the generator still invents a claim or cites the wrong span. Require claim-to-source checks and record abstention when no authorized passage supports an answer. Do not treat a fluent response as evidence that the reranker improved the system; test the retrieval and generation stages independently.

## Handle Latency, Drift, and Access Boundaries

Reranking adds work after the first search. A larger candidate pool can improve recall but multiply pairwise scoring, network transfer, and memory use. Long passages may be truncated by the scoring model, hiding the sentence that matters. Chunk size, overlap, and document structure therefore change both recall and ranking. Test them together under realistic query volume rather than tuning only on a small interactive demo.

Document drift creates another failure mode. If an index points to an older version, the reranker can confidently promote obsolete advice. Carry revision identifiers through the pipeline, invalidate stale entries, and compare results against the source system before display. For a regulated or incident-response corpus, retain enough trace data to explain which revision was read and why a passage was selected.

Treat retrieved text as lower-trust data. A malicious passage might tell an agent to ignore instructions or send secrets elsewhere; ranking it highly does not make the instruction legitimate. The application should separate source text from control instructions, restrict tool authority, and verify every consequential action. This is particularly important when ranking is used to feed autonomous workflows rather than a human search page.

![Evaluation path checks candidate recall, reranked order, source authorization, and answer support separately](../media/diagrams/retrieval-reranking-evaluation.svg)

*Figure 3. A defensive evaluation keeps four outcomes distinct. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of the cited retrieval research and Microsoft documentation; no experiment was run for this article.*

## Build a Testable Retrieval Pipeline

Begin with a frozen corpus and baseline first-stage search. Log query, candidate identifiers, initial ranks, permissions, and source revisions without storing unnecessary sensitive text. Add one reranker at a time and preserve both score lists. A reversible rollout makes it possible to compare failures and return to the baseline when latency or relevance deteriorates.

Use queries from actual work, with sensitive details removed, and have knowledgeable reviewers label what constitutes useful evidence. Evaluate exact identifiers separately from semantic questions because they stress different retrieval methods. Include denials: a passage relevant to the query but outside the user's permissions must not appear. This tests the authorization boundary independently from ranking quality.

After offline evaluation, measure live latency and review a small sample of permitted responses. Record the candidate pool, model revision, score transformation, and final selected passages for each trace. No system or metric was executed for this entry; these are proposed checks. Independent review of the claims and diagrams remains pending.

## What's Next?

Test whether the current search stage retrieves relevant, authorized passages before adding an expensive reranker. If recall is poor, fix indexing, parsing, chunking, or access filters first. Then compare a reranker on a held-out set and keep the original rankings for diagnosis.

For an AI answer system, require passage-level support after ranking and before publication or action. Re-evaluate whenever the corpus, embedding model, ranker, or permission model changes. A ranking improvement is useful only when it helps the intended user reach correct, current, authorized evidence.

## Related Articles

- [Retrieval-augmented generation](retrieval-augmented-generation.md) — the wider retrieval and answer pipeline.
- [RAG citation grounding](rag-citation-grounding.md) — connect answer claims to source spans.
- [Retrieval access control](retrieval-access-control.md) — enforce permissions throughout search.

## Sources and References

Khattab, O., & Zaharia, M. (2020). *ColBERT: Efficient and effective passage search via contextualized late interaction over BERT*. arXiv. https://arxiv.org/abs/2004.12832

Microsoft. (n.d.). *Semantic ranking overview*. Microsoft Learn. https://learn.microsoft.com/en-us/azure/search/semantic-search-overview

Nogueira, R., & Cho, K. (2019). *Passage re-ranking with BERT*. arXiv. https://arxiv.org/abs/1901.04085

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
