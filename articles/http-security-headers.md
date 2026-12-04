# HTTP Security Headers Set Different Browser Boundaries for Web Responses

*Test transport, script loading, MIME handling, and referrer behavior on real routes instead of treating a header checklist as proof.*

**By Wiki of Ohara Editorial · Published 2026-12-03T00:06:21-08:00**

![A browser receives response headers and applies separate transport, content, MIME, and referrer policies](../media/diagrams/http-security-headers-feature.svg)

*Figure 1. Security headers share a delivery channel but govern distinct browser decisions. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of RFC 6797, CSP Level 3, Referrer Policy, and the Fetch Standard, checked 2026-12-03; no browser was tested.*

HTTP security headers are response fields that influence how a supporting browser handles a resource or origin. They can direct future transport to HTTPS, restrict resources and scripts in a document, prevent certain MIME-type substitutions, or limit referrer information sent with later requests. Each field has its own scope and processing rules. A header's presence alone says little about whether its policy is appropriate or effective for a particular application.

The effective policy is the field value delivered to the client on the relevant response. A server configuration may look correct while a CDN removes a field, a redirect uses different settings, or an error page omits it. Conversely, a proxy may add a second policy that narrows behavior unexpectedly. Review the final response and browser outcome rather than inferring enforcement from an application setting.

This article focuses on four common browser-facing controls: HSTS, CSP, `X-Content-Type-Options`, and `Referrer-Policy`. It explains their different boundaries, rollout choices, and verification methods. A fictional documentation site provides a worked example, not an observed deployment. No CDN, live endpoint, or browser was operated for this revision.

## Separate Origin Transport From Document Policy

`Strict-Transport-Security` (HSTS) tells a conforming user agent to use HTTPS for a host for a declared period after receiving a valid policy over a secure connection. It can also cover subdomains when the owner deliberately uses `includeSubDomains` (Hodges et al., 2012). This is origin transport state, not a per-script allowlist. A first visit without a preloaded policy has a different risk than later visits after the browser stores HSTS.

`Content-Security-Policy` (CSP) applies restrictions to a protected resource, especially which sources may load or execute in a document. Its directives can govern scripts, styles, framing, and other resource classes under the current specification (West & Sartori, 2026). A CSP on the home page does not automatically protect a separate HTML error page that lacks the field. A policy with broad allowances may meet a scanner's presence check while offering a weak boundary.

A site needs both transport and content reasoning. HSTS cannot stop an allowed script from executing, and CSP does not replace TLS configuration or certificate validation. Server-side authorization remains necessary even if the browser enforces both headers. The headers constrain selected browser behavior; they do not certify the application logic or the content a user receives.

## Constrain MIME Handling and Referrer Disclosure

`X-Content-Type-Options: nosniff` tells browsers to use declared MIME types in specified request contexts rather than guessing a more convenient type. The Fetch Standard defines the relevant blocking behavior for script and style requests (WHATWG, 2026). A server must first send accurate `Content-Type` values. If a deployment labels a JavaScript bundle incorrectly, `nosniff` can expose that error by blocking the resource.

`Referrer-Policy` governs how much information from the current document's URL accompanies later navigation or resource requests. The policy can reduce leakage of path or query details to another origin, though the exact result depends on the selected directive and request context (Farolino, 2026). It does not erase information already sent through a link, form, script, or server log. Choose a directive for the site's privacy and workflow needs, then observe actual requests.

A documentation site might serve HTML, JavaScript, JSON, downloads, redirects, and error pages. Those responses need different reasoning: CSP belongs to the document's content boundary, MIME correctness matters for executable resources, and HSTS concerns host transport state. Record what each response should carry rather than pasting one undifferentiated set onto every path. A route inventory is a better starting point than a scanner score.

![HSTS, CSP, nosniff, and Referrer-Policy each act at a different browser decision point](../media/diagrams/http-security-headers-scope.svg)

*Figure 2. The four controls are mapped to the behavior they govern. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original summary of RFC 6797, CSP Level 3, Referrer Policy, and Fetch, checked 2026-12-03; no measured browser outcome is shown.*

## Deploy Through Every Response Path That Matters

Imagine a fictional documentation site where the application sets CSP and referrer policy while a CDN adds HSTS and `nosniff`. A reviewer fetches the home page, deep article, 404 page, JavaScript bundle, and redirect from the public edge. They compare delivered fields with the intended policy for each content type. If the 404 page renders untrusted text but lacks CSP, the home page's CSP does not fill that gap. This is a hypothetical review, not a test of a named site.

HSTS rollout deserves care. Before enabling `includeSubDomains`, inventory every subdomain and confirm it can use HTTPS as required. Choose a duration with a recovery plan because browsers may retain policy after a server-side rollback. A preload submission creates a different operational commitment and should follow a separate review. The RFC describes HSTS processing, but an operator must verify the site's actual host and subdomain estate (Hodges et al., 2012).

CSP can begin in report-only mode to reveal resource loads that a proposed enforced policy would affect. Review reports cautiously because they may contain noise or sensitive URL details. Replace broad script allowances with a design that supports the application's legitimate behavior rather than leaving an unsafe exception indefinitely. Multiple CSP fields may all constrain a document, so inspect the final response chain when an application or CDN adds another one (West & Sartori, 2026).

## Diagnose Presence Without Confusing It With Enforcement

A command-line request can show fields delivered for one URL, but it cannot alone demonstrate browser storage of HSTS or execution under CSP. A browser test can show blocked resources, an upgraded navigation, or a reduced referrer under a specific version and path. Capture both observations and the response that produced them. Repeat on representative error, redirect, and cached responses rather than extrapolating from the home page.

A policy can also fail through compatibility pressure. An overly restrictive CSP may break a legacy page, prompting a broad exception that undercuts the intended protection. An HSTS subdomain rule may make an HTTPS-incompatible legacy host unreachable. A strict referrer setting may remove data an application workflow expected. The right decision records the tradeoff and tests the narrowest workable policy, rather than disabling every header after one failure.

Browser support and specification details evolve. CSP Level 3 was a W3C Working Draft dated October 27, 2026, while the Fetch Standard is a living standard (West & Sartori, 2026; WHATWG, 2026). Test supported client versions and record the specification or browser version used to interpret a result. A non-browser API client may ignore browser security fields entirely, so server-side checks still matter.

![A verification matrix checks routes, delivered fields, browser behavior, and exceptions separately](../media/diagrams/http-security-headers-verification.svg)

*Figure 3. A route-level test links policy intent to delivered fields and observed behavior. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of the cited specifications, checked 2026-12-03; the matrix is a test plan, not a completed audit.*

## Verify the Policy as a Running System

Build a route inventory that includes HTML documents, API responses, scripts, redirects, errors, and downloads. For each relevant route, record the intended header, final edge response, and client behavior to be tested. Inspect CDN and application configuration together to find duplicate or stripped fields. Record the response date, cache state, and browser version with each observation.

Test one behavior per control. For HSTS, verify how a supported browser handles a later HTTP navigation after receiving the secure response. For CSP, load representative pages and observe permitted and blocked resources. For `nosniff`, check correct MIME labels and the browser's handling of a controlled mismatch. For referrer policy, inspect the request sent to a controlled cross-origin destination. These are proposed tests; none was run for this article.

For this revision, RFC 6797, the October 2026 CSP Level 3 draft, the March 2026 Referrer Policy editor's draft, and the November 2026 Fetch Standard were checked as primary sources. Article structure, relative links, metadata, and SVG XML were checked locally. No live header, CDN, or browser behavior was measured. Independent web-security review remains pending.

## What's Next?

Choose one public route and trace its response from origin through edge to browser. State the exact threat each proposed field should reduce, then verify the delivered value and one relevant browser behavior. Record exceptions with the route and reason rather than weakening an entire site's policy silently.

Expand the check to redirects, errors, scripts, and other content types that matter to the application. Revisit it after a CDN, identity provider, or frontend deployment changes the response path. The goal is evidence that the right policy reaches the right browser context, not a collection of header names.

## Related Articles

- [Content Security Policy](content-security-policy.md)
- [TLS 1.3 handshake](tls-1-3-handshake.md)
- [Threat modeling](../security/threat-modeling.md)

## Sources and References

Farolino, D. (Ed.). (2026). *Referrer Policy* (Editor's Draft, March 20). World Wide Web Consortium. https://w3c.github.io/webappsec-referrer-policy/

Hodges, J., Jackson, C., & Barth, A. (2012). *HTTP strict transport security (HSTS)* (RFC 6797). RFC Editor. https://www.rfc-editor.org/rfc/rfc6797

West, M., & Sartori, A. (Eds.). (2026). *Content Security Policy Level 3* (Working Draft, October 27). World Wide Web Consortium. https://www.w3.org/TR/CSP3/

WHATWG. (2026). *Fetch Standard* (Living Standard, November 30). https://fetch.spec.whatwg.org/

## About the Author

Wiki of Ohara Editorial prepared this article. No individual author, credential, or independent technical reviewer is attributed to this revision.
