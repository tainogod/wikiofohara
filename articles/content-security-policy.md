# Content Security Policy Limits What a Browser May Load and Execute

*CSP can constrain injected scripts and resource loading, but effective protection depends on directive semantics, trustworthy nonces, tested page behavior, and continued application fixes.*

**By Wiki of Ohara Editorial · Published 2026-12-02T12:06:30-08:00**

![A document response provides a CSP that the browser applies to scripts, connections, images, and framing decisions](../media/diagrams/content-security-policy-feature.svg)

*Figure 1. The browser enforces policy for a document's attempted actions. Credit: Wiki of Ohara Editorial, CC BY 4.0. Provenance: original 1600 × 900 SVG based on the W3C Content Security Policy Level 3 working draft; no browser test is depicted.*

Content Security Policy (CSP) is a browser-enforced set of restrictions on what a web document may load or execute. A server usually sends it in the `Content-Security-Policy` HTTP response header, and the browser evaluates relevant actions against its directives. CSP can reduce the impact of some script-injection defects by blocking unapproved execution. It cannot make unsafe application code safe or replace context-aware output encoding (World Wide Web Consortium [W3C], 2026; OWASP Foundation, n.d.).

The central deployment problem is fitting a policy to the site's actual resource graph without opening broad exceptions. A documentation page may need local scripts, images, fonts, and an API connection, while a login page may have a different set. A copied policy can silently allow too much or break legitimate behavior. The browser's effective decision also depends on directive fallback rules and support in the clients being served.

This article explains the policy model, script authorization, a staged rollout, and failure modes. A hypothetical documentation site supplies the example, but no browser, response header, or violation endpoint was operated for this article. The examples are planning illustrations rather than measured protection. The W3C Level 3 working draft and OWASP deployment guidance are the principal sources (W3C, 2026; OWASP Foundation, n.d.).

## Read directives as browser decisions, not labels

Fetch directives constrain categories of resources. For example, `script-src` governs script sources, `img-src` images, `connect-src` script-initiated network connections, and `style-src` styles. `default-src` supplies a fallback for certain fetch directives when they are absent. An explicitly specified directive does not inherit the default's stricter values merely because the default looks safe (W3C, 2026).

Other directives answer different questions. `frame-ancestors` controls which parents may embed the protected document; `form-action` restricts form submission destinations; `base-uri` constrains the document's base URL. They are not interchangeable with `frame-src`, which controls frames loaded by the document. A team should map each requirement to its actual directive instead of grouping every source under one broad allowlist.

The browser applies a policy to a particular response and checks attempted loads or execution in that document's context. It may block a disallowed action and generate a violation report when reporting is configured. This does not stop a server-side API from returning data to an already authorized caller or govern a native application. The boundary is the participating browser and the document that received the policy (W3C, 2026).

Multiple page types may receive different policies. A content page that needs no script can use a smaller allowance than a rich editor, and an error page should not accidentally omit the header. Inventory pages, redirects, embedded contexts, and third-party dependencies before choosing a site-wide rule. The result should be a written policy rationale, not just a long header string.

## Authorize scripts with deliberate source rules

Script execution is a high-value target because an injected script can read page content and act within the user's browser session. A broad `'unsafe-inline'` allowance can permit many inline scripts that a restrictive policy would block. Host allowlists can also be undermined when an allowed host serves attacker-controlled code. OWASP recommends nonce- or hash-based approaches for strong script restrictions where the application can support them (OWASP Foundation, n.d.).

A nonce is a fresh unpredictable value placed in the response policy and on the specific script element the server intends to authorize. It must change for each response; a static value ceases to distinguish trusted server output from later injection. Caching needs care because a response and its embedded nonce must remain paired. A hash authorizes the exact inline content it covers, so a script edit requires a new hash (W3C, 2026).

`'strict-dynamic'` can extend trust from a nonce- or hash-authorized script to scripts it loads dynamically in supporting browsers. That changes the role of host expressions in those browsers and can surprise a team expecting a simple host allowlist. Review the trusted loader's behavior before relying on it. A compromised authorized loader can still introduce unwanted code (W3C, 2026).

The policy should also consider `object-src`, `base-uri`, and other directives relevant to the page. Each addition should have a use case and an owner. If a third-party widget requires `https:` or a broad wildcard, evaluate whether the widget is necessary rather than automatically accepting a weaker boundary. CSP is a defense layer that needs maintenance as dependencies change.

![A script authorization decision compares a fresh nonce or exact hash with broad inline and host allowances](../media/diagrams/content-security-policy-scripts.svg)

*Figure 2. Script allowances differ in what they bind and how easily they broaden trust. Credit: Wiki of Ohara Editorial, CC BY 4.0. Provenance: original 1600 × 900 SVG based on W3C Level 3 source expressions and OWASP guidance; it is a qualitative comparison, not a browser benchmark.*

## Roll out a policy against real page behavior

Imagine a hypothetical documentation site with a same-origin script bundle, local images, and calls to one API. Begin with a candidate policy that denies unneeded resource types and explicitly permits the necessary script, image, style, and connection paths. Decide whether a nonce, hash, or external script source best fits each page. Do not copy an example header into production without mapping these dependencies.

Use `Content-Security-Policy-Report-Only` to observe candidate violations before enforcement when feasible. Report-only mode does not block the violating action; it is a diagnostic step (W3C, 2026). Exercise login, search, editing, error, and embedded views in supported browsers, then separate genuine breakage from extension or injected-content noise. A zero-report dashboard does not prove a restrictive policy was delivered.

After correcting legitimate breakage, send an enforcing `Content-Security-Policy` header and repeat the representative journeys. Inspect the response header actually received by the browser, not only a server configuration file. Confirm that intended resources load and a controlled disallowed action is blocked. Record the browser version, page, policy value, and observation rather than claim universal coverage from one test.

Violation reporting needs its own design. Reporting endpoints must accept untrusted client-supplied data and may receive URLs containing sensitive query information. Limit access and retention, and avoid treating a report as a command to relax policy. Reports help detect unexpected behavior, but they can be incomplete or noisy. This article performed none of these tests or report collection.

## Distinguish protection from common false confidence

CSP does not repair cross-site scripting. A reflected HTML injection remains a defect even when a current policy prevents one script from executing. Fix unsafe output handling and DOM construction, then use CSP to reduce the effect of missed defects. A policy that permits the injected path may not block it at all (OWASP Foundation, n.d.).

Permissive exceptions can accumulate during rollout. Adding `'unsafe-inline'`, a broad scheme source, or a wildcard solely to silence reports may undermine the original goal. A host that serves user-controlled JavaScript can also make a narrow-looking allowlist unsafe. Review the authority each source grants, not just the number of entries in the header.

Nonces and hashes have operational failure modes. A nonce reused across responses or exposed to attacker-controlled markup may lose its intended boundary; a hash can become stale after a deploy. A dynamic loader authorized with `'strict-dynamic'` can expand the script trust graph. Test the server's cache and templating behavior as well as browser enforcement.

Browser implementations and page contexts can vary. A report-only test in one browser is not evidence that every supported client enforces the same rule. Framing protection, mixed content, transport security, and cookie controls also solve different problems. Record the versions and conditions tested, and leave unsupported or unobserved paths as explicit gaps.

![A rollout matrix separates report-only observation, enforced blocking, application fixes, and privacy-safe report handling](../media/diagrams/content-security-policy-rollout.svg)

*Figure 3. A rollout has distinct observation and enforcement gates. Credit: Wiki of Ohara Editorial, CC BY 4.0. Provenance: original 1600 × 900 SVG of proposed review gates based on W3C and OWASP guidance; no measured site result is shown.*

## Maintain policy as the application changes

Assign an owner for each permitted script source and external dependency. When a new widget, API, or build process arrives, review the policy with the feature rather than add an exception after users report breakage. Keep the header under version control and link changes to the behavior they enable. This makes later removal of unused allowances possible.

Monitor violation reports without equating their volume with attack volume. A browser extension or local software can cause a report, while an unsafe but permitted script may cause none. Investigate a representative sample and compare the effective header with the intended configuration. Preserve privacy controls around stored report URLs.

Run controlled negative tests after material changes. An inline script lacking an authorized nonce or hash should be blocked under the intended script policy; an approved script should still run. Check framing and form destinations separately if those directives are in scope. These are proposed checks, not results from a deployed site.

Keep CSP in a broader web security program. Code review, output encoding, safe DOM APIs, dependency control, and application tests address causes that CSP cannot remove. The most defensible claim is narrow: a named policy, on named pages and browsers, blocked named actions in observed tests. Anything broader needs additional evidence.

## What's Next?

Inventory one page's scripts, connections, images, styles, forms, and embedding needs. Write a candidate policy with a reason for every allowance, then observe it through report-only mode in representative browsers. Fix breakage without treating every report as a reason to broaden the rule.

Enable enforcement in a controlled rollout and test both allowed and disallowed actions. Record the exact header and browser observations, then revisit the policy when the page changes. This article remains a researched draft because no header, browser, or reporting endpoint was tested and no independent technical review was performed.

## Related Articles

- [HTTP Security Headers](http-security-headers.md)
- [Cross-Site Request Forgery](cross-site-request-forgery.md)
- [Dynamic Application Security Testing](dynamic-application-security-testing.md)

## Sources and References

OWASP Foundation. (n.d.). *Content Security Policy cheat sheet*. OWASP Cheat Sheet Series. https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html

World Wide Web Consortium. (2026). *Content Security Policy Level 3* [Working draft]. https://www.w3.org/TR/CSP3/

## About the Author

Wiki of Ohara Editorial prepares researched reference material for practitioners in information technology, cybersecurity, infrastructure, GitHub, and artificial intelligence. No individual credential, browser test, deployed policy, report collection, or independent reviewer is asserted for this article.
