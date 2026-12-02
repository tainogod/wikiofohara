# Content Security Policy

> **Last updated:** 2026-12-02 20:00 UTC
>
> **Article status:** Researched draft · **Scope:** Browser enforcement of Content Security Policy for a web document · **Sources checked:** 2026-12-02 · **Technical review:** pending

**Content Security Policy (CSP)** is a browser-enforced policy that constrains which resources a web page may load or execute. It is typically delivered in the `Content-Security-Policy` HTTP response header. CSP can reduce the effect of some cross-site scripting and resource-injection defects by limiting script execution and other resource fetches. It does not repair an unsafe application, make untrusted HTML safe to render, or replace output encoding and input handling. This article focuses on the policy mechanism and a practical deployment workflow (Mozilla, n.d.-a).

## Background and terminology

A policy consists of directives. Fetch directives such as `script-src`, `style-src`, `img-src`, and `connect-src` specify allowed sources for particular resource types. `default-src` provides a fallback for some resource categories when a specific directive is absent. Other directives address framing, form targets, and related behavior. The exact fallback rules matter: a page can appear to have a restrictive default while an explicitly broad `script-src` permits more than intended. Browser support and directive semantics should be checked for the clients the site serves (Mozilla, n.d.-a).

For scripts, a source list may name hosts, hashes, or a cryptographic nonce. A nonce is a fresh unpredictable value generated for a response and attached to scripts that the server intends to execute. Reusing a static nonce defeats the point because injected content could learn and reuse it. Hashes bind permission to exact inline script content. Host allowlists can be difficult to maintain and may be weaker than a carefully designed nonce- or hash-based policy, especially when a trusted host serves attacker-controlled JavaScript (Mozilla, n.d.-a, n.d.-b).

## Mechanism

When the browser receives a document response, it parses the CSP header and records the effective policy for that document. Before loading a resource or executing a script, it checks the relevant directive. If the action is not allowed, the browser blocks it and may generate a violation report if reporting is configured. The policy applies in the browser context; it does not stop a server from exposing data through an API to a caller who already has access. It also does not police native applications or every embedded browser identically (Mozilla, n.d.-a).

```mermaid
flowchart TD
  A["Document response and CSP"] --> B["Browser parses directives"]
  B --> C["Resource request or script"]
  C --> D["Match allowed source"]
  D --> E["Load or block"]
```

*Figure 1. Original editorial browser-enforcement diagram. Alt text: the browser reads a document's CSP, compares each attempted resource or script with its directives, then loads or blocks it. Provenance: created from Mozilla CSP documentation; no external visual is reused.*

The `script-src` directive is especially important because script execution can read page data and act with the user's session. A policy that includes `'unsafe-inline'` broadly permits inline script and weakens this defense. Nonces or hashes allow specific inline scripts without a blanket permission. The `'strict-dynamic'` keyword can extend trust from a nonce- or hash-authorized script to scripts it loads dynamically, which changes how host expressions are interpreted in supporting browsers. It should be used with a clear understanding of the site's loader behavior (Mozilla, n.d.-b).

## Applications and worked example

Imagine a **hypothetical** documentation site that serves its own JavaScript bundle and images, makes requests to one API, and has no third-party widgets. A proposed policy could begin with `default-src 'none'`, then explicitly allow the site's script, image, style, and API destinations. The team would inspect actual network requests and decide whether the script should be authorized by a nonce or hash. A copied policy from another site is unlikely to fit because each page's resource graph differs. The policy should be tested on all important page types, including error and login pages.

Roll out in report-only mode first when feasible, collect violations, and separate genuine application requirements from blocked injections or browser extensions. Report-only mode provides visibility but does not block a violating load. After fixing legitimate breakage, enable enforcement and continue monitoring. A violation count alone does not say whether users are protected: a policy may be too permissive, or reports may be lost. Record the exact policy header, page URL, browser versions, and representative observed outcomes during testing. This example is a deployment plan, not a claim that a site was tested for this article (Mozilla, n.d.-a).

Consider a reflected input defect that inserts a `<script>` element into a page. If the script has no permitted nonce or hash and no other allowance applies, a restrictive CSP can block its execution. The defect still exists and should be fixed with context-appropriate output encoding or safe DOM APIs. If the application uses a permissive `script-src`, a dangerous script source, or an attacker-controlled trusted script, the CSP may offer little protection. The distinction between fixing the injection and limiting its effects is essential.

## Failure modes, tradeoffs, and open questions

Policies frequently break legitimate features during initial deployment, encouraging broad exceptions. Adding `https:` or `'unsafe-inline'` merely to silence reports may erase the intended protection. Third-party scripts can introduce dynamic dependencies and make a policy hard to maintain. A nonce-based approach requires dynamic response generation and careful caching; a cache that serves the same nonce with user-influenced content can undermine the boundary. Hash-based policies require updates whenever exact script content changes (Mozilla, n.d.-a, n.d.-b).

CSP reports can contain URLs or other sensitive context. Collect and retain them under an appropriate privacy policy, and avoid treating reports as trusted commands. Browser extensions and local conditions may generate noise. Also distinguish CSP from headers with related but different roles: `Strict-Transport-Security` concerns HTTPS use, and `frame-ancestors` concerns embedding the protected page. A sound web security program checks all relevant controls independently rather than calling any single header a complete defense.

## Related articles

- [Indirect prompt injection defenses](indirect-prompt-injection-defenses.md)
- [Static application security testing](static-application-security-testing.md)
- [Web security topics](../reference/topic-index.md)

## References

Mozilla. (n.d.-a). *Content Security Policy (CSP)*. MDN Web Docs. https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP

Mozilla. (n.d.-b). *Content-Security-Policy: script-src directive*. MDN Web Docs. https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/script-src

## Editorial and verification record

Mozilla's CSP guide and `script-src` reference were checked on 2026-12-02. The hypothetical site and diagram are original. No browser, header, or violation report was tested for this article. A production rollout needs browser-specific checks and actual page inventory. Independent technical review is pending.
