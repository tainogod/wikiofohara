# Retrieval-augmented generation

> **Last updated:** 2026-11-29 08:34 UTC

> **Status:** Researched draft; independent review pending. **Source check:** 2026-11-28. **Scope:** Text retrieval used to condition language-model answers.

**Retrieval-augmented generation** (RAG) combines a generative model with external information selected at query time. Lewis et al. (2020) studied systems that combined a pretrained sequence-to-sequence model with a dense index of passages. Contemporary applications also use keyword search, hybrid search, reranking, and document access controls. Retrieval adds potentially relevant evidence to a prompt; it does not guarantee that the answer follows that evidence.

## Components and sequence

An ingestion pipeline collects documents, extracts text, splits it into retrievable units, attaches source and access metadata, and builds one or more indexes. At question time, the application authenticates the requester, searches only permitted material, ranks candidates, selects passages within its context budget, and sends them to a model with the task. The application then validates and presents an answer with source references.

```mermaid
flowchart LR
  A[Authorized question] --> B[Search and ranking]
  D[Versioned document store] --> B
  B --> C[Selected passages with source IDs]
  C --> E[Generator]
  E --> F[Answer and citations]
  F --> G[Claim-to-source check]
```

*Figure 1. Original retrieval and answer path. Authorization, source identity, and claim checking are application responsibilities.*

Sparse retrieval uses lexical evidence such as word frequencies and inverse document frequency. Dense retrieval maps queries and passages to learned vectors and ranks by a similarity measure. Hybrid methods combine signals because exact identifiers, names, and rare error codes can be missed by semantic embeddings, while paraphrased questions can be missed by exact lexical matching. A reranker can score a smaller candidate set more carefully. Chunk size and overlap affect both recall and the amount of irrelevant context sent to the generator.

The original RAG paper distinguishes formulations that condition an entire generated sequence on the same retrieved passage set from formulations that can vary retrieved passages across generated tokens (Lewis et al., 2020). In deployed document assistants, the precise retrieval and generation coupling varies. The label *RAG* alone says little about provenance, authorization, index freshness, or answer fidelity.

## Failure modes

Retrieval may miss a relevant source because extraction failed, the index is stale, a chunk separated the answer from its context, or ranking favored a near match. A generator may misread a retrieved passage, merge incompatible sources, invent a citation, or state a correct answer with an unsupported citation. A source may itself be wrong. Search relevance is separate from factual authority.

Untrusted documents can contain instructions addressed to the model. If the application promotes those instructions into its own control flow, a RAG workflow becomes an [indirect prompt injection](prompt-injection.md) path. Retrieved passages should carry source and trust metadata, while tool permissions and access decisions remain in application code. A citation should refer to an actual passage the user was authorized to see, not merely a document title guessed by the model.

## Evaluation

Evaluate retrieval and generation separately. For retrieval, define a set of questions with known supporting passages and measure recall at a stated cutoff, rank position, and failures by document type. For answers, have reviewers check factual correctness, completeness, and whether each material claim is entailed by the cited passage. Include deliberately unanswerable questions, conflicting versions, revoked permissions, prompt injection text, and recently updated documents. Record corpus version, model version, index settings, query set, and scoring rubric so results are reproducible.

A high retrieval score does not prove answer quality. A fluent answer does not prove source fidelity. The original paper reported results on specific knowledge-intensive NLP benchmarks (Lewis et al., 2020); a local deployment needs evaluation against its own documents and user tasks.

## Related articles

[Transformer architecture](transformer-architecture.md) · [Prompt injection](prompt-injection.md) · [AI evaluation](../ai/evaluation.md) · [RAG and agents](../ai/rag-and-agents.md)

### Worked retrieval failure

An employee asks for the current expense approval limit. The corpus contains an old policy, a current policy, and a discussion of a proposed change. Dense similarity may rank the discussion highest because it repeats the question's wording. If the system passes only the top chunk to the model, the model may give the proposed limit as if it were in force. A sound ingestion process stores effective dates and document status; retrieval filters to the current approved policy; the answer cites that source. A test should deliberately ask about both current and historical limits so that date handling is observable.

This example separates retrieval recall from generation accuracy. If the correct passage never reaches the model, changing the answer prompt may not fix the failure. If the correct passage is present but the model ignores its date, context presentation or generation needs attention. Log the candidate document IDs and ranking scores during evaluation, then score the final answer and citation separately. See [RAG security](rag-security.md) for access control and poisoned-source concerns.

### Version and citation contract

A citation should identify a stable document revision and passage, not merely a current webpage address. Store the retrieval time and source ID with the answer when accountability matters. If the source changes, the old answer remains interpretable. Test a source update end to end: ingest the new revision, remove stale chunks, ask the old question, and confirm that the answer and citation change together. A search index that still returns the old policy after a documented update is a functional failure even if its response is fluent.

## References

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W.-t., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). *Retrieval-augmented generation for knowledge-intensive NLP tasks*. Advances in Neural Information Processing Systems, 33. https://arxiv.org/abs/2005.11401

## Verification record

The paper's title, authors, abstract, and distinction between RAG formulations were checked against the primary source. The workflow, figure, and evaluation design are original engineering synthesis. No deployed system was tested. Independent review remains pending.
