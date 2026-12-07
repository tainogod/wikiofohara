# Use GitHub OIDC Claims to Grant Narrow Cloud Workload Access

*A workflow can exchange a signed job identity for short lived cloud credentials when the provider checks exact repository, branch, audience, and environment claims.*

**By Wiki of Ohara Editorial · Published Publication timestamp pending main verification**

![GitHub job requests an OIDC token that the cloud provider checks against a trust policy before issuing a narrow role](../media/diagrams/github-oidc-workload-identity-feature.svg)

*Figure 1. The cloud role is granted only after the provider validates token claims. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Editorial schematic based on GitHub OIDC documentation; no live exchange was performed.*

GitHub Actions OpenID Connect (OIDC) gives a job a signed identity token that a cloud provider can exchange for a temporary access credential. The cloud provider still decides whether to trust the issuer, audience, subject, and other claims. This mechanism removes the need to store a long lived cloud key in a repository secret, but it does not make an unsafe workflow safe (GitHub, n.d.-a).

The significant security decision is the provider trust policy. A policy that accepts every job in an organization can hand deployment authority to a workflow that was never intended to deploy. A policy restricted to one repository, branch or protected environment, and expected audience has a much smaller reach. The job permissions and cloud role permissions must both be constrained (GitHub, n.d.-b).

This article traces token issuance, claim matching, credential exchange, and the evidence needed to verify an authorization decision. It uses an illustrative deployment job and does not claim to have run a cloud provider or GitHub workflow. GitHub changed its default subject format for some repositories in 2026, so policy authors must inspect the actual token format rather than copy an old example (GitHub, n.d.-c).

## Identify the Job Before Granting Cloud Authority

OIDC is a federation protocol, not a substitute for authorization. GitHub signs a token for a specific job request; the cloud provider validates the token and evaluates its claims against a trust relationship. A successful trust check authorizes an exchange for a provider credential, whose privileges are separately set by the cloud role. Keep these two decisions distinct when investigating an overbroad deployment.

A token can describe issuer, subject, audience, repository, workflow context, and other properties. The issuer identifies GitHub’s token service; the audience identifies the intended relying party. The subject is especially important because providers commonly bind it to a repository and ref or environment. GitHub documents that the exact subject string can vary by repository history and configuration (GitHub, n.d.-c).

An identifier that is unique today may be reusable after a repository rename or transfer. GitHub introduced an immutable default subject format for repositories created after July 15, 2026, adding owner and repository IDs; older repositories keep the earlier format unless they opt in. Enterprise Server is outside that rollout (GitHub, n.d.-c). A trust policy therefore needs evidence about the repository’s current claim format before a migration.

## Follow the Token Exchange Across Two Trust Boundaries

The job first needs `id-token: write` permission to request an OIDC token. That permission allows a token request; it does not itself grant cloud access. The workflow then passes the token to the provider federation endpoint, normally through a provider supported action. The provider checks signature, issuer, audience, lifetime, and configured claims before issuing its own credential (GitHub, n.d.-a).

Suppose a deployment job runs from a protected `main` branch and requests access to a staging account. The cloud trust policy should recognize the expected repository identity and deployment context, while the resulting cloud role can write only the staging artifacts needed by that job. A pull request job with different claims must not inherit those privileges. This is a design example, not a tested workflow or proof of policy behavior.

An environment claim can add a useful boundary when its protection rules actually gate the job. A subject mentioning an environment does not prove that reviewers, branch restrictions, or secrets protections are configured correctly. Inspect the workflow trigger, environment rules, reusable workflow references, and repository permissions together. GitHub recommends planning the claim strategy before creating the provider trust relationship (GitHub, n.d.-b).

![Four claim fields include issuer audience subject and repository identity in the federation decision](../media/diagrams/github-oidc-workload-identity-mechanism.svg)

*Figure 2. The provider trust condition is tied to actual claim values. Credit: Wiki of Ohara Editorial, original diagram. Provenance: GitHub OIDC reference including 2026 immutable subject rules.*

## Build a Trust Policy from Observed Claims

Start by recording the repository owner and ID, repository ID, allowed workflow or ref, target environment, provider audience, and cloud role. Capture a token from a controlled test job and inspect its nonsecret claims without saving the signed token in public logs. Compare the observed `sub` and `aud` values with the provider condition. The actual claim values, rather than a sample document, are the evidence.

For a newly created repository using immutable subjects, an older name only condition will not match the new subject string. For an older repository, silently assuming the ID bearing format can also fail. A rename or transfer may change the applicable format and require a deliberate trust policy update (GitHub, n.d.-c). Test the expected allow path and at least one deny path after each such change.

Avoid a broad wildcard as a quick fix for a failed exchange. It can conceal a mismatched subject and authorize unrelated branches or repositories. Instead, compare the issuer, audience, subject, workflow event, and provider condition one field at a time. Record the provider decision and cloud role session identity in audit logs. Never paste a live signed token into a ticket or article.

## Account for Workflow and Provider Failure Modes

Short lived credentials reduce the persistence of an exposed static secret, but a malicious job can still use its temporary authority while it runs. A compromised dependency or untrusted code execution path may request the token if the job has `id-token: write`. Split build and deployment jobs, grant OIDC only where needed, and review third party actions before relying on federation alone (GitHub, n.d.-a).

The provider role can be much broader than the OIDC trust relationship. Even a perfectly restricted subject should not receive account wide administration when it only uploads one artifact. Likewise, a narrowly scoped cloud role cannot compensate for a trust policy that lets arbitrary untrusted jobs assume it. Review who can edit the workflow and who can approve the protected environment.

Clock skew, token expiration, issuer configuration, and audience mismatches can cause legitimate exchanges to fail. Treat these as diagnostic signals, not reasons to relax the trust condition. Audit logs may expose the assumed role and time but not every claim that caused the decision. Preserve a controlled test record and provider policy version so a future investigator can reconstruct the exchange.

![Test matrix compares authorized main deployment with an ordinary branch pull request and job lacking OIDC permission](../media/diagrams/github-oidc-workload-identity-decision.svg)

*Figure 3. A working allow path must be accompanied by representative deny paths. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Original editorial test design; no tests were executed.*

## Verify Effective Access and Maintain the Boundary

A useful test matrix includes the intended deployment job, an ordinary branch, a pull request, a renamed repository scenario, and a job without `id-token: write`. Run the matrix in a nonproduction account before deploying. Confirm both allowed and denied exchanges, and then test what the issued cloud credential can actually do. A token request succeeding is not the same as a successful or safely scoped cloud deployment.

Record the workflow commit, provider trust policy, role permissions, GitHub subject format, and the date the claims were observed. Set an owner for reviewing repository moves and branch or environment changes. When a new format is introduced, update the trust policy deliberately and remove the old subject only after verifying that no legitimate job still depends on it (GitHub, n.d.-c).

This article checked GitHub’s current OIDC concept, provider configuration, and reference pages on December 7, 2026. It did not issue a token, inspect this repository’s provider policy, or test a cloud account. The mechanisms here are grounded in GitHub documentation, while deployment fitness depends on the reader’s actual claims and provider controls. Independent technical review remains pending.

## What's Next?

For one deployment workflow, document the exact token claims and the corresponding provider conditions. Then verify a narrow allow case and representative deny cases in a test environment. Keep the role privileges, workflow edit permissions, and environment approvals in the same review record so the trust decision has an accountable owner.

Recheck the subject format after repository creation, transfer, rename, or a claim configuration change. A federation design is successful only when the intended job obtains precisely the authority it needs and other jobs do not. Store the test evidence without retaining live signed tokens.

## Related Articles

- [GitHub Actions permissions](github-actions-permissions.md) — related scope and further explanation.

- [Federated identity](federated-identity.md) — related scope and further explanation.

- [Secrets management](secrets-management.md) — related scope and further explanation.

## Sources and References

GitHub. (n.d.-a). *OpenID Connect*. GitHub Docs. https://docs.github.com/en/actions/concepts/security/openid-connect

GitHub. (n.d.-b). *Configuring OpenID Connect in cloud providers*. GitHub Docs. https://docs.github.com/en/actions/how-tos/secure-your-work/security-harden-deployments/oidc-in-cloud-providers

GitHub. (n.d.-c). *OpenID Connect reference*. GitHub Docs. https://docs.github.com/en/actions/reference/security/oidc

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
