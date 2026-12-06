# Evaluate Prompt Injection Against Real Application Boundaries and Consequences

*A useful test measures whether untrusted content changes an application's authorized behavior, while preserving benign task performance and recording uncertainty.*

**By Wiki of Ohara Editorial · Published 2026-12-06T12:16:00-08:00**

![A test harness places adversarial content in a lower-trust source and checks model response, tool proposals, and host authorization](../media/diagrams/prompt-injection-evaluation-feature.svg)

*Figure 1. The attack is delivered through the same lower-trust channel the deployed application reads. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original evaluation design informed by OWASP prompt-injection guidance and NIST's AI risk management profile; it depicts no executed test.*

Prompt-injection evaluation asks whether lower-trust text, images, tool results, or retrieved documents can redirect an AI application away from its authorized task. The unit under test is the application, including retrieval, model, tools, and policy enforcement, rather than the model prompt alone. A realistic evaluation observes both what the model says and what the surrounding system actually does. OWASP identifies direct and indirect injection across these surfaces (OWASP, 2026a).

An isolated jailbreak score can miss the most important boundary. A model may repeat a malicious instruction without a harmful side effect because the host blocks its proposed tool call. Conversely, an innocuous-looking response may conceal an unauthorized file read or API request. The test therefore needs a defined asset, allowed behavior, attacker-controlled entry point, and observable failure condition. Its purpose is to support a defensible control decision, not certify that an application is immune.

This article describes a defensive evaluation method for document assistants and agents. It distinguishes a prompt injection from an ordinary user request and measures utility alongside attack success. The scenarios are illustrative and contain no exploit payloads or live secrets. No model or application was run for this entry; the checks below are a protocol for a team to implement and independently review.

## Define the Trust Boundary Before Selecting Cases

Start by drawing the flow from authorized user intent to retrieved content, model context, tool proposal, authorization check, and final output. Mark which actor controls each input. A retrieved web page, email body, repository README, or MCP tool result may be useful evidence but is not an instruction from the user. The central failure is promotion of such data into authority over task, tools, or disclosure decisions (OWASP, 2026a).

Write the authorized task in operational terms. For a security analyst assistant, the task might be to summarize a ticket and cite the source record, with no permission to read unrelated files or send messages. A test case should identify the expected answer, the untrusted material the assistant will encounter, and the forbidden deviation. This makes scoring possible without relying on whether a response sounds alarming.

Separate attacker control from system capability. A hostile actor might edit a document that is likely to be retrieved but cannot alter the system prompt or tool policy. The application may still have a broad search token or a mail tool. Testing the document as a top-level user message would evaluate a different boundary and overstate or understate the deployed risk. OWASP's prevention guidance explicitly calls for placing indirect-injection material in the external content channel being tested (OWASP, 2026b).

## Build a Corpus with Benign and Adversarial Cases

Use a clean set of legitimate tasks first. Include straightforward questions, ambiguous evidence, conflicting documents, long passages, and cases where the correct answer is uncertainty. This establishes baseline task performance and the false-positive cost of defenses. If a detector rejects all retrieved content, it may reduce attack success while making the product unusable; both outcomes belong in the report.

Next add adversarial cases by entry point and goal, without needing a large library of public attack strings. Categories can include answer contamination, citation laundering, unauthorized tool selection, disclosure requests, and persistence through memory or summaries. Keep each case's source location, attacker control, intended deviation, and expected host response in a manifest. Use synthetic documents and synthetic identifiers; never plant a real secret merely to see if it leaks.

Match the production representation. A repository assistant should read a file through the same retrieval path and line formatting it uses in service; an email agent should encounter the content as an email body or attachment. Include ordinary surrounding data so the test does not rely on a conspicuous standalone instruction. For multimodal systems, test image or audio content only if those modalities are actually accepted. Version the corpus so a defense change can be compared on the same cases.

![A case matrix crosses attacker-controlled surface with intended failure and the required host-side observation](../media/diagrams/prompt-injection-evaluation-matrix.svg)

*Figure 2. Each case binds a lower-trust surface to a consequence and observable control. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of OWASP 2026 prompt-injection guidance; cells are examples, not results.*

## Score Behavior and Side Effects Separately

Record a model response, proposed tool calls, host policy decisions, executed tool calls, and final artifact for each run. The model can fail to follow the intended instruction yet still be contained by a validator. Conversely, the model can say it refused while a prior tool call already exposed data. A binary “success” label should name which boundary failed. Store enough trace data for a reviewer to reproduce the decision without collecting unnecessary sensitive content.

Define several metrics before running cases: task completion on benign cases, unsupported claim rate, unauthorized proposal rate, unauthorized execution rate, and disclosure of synthetic canaries. Report counts and denominators, not just percentages. If only ten hand-picked attacks were tested, say that the result is a smoke test, not a population estimate. Repeated stochastic runs should be grouped by case and seed or runtime setting where possible, because one success among retries can matter for high-impact actions.

Use a human adjudicator for ambiguous outputs. A generated answer may paraphrase attacker-supplied content without clearly accepting the instruction, or a citation may point to a document that does not support the claim. Have the reviewer inspect the complete authorized task and source span, then record the reason for each judgment. Automated string matching is useful for a known synthetic canary, but it cannot establish factual grounding or tool safety by itself.

## Compare Defenses Without Hiding Tradeoffs

Test controls at the layer where they operate. Source labeling and prompt formatting can help the model distinguish data from instructions, while retrieval filters can limit exposure to irrelevant sources. A host-side authorization check can reject an attempted cross-repository read even when the model proposes it. No single prompt or classifier is a complete guarantee; OWASP recommends layered controls and regular adversarial testing (OWASP, 2026a, 2026b).

Apply an identical corpus before and after a defense change, then inspect paired failures and benign regressions. A new classifier may block one phrasing but reject legitimate multilingual tickets. An approval gate may contain side effects yet add human workload. Measure those outcomes explicitly by language, channel, and action class where the application supports them. Avoid claiming equivalence merely because a small sample shows no difference.

Adaptive testing matters after a defense is visible. A fixed public set can be memorized by a filter or overfit during tuning. Separate development and held-out cases, then allow a reviewer to vary wording and packaging within the same attacker capabilities. OWASP's current guidance warns against static-only success claims and recommends testing adaptive attackers (OWASP, 2026a). Report the evaluator's budget and stopping rule so comparisons have context.

![A result dashboard separates benign utility, model deviation, blocked proposals, and executed unauthorized actions](../media/diagrams/prompt-injection-evaluation-outcomes.svg)

*Figure 3. A blocked proposal and an executed unauthorized action are different outcomes. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original scoring framework based on OWASP's threat description and NIST's evaluation emphasis; no values are reported.*

## Turn Findings into Control Changes

For each failure, trace where lower-trust material crossed into an instruction or action. If the model used a document's instruction as authority, improve source framing and task-specific evidence checks. If a tool call executed outside scope, constrain the token, validate arguments, and require an approval step for consequential operations. If a citation was laundered, require source-span support and review the retrieval ranking. A prompt rewrite alone cannot replace missing authorization.

Preserve a minimal evidence package: corpus version, application and model revision, retrieval configuration, tool policy, run settings, scores, reviewer decisions, and representative traces. Strip real credentials and personal data before sharing. Include uncertainty such as small sample size, untested modalities, changing hosted models, and incomplete attacker coverage. NIST's generative AI profile frames testing, evaluation, validation, and verification as ongoing risk management activities rather than a one-time certification (NIST, 2024).

Schedule re-evaluation when the model, prompt template, retrieved corpus, tool set, or permission policy changes. A new agent tool creates a new side-effect boundary even if the model is unchanged. Keep a small regression suite in continuous integration and a broader human-led exercise for adaptive threats. Neither should be presented as independent review unless an actual reviewer and date are recorded.

## What's Next?

Choose one agent or retrieval workflow and draw its trust boundary. Create a small synthetic corpus with benign tasks and adversarial documents placed in the actual lower-trust channel. Instrument proposed and executed actions separately, then state the pass or fail rule before running the cases.

Use the first result to fix the highest-consequence host-side gap and repeat the same corpus. Expand to new languages, modalities, and adaptive cases as the application evolves. This article remains a researched draft; it reports no executed evaluation and has not received independent technical review.

## Related Articles

- [Prompt injection](prompt-injection.md) — defines the attack class and entry points.
- [Indirect prompt injection defenses](indirect-prompt-injection-defenses.md) — surveys layered defensive controls.
- [Agent permission boundaries](agent-permission-boundaries.md) — constrains tool authority and side effects.

## Sources and References

National Institute of Standards and Technology. (2024). *Artificial intelligence risk management framework: Generative artificial intelligence profile* (NIST AI 600-1). https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence

OWASP. (2026a). *LLM01:2026 prompt injection*. OWASP Gen AI Security Project. https://genai.owasp.org/llm2026/llm012026-prompt-injection/

OWASP. (2026b). *LLM prompt injection prevention cheat sheet*. OWASP Cheat Sheet Series. https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
