# HTTP security headers

> **Last updated:** 2026-12-03 08:00 UTC
>
> **Article status:** Researched draft · **Scope:** Browser-facing HTTP response headers that constrain selected web security behaviors · **Sources checked:** 2026-12-03 · **Technical review:** pending

**HTTP security headers** are response fields that tell a browser how to handle selected security-sensitive behaviors for a resource or origin. They can require HTTPS, restrict content execution, limit framing, control referrer information, or prevent MIME-type guessing. They are effective only when delivered in the right response and interpreted by a supporting client. They do not replace application authorization, safe coding, or transport configuration. This article maps the main browser-facing controls and shows how to test a policy set without treating a header checklist as proof of security (Mozilla, n.d.-a).

## Background and terminology

An HTTP response consists of a status line, fields, and a body. Some fields describe the representation, while others influence browser security decisions. The browser applies each field according to its own specification and the context of the response. A header served on a login page may protect that page but not a separate HTML response that omits it. A proxy can also add, replace, or strip fields. The effective policy is what the browser receives, not simply what an application configuration file says it intended to send (Mozilla, n.d.-a).

The prominent controls have different scopes. `Strict-Transport-Security` (HSTS) tells a browser to use HTTPS for a host on future visits. `Content-Security-Policy` (CSP) constrains resource loading and execution in a document. `X-Content-Type-Options: nosniff` tells the browser to respect declared MIME types in specified contexts. `Referrer-Policy` controls how much referring URL information is sent on navigation and resource requests. `Permissions-Policy` governs access to selected browser features. These controls are related by delivery mechanism, not by a single shared enforcement rule (Mozilla, n.d.-a, n.d.-b, n.d.-c).

## Mechanism

When the browser receives an HTTPS response, it parses applicable security fields and stores or applies state according to each header's rules. HSTS is stateful across requests for the named host; the browser needs to receive a valid HSTS response over HTTPS before the policy applies, unless the host is preloaded. CSP is evaluated against attempted loads and script execution for the document. A referrer policy changes what request metadata later leaves the page. A `nosniff` instruction changes how declared content types are treated. One field cannot stand in for another (Mozilla, n.d.-b, n.d.-c).

```mermaid
flowchart TD
  A["Server or proxy response"] --> B["Browser parses fields"]
  B --> C["Origin transport policy"]
  B --> D["Document content policy"]
  B --> E["Request metadata policy"]
```

*Figure 1. Original editorial map of header effects. Alt text: a browser parses response fields and applies separate transport, document-content, and request-metadata policies. Provenance: created from Mozilla HTTP header documentation; no external image is reused.*

Correct deployment starts with an inventory of routes and content types. HTML documents, API JSON, downloads, error pages, and redirects may need different headers. A CSP for HTML has a different purpose from MIME correctness on a script response. HSTS should be planned for the whole host and potentially its subdomains; adding `includeSubDomains` before every subdomain supports HTTPS can break access. A server should set accurate `Content-Type` values before using `nosniff` to enforce them. These choices require testing, not copying a universal header string (Mozilla, n.d.-b, n.d.-c).

## Applications and worked example

Consider a **hypothetical** documentation site served through a CDN. The application configures CSP and `Referrer-Policy`, while the CDN adds HSTS and `X-Content-Type-Options`. A reviewer requests the home page, a deep article, a 404 page, a JavaScript bundle, and a redirect, then records the fields actually delivered at the edge. If the 404 page omits CSP and renders user-controlled text, it remains a separate exposure despite the home page's strong policy. If the JavaScript bundle has an incorrect content type, `nosniff` may block it, revealing a deployment bug rather than a reason to remove the header.

The reviewer then exercises browser behavior. For HSTS, they inspect whether the host is stored and whether a later HTTP navigation upgrades to HTTPS. For CSP, they test allowed and blocked resources on representative pages, using report-only mode during rollout when appropriate. For referrer policy, they examine a cross-origin request to see what URL detail leaves the site. These are suggested tests; no CDN or browser was used for this article. A command-line header fetch can establish delivered fields but cannot by itself prove browser enforcement.

Header precedence and duplication need attention. A proxy may emit a second CSP field, and the browser may enforce multiple policies together rather than taking only the last one. An application may send a `Referrer-Policy` field while an HTML element supplies a narrower rule for one link. A route may cache an older response after the configuration changes. Diagnose the actual response chain, cache behavior, and browser result before changing a setting. Keep the intended policy in version control with a route-by-route rationale.

## Failure modes, tradeoffs, and open questions

Security scanners often score whether particular headers are present. Presence is a weak measure. A CSP containing broad script allowances may provide little protection, while an HSTS header with a tiny duration may not meet the intended operational goal. A header on one response does not prove coverage across the site. Some controls apply only to browsers and do not protect API clients that ignore them. The right review tests the behavior and the scope of each field (Mozilla, n.d.-a).

Compatibility can also drive risky shortcuts. A legacy page with inline scripts may fail under a restrictive CSP, tempting a team to add `'unsafe-inline'`. A subdomain with no HTTPS may make HSTS `includeSubDomains` unsafe to enable. A `Referrer-Policy` that is too strict can remove analytics or workflow data that an application expects. Record the requirement, choose the narrowest workable policy, and test it across supported browsers. Where a browser lacks support, rely on server-side authorization and safe application behavior rather than assuming the header enforced a boundary.

Treat header changes as code changes with deployment and rollback plans. Capture the exact response observed, browser versions, known exceptions, and date. Independent review should check that the proposed fields are appropriate for the site's real pages and data flows. Revisit the policy when a CDN, identity provider, third-party script, or application route changes.

## Related articles

- [Content Security Policy](content-security-policy.md)
- [TLS 1.3 handshake](tls-1-3-handshake.md)
- [Web security topics](../reference/topic-index.md)

## References

Mozilla. (n.d.-a). *HTTP headers*. MDN Web Docs. https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers

Mozilla. (n.d.-b). *Strict-Transport-Security header*. MDN Web Docs. https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Strict-Transport-Security

Mozilla. (n.d.-c). *X-Content-Type-Options header*. MDN Web Docs. https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-Content-Type-Options

Mozilla. (n.d.-d). *Referrer-Policy header*. MDN Web Docs. https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referrer-Policy

## Editorial and verification record

Mozilla's header references were checked on 2026-12-03. The figure and CDN scenario are original. No live headers, browser, or CDN were tested; the worked example states a verification plan. Browser support and routing behavior require checks against the actual deployment. Independent technical review is pending.
