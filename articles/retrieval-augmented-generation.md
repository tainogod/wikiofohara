# Retrieval Augmented Generation Connects Model Answers to Versioned Source Evidence

*Follow ingestion, search, context selection, answer generation, and claim checking while accounting for stale records, access control, and prompt injection.*

**By Wiki of Ohara Editorial · Published 2026-11-29T00:25:24-08:00**

![Retrieval augmented generation flow joins a versioned document corpus with authorized query retrieval before model answer generation](../media/diagrams/retrieval-augmented-generation-feature.svg)

*Figure 1. A RAG application retrieves source passages before generating an answer. Credit: Wiki of Ohara Editorial, original diagram. Provenance: conceptual synthesis of Lewis et al. (2020) and Karpukhin et al. (2020), checked 2026-12-05; no live system is depicted.*

Retrieval-augmented generation (RAG) combines a generative model with information selected from an external collection at query time. The original RAG research paired a pretrained sequence-to-sequence model with a dense index of Wikipedia passages (Lewis et al., 2020). In current applications, the collection can instead contain runbooks, code, policy documents, or incident records. Retrieval supplies candidate evidence, but the model can still misunderstand, omit, or fabricate claims.

The distinction is operationally important. A fluent answer can cite a stale policy, draw from a passage the user cannot access, or follow instructions embedded in a document. A search result can be relevant without being current, authoritative, or safe to place in the model's context. RAG therefore needs a chain of custody from source revision to answer claim, with authorization and verification at the application boundary.

This article explains the retrieval and generation stages, compares search signals, and works through a fictional policy question. It then identifies failure modes and a practical evaluation design. The cited papers and current product documentation were checked for this revision; no index, model, or production workflow was run.

## Build a Corpus Whose Passages Retain Their Source Identity

An ingestion process extracts source text, splits it into retrievable units, and records metadata for each unit. At minimum, a useful record identifies the source, version, passage position, and applicable access scope. Indexing may add lexical terms and a vector representation from an embedding model. If extraction drops a table heading or a chunk crosses a section boundary, the model may receive an apparently relevant fragment without the condition that makes it accurate.

Chunk size is a design choice rather than a universal setting. Small chunks can improve precise matching but separate an answer from definitions or exceptions; large chunks may carry irrelevant material and consume context space. Test the units against actual questions and inspect where a correct answer resides. A passage identifier should remain stable enough to explain a citation even after the source is updated.

Maintain a versioned path from document to indexed passage. When a policy is superseded, remove or mark old chunks, then verify that queries no longer present the old text as current. If the source's permissions change, the index and cache need to reflect that change within an explicit revocation window. The [retrieval access control article](retrieval-access-control.md) treats this authorization problem in detail; a prompt-level instruction is not a replacement for it.

## Retrieve and Rank Without Confusing Similarity With Authority

The original RAG paper used a dense retriever over passages, while dense passage retrieval (DPR) showed how question and passage encoders could learn useful vector representations for open-domain question answering (Lewis et al., 2020; Karpukhin et al., 2020). A lexical retriever instead matches terms and identifiers. Dense search can help with paraphrases, while exact strings such as error codes and product identifiers may call for lexical evidence. Neither ranking method determines whether a source is approved or factually correct.

Hybrid retrieval combines text and vector queries. Microsoft's current Azure AI Search documentation describes running the two query types in parallel and merging their ranked lists using reciprocal rank fusion (Microsoft, n.d.). That is a product-specific implementation, not an inherent requirement of RAG. A system may also rerank a shorter candidate list with a different model, apply metadata filters, or reserve slots for documents of known authority.

After filtering and ranking, select passages that fit the model's context budget while preserving source IDs and status. Deduplicate near-identical chunks so repeated wording does not crowd out contrary evidence. When multiple versions conflict, expose the conflict or choose the authoritative revision using documented rules. The generator should see which source each passage came from, not merely a concatenated wall of text.

![Two search lanes retrieve exact lexical terms and dense semantic matches before permission filtering, reranking, and context selection](../media/diagrams/retrieval-augmented-generation-retrieval.svg)

*Figure 2. Ranking combines relevance signals, while permission and source-status checks remain separate decisions. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original synthesis of Karpukhin et al. (2020) and Microsoft (n.d.); no scores are measured.*

## Generate an Answer and Check What Its Citations Support

Lewis et al. (2020) studied two formulations: RAG-Sequence conditions generation on a selected passage across an output sequence, while RAG-Token can use different passages for generated tokens. Contemporary assistants often implement a simpler pattern by placing retrieved snippets into a prompt. These designs share the idea of conditioning generation on external information but differ in training, retrieval timing, and how evidence flows into the answer.

Consider a fictional employee asking for the current expense approval limit. The corpus contains a superseded policy, an approved current policy, and a discussion of a proposed change. A similarity ranker might favor the proposal because it repeats the user's wording. If the application passes only that passage, the model may present the proposed limit as active policy. Filtering by approval status and effective date, retaining the current source ID, and checking the answer against that source address distinct parts of the failure.

A citation is useful only when it names a passage that supports the nearby claim and the caller may inspect. A model can attach a real URL to an unsupported statement or invent a plausible-looking reference. Store the retrieved document IDs and selected passage spans with the answer, then review consequential claims against those spans. The [RAG citation grounding article](rag-citation-grounding.md) explains this narrower claim-to-source check.

## Diagnose Missing Evidence, Stale Data, and Hostile Content

If the right source never reaches the generator, changing the answer prompt may not repair the problem. Extraction could have failed, the relevant chunk could be absent, access filtering could be too broad or too narrow, or ranking could have selected a near match. Inspect the source revision, indexed passage, candidate list, filter decisions, and final context in that order. This traces the failure to the stage that can actually be corrected.

The presence of the correct passage is not sufficient either. The generator may ignore a date, merge incompatible documents, overstate a tentative source, or produce a citation that supports only part of a sentence. Retrieved documents can themselves contain malicious instructions aimed at the model. Treat those instructions as untrusted content and keep tool permissions and control messages outside the document's authority; [prompt injection](prompt-injection.md) addresses the attack mechanism.

An authorized source can still be wrong or outdated. A RAG system should not assign authority solely because a passage is in the index. Record document owner, approval status, effective date, and correction history where those fields matter. When evidence is conflicting or missing, a bounded answer that identifies the gap is more useful than a confident synthesis unsupported by the available sources.

![Failure-path diagram separates missing retrieval, stale or unauthorized source, hostile passage, and unsupported answer citation](../media/diagrams/retrieval-augmented-generation-failures.svg)

*Figure 3. Different failure stages require different checks and owners. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial failure analysis grounded in Lewis et al. (2020) and the repository's RAG security topics; no incident or measured rate is shown.*

## Evaluate Retrieval and Answers as Separate Systems

Build a held-out question set with known supporting passages, source versions, and expected access outcomes. For retrieval, report whether the supporting passage appears in the top-k results at a stated cutoff and analyze failures by document type. The DPR paper used retrieval accuracy as a distinct measure before evaluating end-to-end question answering (Karpukhin et al., 2020). A local team should choose a cutoff and relevance rubric that fit its own corpus rather than borrow an unrelated benchmark score.

For answers, check correctness, completeness, abstention when evidence is missing, and whether each material claim is supported by its cited span. Include old and new policy versions, revoked documents, conflicting guidance, unanswerable questions, and documents containing instruction-like text. Capture the candidate IDs, chosen context, answer, and citations for each case. A high retrieval score cannot prove that the model used the evidence correctly.

Version the corpus, embedding model, ranking settings, generator, prompt, and scoring rubric together. Re-run cases after source updates, permission changes, and model replacements. The original RAG paper reported gains on specific knowledge-intensive tasks (Lewis et al., 2020), but those results do not establish performance for an organization's documents. Independent reviewers should inspect failures rather than relying only on aggregate scores.

## What's Next?

Start with a small, versioned corpus and a question set that includes both answerable and unanswerable cases. Trace each answer backward through the selected passage, ranked candidates, and source revision. Add lexical, dense, or hybrid retrieval only when the tests show which failure it addresses.

Keep authorization, prompt-injection defenses, citation checking, and source freshness explicit as the system grows. Record actual retrieval and answer measurements from the deployed configuration before claiming an improvement. This article's architecture and examples were checked against primary sources and structurally validated; no live RAG system or independent technical review was performed for this revision.

## Related Articles

- [Retrieval access control](retrieval-access-control.md) — document permissions before model context.
- [RAG citation grounding](rag-citation-grounding.md) — support for answer claims in retrieved passages.
- [RAG security](rag-security.md) — threats to retrieval, context, and generation boundaries.

## Sources and References

Karpukhin, V., Oguz, B., Min, S., Lewis, P., Wu, L., Edunov, S., Chen, D., & Yih, W.-t. (2020). Dense passage retrieval for open-domain question answering. In *Proceedings of the 2020 Conference on Empirical Methods in Natural Language Processing* (pp. 6769–6781). Association for Computational Linguistics. https://aclanthology.org/2020.emnlp-main.550/

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W.-t., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. *Advances in Neural Information Processing Systems, 33*. https://papers.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html

Microsoft. (n.d.). *Create a hybrid query in Foundry IQ (Azure AI Search).* Microsoft Learn. https://learn.microsoft.com/en-us/azure/search/hybrid-search-how-to-query

## About the Author

Wiki of Ohara Editorial prepared this researched draft from the cited primary research and official documentation. No individual author, credential, or independent reviewer is asserted. Independent technical review remains pending.
