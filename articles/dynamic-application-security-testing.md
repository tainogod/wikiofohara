# Dynamic application security testing

> **Last updated:** 2026-11-29 20:07 UTC

> **Article status:** Researched draft · **Scope:** testing a running web application through its exposed interfaces · **Sources checked:** 2026-11-29 · **Technical review:** pending

**Dynamic application security testing** (DAST) examines a running application by sending requests and observing responses. A scanner may crawl pages, discover parameters, and probe for behavior associated with security weaknesses. It sees the application's external behavior rather than its source code, so results depend on reachable routes, authentication, test data, configuration, and the scope granted to the tester. DAST can reveal a problem in a deployed stack, but a clean scan cannot prove the application has no vulnerabilities (OWASP Foundation, n.d.).

## Background and terminology

DAST is commonly described as **black-box** testing, although a practical assessment may provide the scanner with credentials, a route list, or an API schema. A **crawl** discovers reachable requests. A **scan context** defines hosts, paths, users, and exclusions. An **authenticated scan** exercises workflows behind login. An **active probe** sends crafted inputs and may change application state, so permission and environment selection matter. The OWASP Web Security Testing Guide provides a broader manual testing methodology that can complement automated probing (OWASP Foundation, n.d.).

The deployed system may include a reverse proxy, identity provider, application code, database, and browser-enforced controls. DAST can observe effects across several of these layers, but often cannot identify the exact source line or distinguish a blocked exploit from a scanner that never reached the vulnerable route. Static analysis and code review answer different questions and should not be judged solely by whether they produce the same findings.

## Mechanism

Start with written authorization, a target inventory, rate and safety limits, and a test environment that reflects the relevant production configuration. Configure the scanner's base URLs, authenticated identities, session handling, and route discovery. Run a crawl, review its coverage, then execute probes appropriate to the approved scope. Preserve request and response evidence with secrets redacted. Reproduce each material finding manually or with a controlled test before assigning severity. Finally, map the result to the affected component, fix it, and rerun the relevant check (OWASP Foundation, n.d.).

```mermaid
flowchart TD
  A["Define scope and test identities"] --> B["Crawl reachable routes"]
  B --> C["Probe approved inputs"]
  C --> D["Review response evidence"]
  D --> E["Reproduce and fix finding"]
  E --> F["Retest affected route"]
```

*Figure 1. Original DAST workflow. Alt text: a scoped test discovers routes, probes inputs, validates findings, and retests fixes. Provenance: original diagram informed by the OWASP Developer Guide and Web Security Testing Guide.*

## Applications and worked example

Suppose a team maintains a GitHub-hosted ticket application. A staging instance has a test user, a test administrator, and synthetic tickets. The scanner authenticates as each role and records which routes it reached. It reports that the test user can request an administrator-only URL and receive ticket metadata. The team reproduces the request with both roles, checks the server's authorization rule, and fixes the endpoint if the behavior is confirmed. This is a hypothetical defensive example; no actual application was scanned.

Coverage is part of the result. If the scan could not complete login, reached only the home page, or skipped JavaScript-driven routes, its “no findings” statement has little meaning. Compare discovered routes with the application's API inventory, integration tests, and access logs. For a single-page app, browser-driven exploration or an imported API description may improve discovery, but the scanner still needs a valid session and correct role context.

## Failure modes, tradeoffs, and open questions

Automated probes can trigger rate limits, create records, send messages, or alter state. A destructive or high-volume test may be inappropriate for production. False positives arise when a response resembles a vulnerability but a protective control blocks the consequence. False negatives arise when the tool misses a route, cannot maintain authentication, or cannot infer business rules. Human review is needed for meaningful conclusions (OWASP Foundation, n.d.).

DAST is less suited to purely local code paths, unreachable features, and flaws requiring knowledge of internal data flow. It may also miss authorization failures that require comparing two users' rights over specific objects. Complement it with design review, source analysis, manual testing, and logs where those methods address the gap. The purpose is to improve evidence about the running system, not to maximize the count of scanner alerts.

## Operational verification

A team can test its DAST setup with a harmless staging endpoint that deliberately returns a known, non-sensitive marker. Confirm that the scanner can authenticate, discover the route, exercise it, and record the expected response. Repeat with a role that should be denied and compare the captured requests. Check the target list and DNS resolution so a misconfigured scanner does not test another system. Review generated traffic and application logs for unintended changes to test data. These are proposed checks, not tests performed for this article. The final report should include tool version, scan time, identities, scope, reachable routes, exclusions, and the evidence needed to reproduce each confirmed finding.

## Related articles

- [Security foundations](../security/foundations.md)
- [Threat modeling](../security/threat-modeling.md)
- [Topic index](../reference/topic-index.md)

## References

OWASP Foundation. (n.d.). *DAST tools*. OWASP Developer Guide. https://devguide.owasp.org/en/06-verification/02-tools/01-dast/

OWASP Foundation. (n.d.). *Web Security Testing Guide*. https://owasp.org/www-project-web-security-testing-guide/

## Editorial and verification record

The OWASP Developer Guide and Web Security Testing Guide were checked on 2026-11-29. The ticket application example and diagram are original illustrations. No scanner was run and no live target was tested. Markdown and internal links were checked automatically; independent technical review is pending.
