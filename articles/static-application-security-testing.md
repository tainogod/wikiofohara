# Static Application Security Testing Finds Code Paths That Need Human Review

*Understand how analyzers model data flow, evaluate findings against real application context, and measure scan coverage before relying on a clean report.*

**By Wiki of Ohara Editorial · Published 2026-12-02T00:06:53-08:00**

![Repository code is parsed and analyzed with rules, then findings are reviewed, fixed, and checked again](../media/diagrams/static-application-security-testing-feature.svg)

*Figure 1. Static analysis creates reviewable findings from a defined repository snapshot. Credit: Wiki of Ohara Editorial, original diagram. Provenance: conceptual synthesis of GitHub (n.d.-a) and NIST (2022); no scanner result is represented.*

Static application security testing (SAST) examines source code or intermediate representations without running the application to find patterns that may indicate security defects. A tool can flag a dangerous API use, trace untrusted input toward a sensitive operation, or compare code with a rule set. The finding identifies a condition for investigation; it does not prove that an attack path is reachable in production. This article concerns application-code analysis rather than dependency vulnerability scanning, live penetration testing, or architectural threat modeling.

For a developer, the value of SAST is timely feedback tied to a specific code location and revision. The difficulty is that a scanner sees a model of the program, not every runtime setting, external service, or business rule. An unsupported framework can hide a flow, while an unrecognized sanitizer can produce an alert on safe code. NIST's Secure Software Development Framework places code review and analysis within a wider set of development practices rather than treating one tool as a complete security program (National Institute of Standards and Technology [NIST], 2022).

This article explains rule and data-flow models, a fictional SQL-injection finding, pull-request triage, and coverage limits. It uses current GitHub CodeQL documentation as one concrete implementation example without implying that every SAST tool behaves the same way. No codebase was scanned, alert reproduced, or vulnerability exploited for this revision.

## Identify the Code and Rules the Analyzer Actually Sees

A scan begins with a repository commit, selected languages, build context, and analyzer configuration. The tool parses supported files and may build a representation of syntax, calls, and data flow. GitHub describes CodeQL as generating a database of code before running queries that produce code-scanning alerts (GitHub, n.d.-a). A scanner that did not parse a language or generated module cannot make a claim about that part of the application.

Rules vary in depth. A local pattern may detect a risky function call, while a data-flow query tracks information across assignments and function boundaries. In such a query, a source is where untrusted data enters and a sink is an operation where that data could have security consequences. A sanitizer or barrier is a transformation the analyzer recognizes as interrupting the flow. These terms belong to the model; they do not independently establish what occurs in a deployed environment.

Record the analyzer, version, rule pack, commit, languages, paths, exclusions, and build mode used. A clean scan has meaning only within that scope. GitHub's code-scanning setup documentation describes configuration choices and provides tool-status information, including scan coverage indicators for CodeQL (GitHub, n.d.-b). Review that coverage before reporting the absence of findings as evidence about a whole repository.

## Trace a Finding From Source to Sensitive Operation

A source-to-sink alert should show where data enters, how it moves, and where it reaches a sensitive operation. GitHub's pull-request triage documentation describes CodeQL paths between a user-provided value and a sink, and notes that a missing sanitizer model may explain an alert (GitHub, n.d.-c). A reviewer should inspect the complete path and the library behavior, not just the highlighted line. The same variable name may be safe in one call and unsafe in another depending on how it is handled.

Consider a fictional web route that accepts an account identifier and builds a SQL statement by string concatenation. A data-flow rule could report the path from request input to database execution. The reviewer checks whether the database library treats the value as SQL syntax or as a bound parameter. If concatenation truly crosses that boundary, parameterized query construction is a targeted remedy; suppressing the alert would leave the cause untouched.

After a fix, review the changed code and rescan the same relevant path. The absence of that alert can support a claim that the configured rule no longer reports the flow at the new commit. It does not prove that all injection paths were removed or that the running service uses the fixed build. The example is a proposed review and verification sequence, not a test performed against a real application.

![Data flow visual separates an untrusted source, transformations, a sensitive sink, and a reviewer decision](../media/diagrams/static-application-security-testing-flow.svg)

*Figure 2. A reported path needs review of source trust, transformations, and sink behavior. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial explanation of GitHub CodeQL data-flow triage; no vulnerable code or exploit is shown.*

## Triage Alerts in a Pull-Request Workflow

Run analysis on proposed changes and maintain an appropriate baseline for existing alerts. A large historical backlog can conceal a new high-priority defect if the team treats every finding as equally urgent. Assign an owner to each alert, record the affected commit and rule, and decide whether the path is confirmed, false positive, accepted risk, or still under investigation. Preserve the reason and evidence for any dismissal.

Severity describes the rule's general concern, while product risk depends on reachability, data sensitivity, attacker prerequisites, and deployment context. A high-severity pattern may be in unreachable test code; a lower-severity issue may expose a privileged business operation. Do not assign a final risk solely from the alert label. Review entry conditions, authentication, authorization, environment configuration, and potential impact before disposition.

A pull-request gate should focus on findings that reviewers can act on. GitHub supports code-scanning alerts in pull requests and shows additional path and context information for tools that provide it (GitHub, n.d.-c). If a noisy gate is routinely bypassed, examine false-positive causes and update models or rule selection with documented reasons. A quiet gate with broad exclusions can be equally misleading, so monitor both alert quality and scan scope.

## Account for False Positives and Missed Defects

A false positive can arise when the analyzer lacks a model for a custom sanitizer, framework constraint, or trusted value. A false negative can arise when a rule is absent, a dynamic call obscures a path, or relevant code was excluded from the scan. Review a sample of dismissed alerts and compare known defects with scanner output to understand these limits. No single finding count measures both accuracy and coverage.

SAST also cannot directly observe production traffic, secrets configuration, network policy, or a third-party service's behavior. A rule may identify a code pattern that is dangerous only under certain runtime conditions. Conversely, business-logic authorization failures may require an understanding of the intended workflow that a generic source-to-sink rule lacks. Pair static analysis with targeted tests, design review, dependency analysis, and manual code review according to the application risk (NIST, 2022).

Metrics should reflect the workflow, not reward superficial cleanup. Track analyzed languages and paths, scan failures, time to triage, confirmed defects, fixed defects, and recurrence. A falling alert count can mean better code, disabled rules, or broken ingestion. Review configuration changes and raw scan results before drawing a conclusion about security improvement.

![Evidence matrix distinguishes parsed coverage, reported path, human disposition, and verified fix](../media/diagrams/static-application-security-testing-evidence.svg)

*Figure 3. Each stage supports a narrower claim than overall application safety. Credit: Wiki of Ohara Editorial, original diagram. Provenance: conceptual quality model informed by NIST (2022) and GitHub CodeQL documentation; no measurements are plotted.*

## Make Findings Reproducible and Actionable

For a confirmed alert, preserve the code commit, analyzer and rule version, finding path, reviewer rationale, proposed fix, and rescan result. If the scanner supports custom models, document a sanitizer or framework model with a test case rather than globally suppressing the rule. Link the finding to a development task and verify that the fixed commit reaches the intended release. A scan of an older branch is not evidence about the deployed one.

When introducing SAST to a repository, start with a small supported language set and a clear triage owner. Check that the build or analysis job actually completes, inspect the included paths, and run a known safe and a known problematic fixture where permitted. Treat the fixture as a check of configured rules, not a guarantee that other defects will be found. Record observed outcomes and rerun after tool upgrades or major framework changes.

Use adjacent practices to cover other evidence. [Dynamic application security testing](dynamic-application-security-testing.md) observes behavior of a running application; [threat modeling](../security/threat-modeling.md) examines trust boundaries and design assumptions; [software bill of materials](software-bill-of-materials.md) inventories components. Those activities complement SAST because they ask different questions. A mature review record says which method found a concern and what independent evidence confirmed or limited it.

## What's Next?

Choose one repository and record the exact files, languages, rule pack, and commit a scanner will analyze. Inspect one alert from source to sink, including any missing framework or sanitizer model, and write a disposition supported by code and runtime context. Where safe, make a targeted fix and compare the scan result at the new commit.

Then review exclusions and failed jobs so the team understands what remains unexamined. Recheck the configuration after tool, dependency, or framework changes. This article was checked against primary documentation and repository structure, but no scanner, application, or independent technical review was performed for this revision.

## Related Articles

- [Dynamic application security testing](dynamic-application-security-testing.md) — testing observable behavior in a running application.
- [Threat modeling](../security/threat-modeling.md) — analyzing design-level trust boundaries.
- [Software bill of materials](software-bill-of-materials.md) — inventorying third-party components.

## Sources and References

GitHub. (n.d.-a). *Code scanning with CodeQL.* GitHub Docs. https://docs.github.com/en/code-security/concepts/code-scanning/codeql/codeql-code-scanning

GitHub. (n.d.-b). *Configuring default setup for code scanning.* GitHub Docs. https://docs.github.com/en/code-security/how-tos/find-and-fix-code-vulnerabilities/configure-code-scanning/configure-code-scanning

GitHub. (n.d.-c). *Triaging code scanning alerts in pull requests.* GitHub Docs. https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/triage-alerts-in-pull-requests

National Institute of Standards and Technology. (2022). *Secure Software Development Framework (SSDF) version 1.1: Recommendations for mitigating the risk of software vulnerabilities* (NIST Special Publication 800-218). https://doi.org/10.6028/NIST.SP.800-218

## About the Author

Wiki of Ohara Editorial prepared this researched draft from the cited primary standard and product documentation. No individual author, professional credential, or independent reviewer is asserted. Independent technical review remains pending.
