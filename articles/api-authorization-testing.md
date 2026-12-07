# Test API Authorization Across Objects, Functions, and Tenant Boundaries

*A repeatable identity and resource matrix reveals access decisions that successful login, hidden buttons, and ordinary happy path tests cannot establish.*

**By Wiki of Ohara Editorial · Published Publication timestamp pending main verification**

![Authorization decision crosses identity operation object and expected policy result](../media/diagrams/api-authorization-testing-feature.svg)

*Figure 1. Each API test states a specific policy assertion. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Editorial synthesis of OWASP API1 API3 and API5; no application was tested.*

API authorization testing checks whether an authenticated principal can perform a particular operation on a particular object or field. Authentication establishes identity; it does not decide which records the identity may read or change. OWASP lists broken object level authorization and broken function level authorization as distinct risks in its 2023 API Security Top 10 (OWASP, 2023a, 2023b).

A user interface can hide an action while the underlying endpoint still accepts it. Conversely, a server may correctly deny an operation but return a confusing error that makes a test appear successful. A useful test therefore names the actor, operation, object, tenant, expected decision, observed response, and server side effect. It checks the policy result rather than the screen alone.

This article develops a defensive matrix for a fictional project API and explains how to collect trustworthy evidence. It distinguishes object, function, and property checks, then covers negative tests, race conditions, and maintenance. No production endpoint was queried for this entry. The 2023 OWASP API categories were checked on December 7, 2026.

## Define the Authorization Decision Precisely

A useful authorization statement has five elements: principal, action, resource, context, and result. “Alice may read project 17 in tenant A” is narrower than “Alice is logged in.” Context might include ownership, role, membership, project state, or time. A test should make the applicable rule explicit so a denied request cannot be mistaken for a transport failure.

Object level authorization asks whether the caller can reach a particular record identified in a URL, body, or indirect lookup. OWASP API1:2023 describes the risk when an endpoint accepts a client supplied object identifier but fails to enforce the user’s access policy for that object (OWASP, 2023a). The identifier’s unpredictability is not a substitute for a policy check.

Function level authorization asks whether the caller may perform the endpoint’s operation at all. An analyst might read a report but not approve or delete it; a hidden button does not enforce this distinction. Property level authorization covers which fields a caller may see or modify within an otherwise accessible object. Separate test cases are needed for these three scopes (OWASP, 2023b, 2023c).

## Create a Small Identity and Resource Matrix

For a fictional incident tracking API, prepare four controlled identities: owner, same tenant colleague, other tenant user, and administrator. Prepare one object owned by each relevant identity, plus an object in another tenant. Record expected reads, updates, approval, deletion, and sensitive field visibility before sending requests. The test data must be clearly synthetic and disposable.

For each request, hold the method and body constant while changing one identity or object identifier. A forbidden cross tenant read should remain forbidden even if the caller guesses the identifier. Then hold identity and object constant while changing the operation. This isolates the rule that failed and prevents a broad “API access works” conclusion from hiding an object or function error.

Include both allowed and denied cases. If every test expects denial, an outage or bad authentication configuration can make the whole suite appear to pass. Verify that the owner can read the intended object, that a permitted colleague has the expected limited action, and that cross tenant requests fail without changing the object. This is a proposed design, not a result from a live service.

![Four controlled test identities include owner peer other tenant and scoped administrator](../media/diagrams/api-authorization-testing-mechanism.svg)

*Figure 2. Positive and negative cases expose different authorization boundaries. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Original illustrative test design for a fictional incident API.*

## Check Responses and Server Side Effects

A status code is an observation, not the whole decision. An endpoint might return 403 but still enqueue a job or write a partial update. After a denied mutation, re-read the object with an authorized account and inspect audit records or task queues when available. The authorization assertion is that the forbidden effect did not occur, not only that an error message appeared.

Test every location where an object reference can enter: path segment, query parameter, JSON field, bulk array, and linked resource. Nested objects can inherit a parent check incorrectly; a comment ID may belong to a different incident than the URL parent. Compare the returned parent, child, and tenant binding in the server’s data model. OWASP warns that simple user ID comparison can be insufficient (OWASP, 2023a).

For property tests, submit an allowed update with an extra privileged field and verify that the server rejects or ignores the extra change according to its contract. For reads, compare low privilege and high privilege responses for secret or administrative fields. Scrub private values from test reports. A clean response body cannot prove that downstream asynchronous actions were also authorized.

## Avoid False Confidence from Happy Path Automation

A test suite can miss an authorization defect if all test users share the same tenant or administrator role. Create fixtures that represent denied relationships, including a recently revoked membership and a resource transferred between owners. Reset state between tests so one case cannot accidentally grant rights to the next. Record fixture IDs only in protected test artifacts.

Policies can change with object state. An approval operation may be valid before a deadline and invalid afterward; an incident may become read only after closure. Test the boundary state and concurrent requests where the system claims to enforce state dependent access. Race testing needs controlled infrastructure and careful cleanup. This article does not assert that any named API is vulnerable.

Infrastructure layers can obscure results. A gateway may reject one route while a direct service path still permits it, and caching can serve data under the wrong identity. Inspect authorization at the enforcement point and test each exposed route. Do not send aggressive tests to systems without authorization. Defensive test plans should define accounts, rate limits, evidence handling, and a stop condition.

![Denied request is followed by response observation object readback and audit inspection](../media/diagrams/api-authorization-testing-decision.svg)

*Figure 3. Postconditions detect forbidden effects after an error response. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Original editorial test workflow; no live result is claimed.*

## Make Authorization Evidence Part of Release Review

Store the policy statement alongside tests, not only in a ticket. A regression suite should show actor, resource relationship, action, expected outcome, response, and postcondition. When a product adds a new endpoint or property, derive new cases from the policy matrix. Reviewers can then see why an access path was intended rather than reverse engineer assertions from code.

Classify a failure by its actual boundary. A cross tenant object read points to object access; an ordinary user invoking administrator export points to function access; a field leak points to property access. These distinctions guide the fix, but a single request can involve more than one boundary. Confirm the fix with the original failing case and neighboring allowed cases (OWASP, 2023a, 2023b, 2023c).

The OWASP category definitions and guidance were source checked for this article. No application, fixture, or automated authorization suite was executed here, and no failure count is reported. The matrix is an illustrative method that must be adapted to the system’s actual policy and data model. Independent technical review of this article remains pending.

## What's Next?

Begin with one sensitive API resource and write the actor by action by object matrix before writing automation. Create controlled identities in two tenants and run both positive and negative cases. For mutations, verify the persistent state after denial. Keep the request and postcondition evidence with the policy version.

Expand the matrix whenever an endpoint, role, object relationship, or field changes. A reliable suite proves that intended access still works while forbidden access produces no effect. It also leaves enough evidence for a reviewer to distinguish a policy defect from a broken test setup.

## Related Articles

- [Authorization models](authorization-models.md) — related scope and further explanation.

- [Input validation](input-validation.md) — related scope and further explanation.

- [Threat modeling with STRIDE](threat-modeling-with-stride.md) — related scope and further explanation.

## Sources and References

OWASP. (2023a). *API1:2023 Broken object level authorization*. OWASP API Security Top 10. https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization/

OWASP. (2023b). *API5:2023 Broken function level authorization*. OWASP API Security Top 10. https://api-security.owasp.org/editions/2023/en/0xa5-broken-function-level-authorization/

OWASP. (2023c). *API3:2023 Broken object property level authorization*. OWASP API Security Top 10. https://api-security.owasp.org/editions/2023/en/0xa3-broken-object-property-level-authorization/

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
