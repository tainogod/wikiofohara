# Trace DNS Resolution from Recursive Cache to Authoritative Answer

*A resolver follows referrals, caches records and failures, and returns answers whose trust and freshness depend on delegation and validation.*

**By Wiki of Ohara Editorial · Published December 8, 2026, 12:16 a.m. PST**

![Stub client asks recursive resolver which follows parent referrals to an authoritative DNS answer](../media/diagrams/dns-resolution-feature.svg)

*Figure 1. A recursive resolver traverses referrals on behalf of the client. Credit: Wiki of Ohara Editorial, original diagram. Provenance: RFC 1034 and RFC 9499 role definitions; no live lookup.*

Domain Name System resolution turns a name and record type into a DNS answer or a defined failure. A client commonly asks a recursive resolver, which may answer from cache or query authoritative servers through a chain of referrals. The process is not a single lookup against a universal directory. RFC 1034 describes the delegation and resolver model, while RFC 9499 clarifies current terminology (Mockapetris, 1987a; Hoffman & Fujiwara, 2024).

A practitioner investigating a failed connection must separate name resolution from later TCP or TLS behavior. A correct DNS answer can point to an unavailable service, and a failed DNS query can result from delegation, cache, policy, or transport problems. Seeing one IP address in a local cache does not show how the recursive resolver obtained it or whether every client sees the same view.

This article traces a fictional lookup from a stub resolver to a recursive cache and authoritative source. It explains referrals, caching, negative answers, and DNSSEC’s separate validation role without claiming a live query. The cited DNS RFCs were checked on December 8, 2026. No public zone or resolver configuration was tested for this entry.

## Separate the Client and Resolver Roles

An application usually calls a system resolver through an operating system API. That stub may consult local policy, a hosts file, or a cache before sending a DNS query to a configured recursive service. The recursive resolver accepts the client’s request to find an answer and may perform additional queries. RFC 9499 distinguishes recursion from iterative resolution, in which a querier follows referrals itself (Hoffman & Fujiwara, 2024).

The question includes a name, class, and record type, such as an A or AAAA address record. The same name can have several types with different answers. A recursive resolver can return an answer, a negative response, or an error, depending on the zone and query state. Record the full question and response code before diagnosing a failure; a name alone is insufficient.

Caches exist at several layers: application, operating system, recursive resolver, and sometimes intermediate DNS software. A changed authoritative record may therefore not appear immediately everywhere. The TTL on a returned record constrains normal caching, but local policies and stale-answer features can alter observed behavior. Query the layer of interest explicitly rather than assume a single cache explains all clients.

## Follow Referrals to an Authoritative Source

When a recursive resolver has no useful cached answer, it can begin with a root server and follow a referral to a top-level domain, then a delegation toward the relevant zone. Each step provides information about where to ask next, not necessarily the final record. RFC 1034 outlines this resolver algorithm and the delegation model (Mockapetris, 1987a). The exact query sequence depends on cache contents and implementation.

Suppose a client asks for an address for `host.example.test` in a fictional private test namespace. A resolver may already know the zone’s nameserver from cache; if not, it follows the configured hierarchy or local delegation. The authoritative server returns the record or a statement that it does not exist. This example illustrates roles and does not claim that a real public zone with that name was queried.

Aliases can add more work. A CNAME answer points to another name whose requested type must then be resolved, possibly through another zone. The resulting response can include several records and different TTLs. A referral may also carry address records that help reach the next nameserver, but those are not automatically the final answer to the original question (Mockapetris, 1987a, 1987b).

![DNS answer paths include address record alias target nonexistent name and missing record type](../media/diagrams/dns-resolution-mechanism.svg)

*Figure 2. A cached negative response is not the same as a transport error. Credit: Wiki of Ohara Editorial, original diagram. Provenance: RFC 1035 and RFC 2308; schematic only.*

## Understand Cache Lifetime and Negative Results

A recursive resolver stores eligible answers to avoid repeating the full referral path. TTL is a maximum age expressed in seconds for ordinary record caching, not a guarantee that a record will be served for exactly that time. A resolver may evict data early or apply policy. When investigating propagation, inspect the returned TTL and the authoritative source separately (Mockapetris, 1987b).

Failures can also be cached. RFC 2308 describes negative caching for responses such as a name that does not exist or a requested type absent at an existing name (Andrews, 1998). Those cases have different meanings: NXDOMAIN concerns the name, while NODATA concerns a type at that name. An old negative cache can persist after an authoritative operator creates a record, so “the record exists now” does not settle what a client saw earlier.

A timeout or server failure is different from an authoritative negative answer. Log the response code, authority section, resolver queried, and time. Retrying against a different recursive resolver can reveal differing cache states, but it can also invoke different policies or network paths. Do not label a resolver wrong solely because it disagrees with a freshly changed zone before examining TTL and delegation.

## Distinguish Integrity from Availability

DNSSEC adds signatures and a chain of trust so a validating resolver can reject certain forged or altered data. It does not encrypt DNS queries or guarantee that the addressed service is safe. DNSSEC validation failure may appear to a client as a server error rather than an obviously signed-bad record. The validating resolver’s trust anchor, clock, and zone signatures matter (Hoffman & Fujiwara, 2024).

Transport and policy also influence results. DNS can use UDP or TCP, while encrypted transports and enterprise filters may sit between client and recursive service. A blocked path, truncated response, or split-horizon zone can change what is observed. Troubleshoot the actual resolver and network path rather than treating an authoritative lookup from another environment as conclusive for every client.

An attacker-controlled authoritative response, stale cache entry, or misconfigured delegation can steer clients away from the intended service. The remedy depends on where the wrong data entered. Compare the client response with a controlled query to the authoritative source and relevant parent delegation. Preserve packet and log evidence before cache flushes erase the state under investigation.

![Diagnostic sequence compares client query recursive resolver parent delegation and authoritative zone response](../media/diagrams/dns-resolution-decision.svg)

*Figure 3. A resolution trace identifies the layer that supplied an answer. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Original editorial diagnostic plan based on cited RFCs; not executed.*

## Build a Reproducible Resolution Trace

Start with the exact FQDN, record type, time, client network, and configured recursive resolver. Ask that resolver for the record and capture response code, answer, authority, TTL, and flags. Then query the authoritative servers directly and compare. A tool such as `dig` can support this investigation, but options and output vary; no command was run for this article.

If the answers differ, examine cache age, local overrides, CNAME targets, delegation, and DNSSEC status in that order. A zone transfer, stale secondary, or split-horizon policy may require additional evidence. Avoid changing TTLs or flushing caches before recording the failure, because the operation can make a transient discrepancy impossible to reproduce. Note every change made during troubleshooting.

The article reviewed RFC 1034, RFC 1035, RFC 2308, and RFC 9499. It does not report a measured resolver trace, cache TTL, or DNSSEC validation test. The diagrams represent protocol roles and a diagnostic sequence rather than packet capture. Independent DNS operations review remains pending.

## What's Next?

Pick one name that matters to an application and trace it from the client’s configured recursive resolver to the authoritative source. Capture the complete question, response code, records, TTLs, and time before changing anything. Compare what each layer knew, rather than treating the latest authoritative record as the whole story.

A resolution failure becomes tractable when referral, cache, negative answer, and transport evidence are separated. Keep DNSSEC validation as an integrity question and service reachability as a later network question. Document the exact resolver and view used in any conclusion.

## Related Articles

- [DNSSEC validation](dnssec-validation.md) — distinct related scope.

- [TCP connection lifecycle](tcp-connection-lifecycle.md) — distinct related scope.

- [Network packet capture](network-packet-capture.md) — distinct related scope.

## Sources and References

Andrews, M. (1998). *Negative caching of DNS queries (DNS NCACHE)* (RFC 2308). RFC Editor. https://www.rfc-editor.org/rfc/rfc2308

Hoffman, P., & Fujiwara, K. (2024). *DNS terminology* (RFC 9499). RFC Editor. https://www.rfc-editor.org/rfc/rfc9499

Mockapetris, P. (1987a). *Domain names: Concepts and facilities* (RFC 1034). RFC Editor. https://www.rfc-editor.org/rfc/rfc1034

Mockapetris, P. (1987b). *Domain names: Implementation and specification* (RFC 1035). RFC Editor. https://www.rfc-editor.org/rfc/rfc1035

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
