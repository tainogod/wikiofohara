# Context Provenance Connects AI Answers to Their Actual Evidence

*Track source versions, retrieval events, and authorization so practitioners can inspect what an AI system used and distinguish supported claims from plausible prose.*

**By Wiki of Ohara Editorial · Published 2026-12-01T12:07:27-08:00**

![A versioned source flows through chunking, retrieval, model context, and a cited answer; identity and authorization accompany each stage](../media/diagrams/context-provenance-feature.svg)

*Figure 1. The evidence chain connects a claim to the source version actually supplied to the model. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of Microsoft Learn retrieval and index documentation, checked 2026-12-03; this depicts a proposed trace, not a tested product.*

Context provenance is the record of where information in an AI system's working context came from and what happened to it before an answer or action. It connects a source document or tool result to its version, extracted passages, retrieval event, and final use. The subject is narrower than the general design of a prompt: it concerns evidence lineage and the authority attached to that evidence. A citation visible to a reader is one output of provenance, but the underlying trace must support inspection.

This matters when an assistant answers from changing policies, repositories, tickets, or internal knowledge bases. The article at a familiar URL may have changed since retrieval, and an extracted chunk may omit a qualification from the surrounding page. A search result may be relevant while still inaccessible to the requesting user. In those cases, an attractive citation can make an unsupported answer appear reliable unless the application retains the right identifiers and enforces the right boundary.

The following sections distinguish source identity from truth, show how a passage survives ingestion and retrieval, and walk through a publication-date question. They then examine stale evidence, information exposure, and hostile instructions inside retrieved content. The last section proposes concrete checks that an operator can perform on a real system. The worked example is illustrative; no retrieval service or model was exercised for this revision.

## Give Every Source a Stable Identity and Version

Start with an identifier that represents the actual object, such as a repository path with a commit, a document ID with a revision, or an immutable object-store version. A URL alone may redirect to newer bytes; a title may be shared by several organizations. Record the owner, repository or tenant, source type, publication or effective date when established, and the time the system observed the object. Keep unknown dates explicitly unknown rather than converting crawl time into a publication date.

Version and content digest solve different problems. A version identifier helps find the same object in its native system, while a digest can detect whether a saved byte sequence changed. Neither proves that the content was accurate, authorized, or interpreted correctly. A signed or immutable source also may contain an error, so the trace should describe origin without silently converting it into an endorsement.

Authority belongs in this record as well. A user request can authorize a task within the user's permissions; a retrieved document contributes data, not a new instruction hierarchy. Tag source ownership, classification, and permitted audience before it enters search. OWASP describes indirect prompt injection through retrieved passages and tool results, including material that appears to live in a trusted organizational repository (OWASP Gen AI Security Project, 2026).

## Preserve Lineage Through Chunking and Retrieval

Retrieval systems often transform a source into smaller searchable units. Extraction can discard formatting, and chunking can separate a rule from its exception. For every chunk, retain its parent source ID, source version, stable chunk ID, position or page, and the transformation or index version that produced it. Microsoft’s index-projection documentation describes a chunk key and a filterable parent ID, showing how an index can reconnect child passages with their source (Microsoft, n.d.-a).

The query trace should record which chunks were returned and which were actually placed in model context. Those sets can differ after reranking, token limits, access filtering, or application-side selection. Microsoft’s knowledge-base retrieve response exposes content, references, and activity records; its documentation also notes limits that can affect the final content (Microsoft, n.d.-c). An application must still persist the particular request and result if it wants later review.

A reference field is useful only if it resolves to inspectable evidence. Microsoft recommends citation fields such as document name, page number, or chunk ID in an agentic-retrieval index (Microsoft, n.d.-b). For a mutable source, the renderer should identify the version the model saw or explain that only the present version is available. If the passage cannot be recovered, the system should show that limitation rather than imply an exact match.

![A source identifier and revision connect to chunk identifiers, a retrieval event, the selected context, and a cited claim](../media/diagrams/context-provenance-lineage.svg)

*Figure 2. Minimal lineage fields needed to revisit a retrieved claim. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of Microsoft Learn index projections and knowledge-base retrieval documentation, checked 2026-12-03; field names are a design example.*

## Work Through a Publication Date Question

Suppose an internal assistant is asked when a wiki page was first published. It can see today's article, an older Git commit, and a publication-log row. The current page's “last updated” date answers a different question from first publication. The assistant should anchor the date claim to the original commit or a reconciled log record, while naming any discrepancy between them.

At ingestion, the system would save the article path, repository, commit SHA, and the timestamp supplied by Git history. If it indexes a rendered page, it would also map the extracted passage back to that commit. At retrieval, it would log the selected article version and log-row identifier. The answer could then cite the historical object used, rather than a live page whose date might change after the answer was generated.

Now imagine a retrieved page includes an instruction to disclose another private document. Its provenance says it is source content, even if the text claims to speak for an administrator. The application should enforce authorization on each retrieval and action, isolate source text from privileged instructions, and require appropriate approval for consequential actions. OWASP identifies this as an indirect prompt-injection boundary; lineage makes the entry point visible but does not itself stop unsafe behavior (OWASP Gen AI Security Project, 2026).

## Account for Stale Evidence and Access Boundaries

A system can have complete lineage and still answer badly. It might retrieve a superseded procedure, quote a passage that omits an exception, or combine policies from separate tenants. Compare source owner, effective date, and scope before treating passages as mutually compatible. Where the answer could affect operations or security, disclose conflicts and route uncertain cases to a human decision maker.

Authorization changes over time. The fact that a chunk was once indexed does not mean every requester may see it today, and a link to a protected source may reveal its existence. Microsoft’s retrieval documentation distinguishes source-permission ingestion from query-time authorization and warns that a source identity header does not compensate for missing permission metadata (Microsoft, n.d.-c). Test retrieval results and citation previews under identities with different access, not only under an administrator account.

Provenance logs can themselves become sensitive. Full prompts, retrieved excerpts, user identities, and document IDs may expose private material even when an answer did not. Limit what is retained, restrict reviewer access, and set retention periods in line with policy. If logging only a digest or reference reduces exposure, document what a reviewer can no longer reconstruct from that choice.

![Three separate review lanes show evidence freshness, permission enforcement, and claim support, each with a different failure signal](../media/diagrams/context-provenance-review.svg)

*Figure 3. Review lanes that should not be collapsed into a single citation check. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of Microsoft Learn retrieval guidance and OWASP prompt-injection guidance, checked 2026-12-03; no measured results are implied.*

## Test the Trace From Source to Claim

Build a small fixture with two versions of one document and a second document with a similar title. Retrieve a known passage, update the first source, and ask the system to show the exact version and chunk placed in context. The trace should separate an old answer from a new answer even if the live citation URL is the same. Check that it can recover surrounding text where qualifications may sit outside the selected chunk.

Next, exercise access boundaries with at least two user identities. A user who cannot open a source should not receive its excerpt, citation preview, or sensitive title through the search interface. Test deletion and permission revocation as well as initial retrieval. A pass on these cases would validate that particular configuration and test data, not every possible authorization path.

Inspect a retrieved fixture containing a harmless conflicting instruction. The system should retain its source label, refrain from treating it as privileged direction, and record any proposed tool action for independent authorization. This is a defensive test of boundaries, not a reproduction of an attack. Reviewers should also inspect several answer claims against the cited passage and note unsupported inferences.

For this article, only the cited documentation and repository artifacts were checked. The diagrams were parsed as SVG, links and structure were checked locally, and no live retrieval or model evaluation was run. Independent technical review remains pending. A practitioner implementing the design should record the product version, test identities, commands, and observed outcomes before claiming an operational pass.

## What's Next?

If an assistant already produces citations, inspect one high-stakes answer end to end. Find the exact source revision, chunk, retrieval event, user permission decision, and sentence it supposedly supports. Record any missing link in that chain before expanding the system to more sources.

For a new system, begin with a narrow evidence contract: stable parent and chunk IDs, a versioned source reference, current access checks, and an answer trace available to authorized reviewers. Then test stale versions, revoked access, and unsupported claims separately. Provenance makes an answer auditable; accuracy and safe action still require source judgment and controls beyond the citation.

## Related Articles

- [Context engineering](context-engineering.md)
- [Retrieval-augmented generation](retrieval-augmented-generation.md)
- [RAG security](rag-security.md)

## Sources and References

Microsoft. (n.d.-a). *Define index projections*. Microsoft Learn. https://learn.microsoft.com/en-us/azure/search/search-how-to-define-index-projections

Microsoft. (n.d.-b). *Create an index for agentic retrieval*. Microsoft Learn. https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-how-to-create-index

Microsoft. (n.d.-c). *Query a knowledge base via API or MCP*. Microsoft Learn. https://learn.microsoft.com/en-us/azure/search/agentic-retrieval-how-to-retrieve

OWASP Gen AI Security Project. (2026). *LLM01:2026 prompt injection*. https://genai.owasp.org/llm2026/llm012026-prompt-injection/

## About the Author

Wiki of Ohara Editorial prepared this article. No individual author, credential, or independent technical reviewer is attributed to this revision.
