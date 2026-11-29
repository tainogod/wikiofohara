# Retrieval, RAG, and agents

> **Last updated:** 2026-11-29 08:23 UTC

**Retrieval-augmented generation (RAG)** supplies selected documents to a model at inference time. It can improve access to current or private knowledge, but retrieved text can be irrelevant, stale, misleading, or malicious.

## RAG pipeline

Ingest documents → split and index them → retrieve candidates → rank and filter → give relevant passages to the model → produce an answer with traceable sources. Evaluate retrieval quality separately from answer quality. Enforce document permissions before retrieval, not only in the final response.

An **agent** is a system that can choose steps or call tools to pursue a goal. Its permissions come from the application, not from the model's confidence. Give tools narrow scopes, validate parameters, require approval for consequential actions, and log actions for review.

**Practice:** For a document-answering app, test an answerable question, a missing answer, a stale document, and a document containing instructions that try to override the app's rules.

[← Index](../README.md) · [AI security →](../security/ai-security.md)
