# LM Studio

> **Last updated:** 2026-11-29 08:23 UTC · **Status:** Researched tool article · **Subject:** Local model desktop and server

**LM Studio** is a desktop application for finding, downloading, loading, and interacting with local language models. It includes a chat interface, document chat, model settings, and a local server with native and compatible HTTP APIs. The desktop app differs from **llmster**, its headless daemon, and from **`lms`**, the CLI used to control either environment (LM Studio, n.d.-a). Keeping these names distinct matters when a setup guide assumes a graphical workstation but the actual target is a server.

LM Studio is a practical entry point for comparing model variants on one machine. A local test can become an internal service, but then the operator must address access control, logging, updates, and capacity. See [self-hosted AI](self-hosted-ai.md) and [llmster](llmster.md).

## Basic desktop workflow

1. Install the **LM Studio desktop app** from its official site and review its current system requirements.
2. Use its model search to locate the intended publisher and checkpoint. Examine the model card, license, file size, and quantization. Record the precise selection.
3. Download the model and load it into memory. If loading fails, choose a smaller or more heavily quantized variant and record the change.
4. In the built-in chat, run a prepared prompt set that includes a factual question, a task-specific example, and a failure case. Inspect outputs directly; a fluent answer can still be wrong.
5. If another program needs inference, start the local server in LM Studio and verify its address and loaded-model list before connecting a client.

These steps use the **LM Studio app**. They do not configure a ChatGPT, Claude, or Gemini account. Model files may come from Hugging Face or another publisher; the model license is distinct from LM Studio's product terms. The vendor documents model search, chat, and local API behavior in its current app documentation (LM Studio, n.d.-a).

## Command-line operations

The `lms` CLI ships with the desktop app or llmster. Current vendor documentation lists `lms get`, `lms load`, `lms ls`, `lms ps`, `lms chat`, `lms server start`, and `lms log stream` (LM Studio, n.d.-b). A reproducible command-line sequence is:

```text
lms get openai/gpt-oss-20b
lms load openai/gpt-oss-20b
lms server start
lms server status
```

The example model identifier is documented by LM Studio. Confirm current storage and memory requirements before running it. The vendor's default local server address is `http://localhost:1234`; do not assume that a remote deployment is protected merely because a local test used loopback. If an application expects an OpenAI-compatible endpoint, configure its base URL explicitly and test the exact methods it calls. Compatibility of the HTTP shape does not imply identical model capabilities.

## Options and operational controls

The CLI supports model loading options for GPU offload and context length. Those options affect whether the model fits and how it performs. LM Studio also documents prompt templates, presets, just-in-time loading, and parallel requests. A measured comparison must record these settings. For an internal service, pin the app and runtime versions, model revision, quantization, context setting, and client code. Watch peak memory under concurrent requests and test server restart behavior.

The `lms` CLI repository is MIT-licensed, according to LM Studio's CLI documentation. That statement applies to the CLI, not automatically to the entire desktop product or downloaded models. Consult current product terms for commercial use. For version history, support, and security reports, use LM Studio's release notes, documentation, bug tracker, and official channels. Review advisories against the installed version rather than assuming the latest documentation describes an older install.

## Security boundary

Treat the local server as a service that may process confidential prompts. Check its bind address, firewall rules, and access path. Keep logs proportionate to operational needs and avoid recording secrets. An MCP server or other tool integration can grant access to files and external systems; authorize these actions outside the model and inspect the server's permissions. A model prompt cannot establish a reliable access-control boundary. See [MCP](model-context-protocol.md) and [prompt injection](prompt-injection.md).

## References

LM Studio. (n.d.-a). *LM Studio, llmster, and lms*. Retrieved November 29, 2026, from https://lmstudio.ai/docs/app/basics/lmstudio-vs-llmster-vs-lms

LM Studio. (n.d.-b). *lms: LM Studio's CLI*. Retrieved November 29, 2026, from https://lmstudio.ai/docs/cli

LM Studio. (n.d.-c). *LM Studio documentation*. Retrieved November 29, 2026, from https://lmstudio.ai/docs/app

## See also

[llmster](llmster.md) · [Ollama](ollama.md) · [Self-hosted AI](self-hosted-ai.md)
