# llmster

> **Last updated:** 2026-11-29 08:34 UTC · **Status:** Researched tool article · **Subject:** Headless local model service

**llmster** is LM Studio's headless model-serving daemon. It runs without the LM Studio desktop interface. The **`lms`** program is the CLI that controls llmster or the desktop app. LM Studio documents llmster for Linux servers, GPU systems without displays, background services, and development pipelines (LM Studio, n.d.-a). This distinction matters in automation: installing only a desktop interface on a headless host introduces a display dependency, while treating `lms` as the server confuses the control tool with the service.

llmster is one implementation of [self-hosted AI](self-hosted-ai.md). It does not determine which model is suitable for a task or how the calling application authorizes tools. Those decisions belong to the operator.

## Installation and first service

The vendor currently publishes installation scripts for Linux/macOS and Windows (LM Studio, n.d.-b). Review an installation script and its required privileges before executing it in a managed environment. The documented high-level workflow is:

1. Install **llmster** using the official procedure for the host operating system.
2. Run `lms daemon up`, then `lms daemon status` to verify that the daemon is running.
3. Run `lms get <model-id>` for a model whose size and license fit the host and use case. The vendor's example is `openai/gpt-oss-20b`.
4. Run `lms load <model-id>`, then `lms ps` to verify the model is resident.
5. Run `lms server start`, then `lms server status`. Check the listener from the intended client and verify it is not accessible from unintended networks.
6. Send a known test prompt through the chosen LM Studio API and record latency, response, model identifier, and memory use.

The current CLI documentation gives the exact syntax for each command. In a production script, check exit codes and wait for daemon readiness; a successful process start does not prove the model can serve an inference request. Use a service manager for restart policy and log rotation on the target host.

## Just-in-time loading

LM Studio documents just-in-time (JIT) loading for REST endpoints. When enabled, an inference request can load a downloaded model that is not currently in memory. Its OpenAI-compatible `/v1/models` list may then show all downloaded models. With JIT disabled, that list contains only loaded models, and the operator must load one before inference (LM Studio, n.d.-b). A health check that only calls `/v1/models` can therefore miss the cost and possible failure of a first inference. Test cold start and warm start separately.

JIT loading can make a server easier to operate but also creates a resource decision at request time. Limit which models clients may request, estimate load time, and avoid letting untrusted callers cause repeated large model swaps. Monitor memory, disk, and GPU contention. For latency-sensitive use, a pinned resident model may be more predictable.

## Licensing, releases, and support

**Cost and source status:** LM Studio offers local model operation at no charge for home and internal work use under its product terms. llmster is distributed as a vendor daemon, not as an MIT-licensed component merely because its `lms` CLI is MIT-licensed. Confirm the exact rights for a headless or customer-facing service in the current LM Studio terms. A downloaded model's license is independent of both components (LM Studio, 2025; LM Studio, n.d.-d).

llmster, the `lms` CLI, and model files have distinct licensing and distribution conditions. The `lms` CLI is MIT-licensed according to its documentation; consult LM Studio's current product terms for llmster and the selected publisher's license for model weights. The official LM Studio docs and bug tracker are the primary support channels. Check release notes, current security advisories, and installed version before an upgrade. Test a rollback because changes to the serving runtime or prompt template can change answers even when the model file is unchanged.

## Security and reliability

### Operating a headless service

On a Linux server, configure the service manager to start llmster under a dedicated low-privilege account. Keep its model directory and logs writable only where necessary. A startup check should run `lms daemon status`, `lms server status`, and a small inference request. A process that reports “running” may still be unable to load the requested checkpoint because a GPU is unavailable or model files are missing. Capture the model identifier and error category in monitoring.

When deploying a new model, download it before switching clients, verify its hash and license, and test it on a separate endpoint or host if capacity permits. Then change the routing configuration and monitor task-level errors. Retain the prior model and runtime configuration for rollback. If JIT loading is enabled, limit the model IDs a client may request; otherwise a caller can trigger expensive downloads or repeated load/unload cycles if the surrounding API permits them.

### Version history and advisories

LM Studio introduced llmster as a distinct headless service in its 0.4.0 release materials, and its current headless documentation describes installation and daemon control. Consult the [LM Studio release history](https://lmstudio.ai/blog), [headless documentation](https://lmstudio.ai/docs/developer/core/headless), and official [bug tracker](https://github.com/lmstudio-ai/lmstudio-bug-tracker) for changes and reported security issues. Check the installed component version and deployment configuration before deciding whether a bulletin applies.

For a remote service, put authentication, encrypted transport, request limits, and per-user authorization in front of the model endpoint. Do not give the daemon broad access to host secrets or writable production directories unless the use case requires them. Separate the model's proposed tool calls from the execution layer. Log model identifier, runtime version, request ID, and error category, while avoiding unnecessary retention of prompt content. Restore the service after a reboot and verify a real inference, not only process status.

## References

LM Studio. (n.d.-a). *LM Studio, llmster, and lms*. Retrieved November 29, 2026, from https://lmstudio.ai/docs/app/basics/lmstudio-vs-llmster-vs-lms

LM Studio. (n.d.-b). *Run LM Studio as a service (headless)*. Retrieved November 29, 2026, from https://lmstudio.ai/docs/developer/core/headless

LM Studio. (n.d.-c). *lms: LM Studio's CLI*. Retrieved November 29, 2026, from https://lmstudio.ai/docs/cli

LM Studio. (n.d.-d). *LM Studio desktop app terms of service*. Retrieved November 29, 2026, from https://lmstudio.ai/app-terms

LM Studio. (2025, July 8). *LM Studio is free for use at work*. https://lmstudio.ai/blog/free-for-work

## See also

[LM Studio](lm-studio.md) · [Self-hosted AI](self-hosted-ai.md) · [Ollama](ollama.md)
