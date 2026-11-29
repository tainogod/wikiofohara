# Ollama

> **Last updated:** 2026-11-29 08:34 UTC · **Status:** Researched tool article · **Subject:** Local model runtime

**Ollama** is a model-management and inference runtime for macOS, Windows, and Linux. It provides a local application, command-line interface, model library, and HTTP API. It can also connect to cloud-hosted models, so an Ollama client should not be assumed to keep every request on the local machine. The operator must select a local model and verify where the request is served (Ollama, n.d.-a).

Ollama is useful for an individual workstation, a small internal service, or a prototype where model acquisition and invocation need to be repeatable. Production deployment still requires separate decisions about identity, transport, rate limits, model licenses, and monitoring. See [self-hosted AI](self-hosted-ai.md) for architecture and [model evaluation](model-evaluation-practice.md) for acceptance testing.

## Install and run a local model

1. Download Ollama from the official site for the operating system and install it. Check the current system requirements before selecting a model.
2. In the [Ollama model library](https://ollama.com/library), choose a specific local model tag. Record its exact name, size, license link, and intended task. A model family name alone can resolve to a different size or revision later.
3. Open a terminal and run `ollama run <exact-local-tag>`, replacing the placeholder with the selected tag. Ollama downloads the model if it is not present and starts an interactive session.
4. Ask a small set of prepared questions that have known answers. Check both output quality and resource use. Exit the chat, then use Ollama's documented listing commands to confirm what is installed.

These directions refer to the **Ollama CLI**, not ChatGPT, Claude, Gemini, or the LM Studio `lms` CLI. Ollama's current quickstart distinguishes local models, which can be called without an Ollama API key, from cloud requests, which use an account and key (Ollama, n.d.-a). If a tutorial asks for an API key, verify whether it is using Ollama Cloud or another provider.

## API and configuration

Ollama exposes a local API for chat, generation, embeddings, and model operations. Its current API reference is authoritative for endpoint names and request fields (Ollama, n.d.-b). An application should specify the model tag explicitly and set timeouts, output limits, and error handling. Responses can stream; client code must handle partial tokens and cancellation. Test the API with a non-sensitive prompt before connecting business data.

An Ollama **Modelfile** can define a model base and settings such as a system message or parameters. Version-control the Modelfile and the source model reference. Do not store secrets in it. Runtime parameters such as context length and temperature change behavior and memory use; include them in evaluation records. When two developers report different answers from “the same model,” compare the model digest, prompt template, quantization, and options before concluding that the weights changed.

## Licensing, support, and security

**Cost and source status:** Ollama's local runtime is available without an Ollama API key, and its source repository is licensed under MIT. Cloud model use is a separate service with account and key requirements. The selected model weights have their own terms. This distinction matters when a team says it is using “free, open-source AI”: the runtime, model, and optional hosted service have separate licenses and costs (Ollama, n.d.-a, n.d.-d).

Ollama's software repository is publicly available on GitHub; inspect its current license and release notes before redistribution. A model downloaded through Ollama has its **own** license, which can differ from the runtime's. The official documentation, GitHub issues, and release history are the primary support and version-history sources. Security bulletins and advisories should be checked in the official repository and vendor channels for the installed version; a blank advisory search is not proof of absence.

Protect the HTTP listener. If a local endpoint is reachable from another host, that host may be able to send requests and consume CPU or GPU resources. Place a remote service behind authentication, encrypted transport, and network controls. Review whether any integration exposes the model to untrusted documents or tools. The model can be induced to propose actions, but application code must authorize them. See [prompt injection](prompt-injection.md) and [AI threat modeling](ai-threat-modeling.md).

## Operational checks

### Troubleshooting a local request

If `ollama run <exact-local-tag>` fails, first check that the Ollama service is running and that the tag exists in the model library. Then check disk space and memory against the selected model's download and runtime needs. A model can download successfully and still fail to load because the host lacks free memory. If an API client receives a connection error, confirm the exact endpoint and listener address before changing the model. If it receives a model-not-found response, inspect the installed tag list rather than assuming the runtime will choose a similarly named model.

If output quality differs between two machines, compare the full model tag or digest, Ollama version, context setting, prompt template, and sampling options. A short test prompt can hide a context-limit mismatch. Run a long, representative prompt and inspect whether the client or server truncated it. For a service used by multiple people, test two concurrent requests and verify that one user's prompt does not appear in another user's response or log view.

### Version and advisory record

Record the Ollama executable version and the model digest with each deployment. Review [Ollama releases](https://github.com/ollama/ollama/releases) for version history and [GitHub security advisories](https://github.com/ollama/ollama/security/advisories) for disclosed issues. Check the operating-system package provider as well, because a distributor may backport fixes. A model tag update is separate from a runtime update; test both against the task suite. The linked advisory feed is a place to check, not a claim that any specific release is affected.

For a real deployment, capture Ollama version, operating system, model tag and digest, memory used at idle and at maximum context, latency, throughput, and the endpoint's listening interface. Run a restart test and a concurrent request test. Keep a rollback path when upgrading either the Ollama runtime or model. If the goal is offline operation, disconnect external network access during a representative test and confirm that every required task still works.

## References

Ollama. (n.d.-a). *Quickstart*. Retrieved November 29, 2026, from https://docs.ollama.com/quickstart

Ollama. (n.d.-b). *API reference*. Retrieved November 29, 2026, from https://docs.ollama.com/api

Ollama. (n.d.-c). *Ollama source repository*. Retrieved November 29, 2026, from https://github.com/ollama/ollama

Ollama. (n.d.-d). *License*. https://github.com/ollama/ollama/blob/main/LICENSE

## See also

[Self-hosted AI](self-hosted-ai.md) · [LM Studio](lm-studio.md) · [Model quantization](model-quantization.md)
