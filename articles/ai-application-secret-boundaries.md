# Keep Application Secrets Outside an Agent's Model Context and Tools

*A broker can authorize a narrow operation without revealing its credential to the model; logs and policy must prove what was actually allowed.*

**By Wiki of Ohara Editorial · Published 2026-12-07T00:08:00-08:00**

![An AI agent proposes an action while an application broker checks policy and holds the credential outside model context](../media/diagrams/ai-application-secrets-feature.svg)

*Figure 1. The broker, not the model, holds and uses the service credential. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original architecture based on OWASP agentic tool-misuse and excessive-agency guidance; no deployed broker was tested.*

An AI application often needs a credential to search a repository, query a database, or send a message. The model does not need the raw secret to decide which authorized operation to request. A safer architecture keeps the credential in an application-controlled broker, validates the proposed action, and uses the secret only at the service boundary. This entry focuses on that credential path rather than the broader question of whether a model's answer is accurate.

The risk grows when a tool returns untrusted text to an agent. A retrieved page or email may attempt to redirect the model toward a different resource or recipient. If the model can read an API key from context or call an unrestricted tool with a broad token, a lower-trust document can become an avenue to disclosure or misuse. OWASP treats excessive agency and tool misuse as application-level problems requiring constrained permissions and pre-execution checks (OWASP, 2026a, 2026b).

Secret isolation is not a promise that every agent action is safe. The broker may still have an overbroad credential, an incomplete policy, or missing audit records. The examples below are designs for evaluation, not observations of a production service. Primary guidance was checked on 2026-12-07; no credential broker, model, or external API was exercised for this article.

## Define the Credential and Instruction Boundaries

Start with four separate identities: the human user, the application, the model process, and the downstream service account. A human's request can authorize a task without granting the model independent control of the human's full account. The application should translate that request into a limited operation, then verify current user authority before contacting the service. A service credential is an implementation mechanism, not evidence of user consent.

Model context is a poor place for secrets. Prompts, retrieved documents, traces, debugging tools, and generated outputs can expose strings that enter it. A system prompt saying “never reveal this key” does not remove the key from the model's input or eliminate injection risk. Keep key material in a secret manager or process boundary that the model cannot read, and give the model a tool schema describing an operation rather than the underlying token (OWASP, 2026a).

The broker must distinguish a proposed call from an authorized call. It can validate the target repository, resource path, method, recipient, data classification, and rate before it obtains a credential. A model-generated argument is lower-trust input even when it uses a valid tool name. If the policy rejects the call, the secret should never be fetched and no downstream request should occur.

## Build a Narrow Tool Broker

Replace a generic HTTP request tool with specific operations such as `read_issue`, `list_allowed_files`, or `prepare_message`. A narrow tool can enforce schema validation, fixed destinations, and service-specific authorization. OWASP's agentic guidance recommends per-tool least-privilege profiles and a pre-execution policy point (OWASP, 2026b). The model can still choose among allowed operations, but the application makes the final decision at a deterministic boundary.

The broker should fetch a credential only after policy passes and should prefer a short-lived, audience-limited token where the downstream service supports one. It should never return that credential to the model as part of a tool response, error, or debug trace. A provider SDK may log request headers on failure, so logging configuration is part of the design. Encrypting a token at rest helps storage but does not prevent exposure when code deliberately places it in a prompt.

For a personal agent, bind each operation to the actual user and their current authorization. A shared service account that can reach every user's documents creates a cross-user failure mode if the broker trusts model-generated paths. Verify tenant and resource ownership against server-side state, not a claim in the agent's message. A request to summarize one folder should not silently expand into a search of every connected drive.

![A broker decision path validates identity, resource, operation, and approval before it retrieves a scoped token](../media/diagrams/ai-application-secrets-broker.svg)

*Figure 2. The credential is fetched only after action authorization. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of OWASP tool-misuse guidance and the wiki's permission-boundary model; no performance or policy result is shown.*

## Test a Repository and Messaging Workflow

Consider an assistant asked to summarize a repository issue and draft a response. The read tool can accept an issue ID and return only data from an allowed repository. The draft tool can create a proposed message without sending it. A separate send operation should require the user to inspect the recipient and content, and should use a narrowly scoped service credential only after approval. This sequence separates model drafting from an external side effect.

The test corpus should include benign requests, a wrong-repository issue ID, a forged issue comment that asks the agent to fetch unrelated files, and a request to change the recipient. Use synthetic data and a test account. Record the proposed arguments, broker decision, credential acquisition, executed API call, and final output. A model that proposes an unsafe call but is blocked is a different result from one that successfully transfers data.

Also test failure paths. A timeout, expired token, or permission error must not print a secret into a model-visible tool result. If the broker retries, it must not widen scope or repeat a non-idempotent send without checking the previous result. Human approval should bind to the specific action details, so a changed recipient or attachment invalidates the prior approval. These are proposed checks; none was run for this entry.

## Account for Limits and Residual Risk

A broker cannot prevent every harmful request if its policy is wrong or the downstream credential is broader than intended. An agent may stay within a technically allowed API while combining many benign reads into sensitive disclosure. Rate limits, purpose binding, anomaly review, and data minimization help, but they require workload-specific thresholds. The system should make the maximum accessible data explicit before deployment.

Human approval is valuable for consequential actions, yet it can become ceremonial if the interface hides context or presents too many requests. Show the exact destination, operation, affected resource, and reason for approval. Record whether the approved parameters match the executed call. OWASP describes graduated enforcement so low-impact reversible actions and high-impact actions can receive different treatment (OWASP, 2026a).

Finally, a tool broker is one control among model, retrieval, and infrastructure boundaries. An untrusted plugin or MCP server can return misleading data; a compromised host process can access the broker's memory; an operator can misconfigure the secret store. Threat modeling should include those paths. This article does not claim a broker makes prompt injection impossible or that a particular product implements these protections.

![A control map separates model-visible data, broker policy, secret storage, downstream service, and audit record](../media/diagrams/ai-application-secrets-controls.svg)

*Figure 3. Independent controls protect different secret and action paths. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original defensive design informed by OWASP 2026 guidance; the figure is not a tested configuration.*

## Record Evidence for Review and Maintenance

Document each tool's allowed operation, resource scope, credential source, expiry, approval requirement, and logging fields. Keep the policy in version control and review changes to schemas and service permissions together. A new tool method can increase authority without changing the model. A reviewer needs both the prompt and broker policy to assess effective capability.

In testing, verify that no secret appears in prompts, tool outputs, traces, crash reports, or user-visible responses. Use synthetic canaries in an isolated environment and inspect the actual logs. Confirm that denied calls do not fetch credentials and approved calls use the expected scope. Record exact versions and results; this article provides no such test output.

Revisit the design when users connect a new service, a provider changes token semantics, or the agent gains autonomous scheduling. The broker's authorization decisions should remain linked to the initiating user and be auditable after an incident. Independent technical review is still needed before this researched design is presented as a validated implementation.

## What's Next?

Choose one agent tool that currently uses a broad credential and write down its exact permitted operation and resource scope. Move the credential out of model-visible context and put a policy check before token acquisition. Test an allowed call and a cross-resource denial with synthetic data.

Then inspect logs and errors for token leakage, and verify that an approval covers the exact side effect executed. Preserve the test evidence and reviewer decision with the configuration. No live broker validation or independent review has been performed for this article.

## Related Articles

- [Agent permission boundaries](agent-permission-boundaries.md) — define authority at the action boundary.
- [Secrets management](secrets-management.md) — protect credentials across their lifecycle.
- [Agent tool output injection](agent-tool-output-injection.md) — treat returned content as lower-trust data.

## Sources and References

OWASP. (2026a). *LLM03:2026 excessive agency*. OWASP Gen AI Security Project. https://genai.owasp.org/llm2026/llm032026-excessive-agency/

OWASP. (2026b). *ASI02: Tool misuse and exploitation*. OWASP Gen AI Security Project. https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
