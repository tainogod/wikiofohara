# Static application security testing

> **Last updated:** 2026-12-02 08:00 UTC
>
> **Article status:** Researched draft · **Scope:** Analysis of application source or intermediate code without executing the application · **Sources checked:** 2026-12-02 · **Technical review:** pending

**Static application security testing (SAST)** examines code before or apart from execution to find patterns that may indicate security defects. It can inspect source files, compiled representations, or a repository's dependency-aware program model. Its central question is whether a potentially unsafe operation is reachable from data or control that an attacker can influence. A SAST finding is evidence for investigation, not proof that an exploit works. This article focuses on application code analysis; dependency vulnerability scanning, live application testing, and architectural threat modeling answer different questions (OWASP Foundation, n.d.).

## Background and terminology

A simple pattern checker looks for known risky constructs, such as an unsafe API call. A data-flow analyzer also follows values across assignments and function calls. A *source* is a point where untrusted data enters, such as a request parameter. A *sink* is an operation where that data could be dangerous, such as constructing a database query. A *sanitizer* is a transformation the analyzer recognizes as constraining the value for that sink. These terms describe the analyzer's model; they do not establish that all real paths, libraries, or deployment conditions were modeled correctly (OWASP Foundation, n.d.).

SAST is useful early in delivery because it can run while a developer is editing, on a pull request, or in continuous integration. That feedback is especially valuable when the location of the problematic flow is visible to the author. NIST's Secure Software Development Framework places code review and analysis among practices for producing well-secured software, but it does not reduce secure development to a single tool (NIST, 2022). A finding also needs a stable owner and a disposition so it does not disappear into a report that nobody reads.

## Mechanism

First, a scanner selects the code and language versions it can parse. Coverage matters: a clean report for a repository may omit unsupported languages, generated modules, or paths excluded by configuration. Second, the analyzer builds a representation of syntax and, for some rules, control and data flow. Third, it applies rules that name sources, sinks, safe transformations, or forbidden patterns. Fourth, it emits a location, a path or explanation, and a rule identifier. Finally, a person checks whether the reported path can occur and whether the program's controls interrupt it (OWASP Foundation, n.d.; GitHub, n.d.).

```mermaid
flowchart TD
  A["Repository snapshot"] --> B["Parse and model"]
  B --> C["Apply rules"]
  C --> D["Review finding"]
  D --> E["Fix and rescan"]
```

*Figure 1. Original editorial diagram of a SAST feedback loop. Alt text: a repository snapshot is parsed, checked with rules, reviewed, fixed, and scanned again. Provenance: created for this article from the OWASP SAST description; no external image or dataset is reused.*

The review step is essential. A result may be a false positive because the analyzer missed a custom sanitizer or a deployment constraint. GitHub explicitly documents dismissing CodeQL alerts as false positives when a sanitizer library is not supported by the analysis (GitHub, n.d.). A false negative is also possible: the rule set may not represent a new bug class, reflection may obscure a call, or the relevant code may be absent from the scan. The correct operational metric is not just the number of findings. Teams also need scan coverage, time to triage, confirmed defect rate, and whether fixed issues reappear.

## Applications and worked example

Consider a **hypothetical** web service with a route that receives an account identifier and constructs a SQL string by concatenation. A source-to-sink rule could trace the identifier from the HTTP handler to the database execution call. The finding would identify a plausible injection path. A reviewer would inspect the exact call, verify whether the library parameterizes the string, and test the query construction in a controlled environment. If the code really concatenates untrusted input into SQL syntax, a parameterized query is a more specific remedy than suppressing the alert. A rescan should then show that the source-to-sink path has been removed. This scenario is illustrative; no service or exploit was tested for this article.

For a pull request workflow, record the analyzer version and rule pack, the commit analyzed, the languages and paths included, and each reviewed finding's disposition. Run the scanner on both new changes and an appropriate baseline; otherwise, a large preexisting alert set can hide new defects. Assign ownership by code area. A gate may block high-confidence new findings while sending uncertain findings to triage, but a gate that is noisy enough to be routinely bypassed provides little protection. Rules should be tuned with documented reasons rather than silently disabled (OWASP Foundation, n.d.).

An important distinction is between **finding severity** and **actual risk**. The rule may describe a severe bug class, yet the affected path might be unreachable from a trust boundary. Conversely, a seemingly modest flaw could expose a privileged operation in a particular deployment. The analyst should examine entry conditions, data classification, authentication, compensating controls, and reachable impact. The review record should say which of those facts were established and which remain assumptions.

## Failure modes, tradeoffs, and open questions

SAST cannot observe runtime configuration, production traffic, or a third-party service's behavior directly. Some analyzers model frameworks and interprocedural paths well; others work mainly through local patterns. Both can be useful if the team understands their limits. A scanner that parses only part of a monorepo must not be presented as having covered the whole system. A clean scan means that its configured rules did not report findings in the analyzed material; it does not mean that the application is secure (OWASP Foundation, n.d.).

The reverse problem is alert fatigue. When a scanner reports many low-value findings, reviewers may dismiss real defects or disable the check. Regularly sample dismissed alerts, examine recurring false positives, update rules and models, and keep a narrow exception record. Pair SAST with dependency analysis, dynamic testing, design review, and targeted manual code review. Those methods observe different evidence and can expose different classes of failure. In particular, business-logic authorization defects often require understanding the intended workflow rather than recognizing an unsafe syntax pattern (NIST, 2022).

## Related articles

- [Dynamic application security testing](dynamic-application-security-testing.md)
- [Secure software development topics](../reference/topic-index.md)
- [Threat modeling](../security/threat-modeling.md)

## References

GitHub. (n.d.). *Resolving code scanning alerts*. GitHub Docs. https://docs.github.com/en/code-security/how-tos/manage-security-alerts/manage-code-scanning-alerts/resolve-alerts

National Institute of Standards and Technology. (2022). *Secure Software Development Framework (SSDF) version 1.1: Recommendations for mitigating the risk of software vulnerabilities* (SP 800-218). https://csrc.nist.gov/pubs/sp/800/218/final

OWASP Foundation. (n.d.). *Static application security testing*. OWASP Developer Guide. https://devguide.owasp.org/en/05-implementation/05-static-analysis/

## Editorial and verification record

The cited primary sources were checked on 2026-12-02. This article's workflow and example were inspected for conceptual consistency; no scanner was run and no vulnerability was reproduced. The diagram is original editorial work. The example is hypothetical. Independent technical review is pending. Tool-specific accuracy and coverage depend on the analyzer, rules, language, and configuration in use.
