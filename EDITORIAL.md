# Editorial standard

> **Last updated:** 2026-11-29 08:34 UTC

Wiki of Ohara is an encyclopedia. An article explains one subject in enough detail to support understanding and further investigation. A topic hub maps a field; an overview is a short entry awaiting expansion. Label each honestly.

## Article requirements

1. Define the subject, scope, alternate names, and neighboring concepts.
2. Explain mechanisms and causal steps, including formulas, protocols, or architecture where useful.
3. Include concrete examples and distinguish illustrative scenarios from observed cases.
4. Describe limitations, failure modes, disagreements, and unresolved questions.
5. Link prerequisite and related articles without relying on them for the core explanation.
6. Use original diagrams or properly licensed media with captions, alt text, source, and license information.
7. Cite material claims in APA 7 author–date style and provide a complete reference list.
8. Record source-check date, tested versions and commands where applicable, review status, and known gaps.

## Publication structure (attached article standard, 2026-12-03)

The supplied `defaultarticle.docx` is the layout standard for new articles and substantive revisions. An article has an 8–16 word headline, a 15–30 word subheadline, a truthful byline and publication timestamp, then a 16:9 featured visual with alt text, caption, and provenance. Follow with exactly three unheaded introductory paragraphs; five subject-specific main sections of three to five cohesive paragraphs each; a supporting visual after sections two and four; a two- or three-paragraph `What’s Next?` conclusion; three verified `Related Articles`; `Sources and References`; and `About the Author`. Aim for 1,200–1,800 words. Most prose paragraphs contain three to five sentences. Do not open or close a section with a list or image. Adapt the five main headings to the actual subject, including timeline, impact, and response in incident reports and installation, usage, and limitations in tool profiles. Preserve useful tables and code samples inside a section between prose paragraphs.

Each of the three visuals must be original or properly licensed, and have a descriptive caption, alt text, credit, and provenance note. A diagram should clarify a mechanism or decision, not merely decorate the page. The featured visual should be 16:9, preferably 1600 × 900. Do not invent images or credits. If a meaningful third visual or an approved bio is unavailable, flag the article for editorial work; do not mark it migrated.

Keep SEO title (at most 60 characters), description (140–160 characters), slug, primary and five secondary keywords, category, five to ten tags, 40–60 word excerpt, social copy (at most 280 characters), visual filenames and descriptions, ISO timestamp, actual word count, and reading time (ceiling of words / 225) in a separate metadata record. Metadata and the verification record are not part of the visible article's closing sequence. Record the original publication date only when established from Git history or the log; a revision timestamp is not an original publication date.

Existing pages remain in a migration inventory until individually rewritten, sourced, visually completed, checked, and marked migrated. A mechanical change to headings does not count as a revision. New daily production and revisions are tracked separately; never count a revised page as a new article.

## Sources and citations

Use primary research, standards, official documentation, datasets, and direct incident reports when possible. Use secondary analysis to find sources or present clearly attributed interpretation. Check the actual source before citing it. Identify the edition or version of changing guidance. For APA formatting, follow the [APA reference examples](https://apastyle.apa.org/style-grammar-guidelines/references/examples/). Do not cite a source that does not support the sentence attached to it.

Keep notes that map consequential claims to source locations. Paraphrase from understanding rather than closely rewriting a source. Put short direct quotations in quotation marks and cite them; avoid unnecessary quotation. Record permissions for reused media. Similarity software can flag passages for review but cannot establish originality by itself.

## Validation and review

- **Source check:** verify names, dates, titles, URLs, editions, and claim support against originals.
- **Technical check:** reproduce commands, calculations, and diagrams where possible; record exact environment and result.
- **Editorial check:** inspect clarity, scope, citations, internal links, alt text, and copyright provenance.
- **Independent review:** a subject-matter reviewer checks significant technical claims before an article is marked reviewed.
- **Maintenance:** revisit when a source changes, a correction is filed, or the review date ages beyond the topic's stability.

Never mark an untested example as verified. No process can promise zero errors or prove the absence of plagiarism in every sentence; publish the evidence, checks, and remaining limits so readers can assess the work.

## Status labels

- **Overview:** introductory, not a full article.
- **Researched draft:** grounded in checked sources; independent review pending.
- **Technically reviewed:** source and mechanism review recorded with reviewer and date.
- **Needs update:** a material claim or cited edition may be stale.

## Corrections

Report a concrete issue with the article, claim, source, and proposed correction. Preserve a correction history for material changes. Do not silently rewrite a contested claim without documenting the evidence.
