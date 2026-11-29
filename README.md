# Wiki of Ohara

> **Last updated:** 2026-11-29 11:08 UTC

An open reference for **IT, cybersecurity, artificial intelligence, and AI security**. Browse an article, follow links between related subjects, or use a topic hub to map a field.

## Featured article

**[Prompt injection](articles/prompt-injection.md)** examines how untrusted material can influence an LLM application, especially one that retrieves documents or calls tools. It includes an original trust-boundary diagram, a worked example, defensive architecture, limitations, and APA references. Its independent technical review is pending.

## Article index

### AI models and local infrastructure

[gpt-oss](articles/gpt-oss-model-family.md) · [Qwen3](articles/qwen3-model-family.md) · [Gemma 3](articles/gemma-3-model-family.md) · [Self-hosted AI](articles/self-hosted-ai.md) · [Ollama](articles/ollama.md) · [LM Studio](articles/lm-studio.md) · [llmster](articles/llmster.md)

### Agents and application design

[AI agents](articles/ai-agents.md) · [MCP](articles/model-context-protocol.md) · [Tool calling](articles/tool-calling.md) · [Context engineering](articles/context-engineering.md) · [Context windows](articles/context-windows.md) · [Prompt engineering](articles/prompt-engineering.md) · [Training pipeline](articles/ai-training-pipeline.md) · [Model evaluation](articles/model-evaluation-practice.md) · [Inference performance](articles/inference-performance.md)

### Retrieval and security

[Embeddings](articles/embeddings.md) · [Vector search](articles/vector-search.md) · [RAG security](articles/rag-security.md) · [AI threat modeling](articles/ai-threat-modeling.md) · [Prompt injection](articles/prompt-injection.md)

Browse the [software tools catalog](tools/README.md) for installation, step-by-step workflows, command options, troubleshooting, licensing, release history, and security bulletins.

The [publication plan](PUBLICATION_PLAN.md) records the requested article cadence and the [after action report template](templates/after-action-report.md) defines the structure for documented attacks.

| Subject | Type | Status |
| --- | --- | --- |
| [Prompt injection](articles/prompt-injection.md) | Reference article | Researched draft; independent review pending |
| [AI security](security/ai-security.md) | Subject article | Expanded with system diagram and sources |
| [RAG and agents](ai/rag-and-agents.md) | Subject article | Expanded with pipeline and control loop |
| [Threat modeling](security/threat-modeling.md) | Subject article | Expanded with worked scenarios |
| [AI model families](ai/models.md) | Subject article | Expanded with model profiles and benchmark interpretation |

See the [complete topic index](reference/topic-index.md), [glossary](reference/glossary.md), and [editorial standard](EDITORIAL.md). Technical review status appears on individual articles; a timestamp records the most recent edit, not a promise that every fact will remain current.

## Optional reading paths

| Path | Read in order |
| --- | --- |
| New to technology | [How computers work](it/foundations.md) → [Networking](it/networking.md) → [Operating systems](it/systems.md) → [Security foundations](security/foundations.md) |
| New to AI | [AI foundations](ai/foundations.md) → [Machine learning](ai/machine-learning.md) → [Model families](ai/models.md) → [Evaluation](ai/evaluation.md) |
| Building AI systems | [AI infrastructure](infrastructure/ai-systems.md) → [RAG and agents](ai/rag-and-agents.md) → [AI security](security/ai-security.md) → [Deployment checklist](security/ai-deployment-checklist.md) |
| Exploring careers | [Job roles](careers/roles.md) → [Projects and skills](careers/learning-projects.md) |

## Browse by topic

- **IT:** [Foundations](it/foundations.md), [networking](it/networking.md), [systems](it/systems.md), [cloud and operations](infrastructure/cloud-and-operations.md)
- **Security:** [Foundations](security/foundations.md), [defensive operations](security/defensive-operations.md), [AI security](security/ai-security.md), [threat modeling](security/threat-modeling.md)
- **AI:** [Foundations](ai/foundations.md), [machine learning](ai/machine-learning.md), [model families](ai/models.md), [RAG and agents](ai/rag-and-agents.md), [evaluation](ai/evaluation.md), [advanced concepts](ai/advanced-concepts.md)
- **Science:** [Math and statistics](science/math-and-statistics.md), [research methods](science/research-methods.md)
- **Reference:** [Glossary](reference/glossary.md), [notable milestones](reference/milestones.md), [source library](reference/sources.md)
- **Practice:** [Vibe coding](docs/what-is-vibe-coding.md), [project brief](templates/project-brief.md), [contributing](CONTRIBUTING.md)

Security examples are defensive; test only systems you own or are authorized to assess. AI products, standards, and threats evolve, so use the [source library](reference/sources.md) and each article's references to verify current details.
