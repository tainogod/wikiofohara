# Software bill of materials

> **Last updated:** 2026-11-29 13:33 UTC

> **Article status:** Researched draft · **Scope:** component inventory for a released software artifact · **Sources checked:** 2026-11-29 · **Technical review:** pending

A **software bill of materials** (SBOM) is a structured inventory of the components and relationships in software. It lets a producer describe what went into a particular release and lets a consumer ask whether an affected component may be present. An SBOM is an evidence input, not proof that the listed software is safe, complete, or exploitable (National Telecommunications and Information Administration [NTIA], 2021; Cybersecurity and Infrastructure Security Agency [CISA], 2025).

## Background and terminology

An SBOM may describe direct dependencies, transitive dependencies, internally developed modules, and the product that contains them. Its usefulness depends on identity and context: a component name without a supplier, version, or relationship can match several unrelated packages. The 2021 NTIA minimum elements grouped expectations into data fields, automation support, and practices. CISA's 2025 minimum-elements document refines that baseline and discusses validation, component relationships, and using SBOM data with security advisories (NTIA, 2021; CISA, 2025).

Common interchange formats include SPDX and CycloneDX. A format choice affects tooling and fields but cannot fix a component inventory that omits embedded libraries, bundles, or generated artifacts. The **product version** and build or release identity matter because a later release may contain a different dependency graph. A consumer should keep the SBOM associated with the exact artifact it describes (CISA, 2025).

## Mechanism

The producer collects dependency and build information, identifies components, records their parent-child or other relationships, emits a machine-readable document, and checks both its syntax and its factual coverage. It then distributes that document with the release or makes it available through a controlled channel. The consumer ingests it, maps names and versions to advisories, and investigates whether the affected code is actually included and reachable. CISA distinguishes format **validation** from **verification** of the stated components; a well-formed file can still be wrong (CISA, 2025).

```mermaid
flowchart TD
  A["Release artifact"] --> B["Component discovery"]
  B --> C["SBOM with relationships"]
  C --> D["Format and coverage checks"]
  D --> E["Advisory correlation"]
  E --> F["Product-specific investigation"]
```

*Figure 1. Original workflow for producing and using an SBOM. Alt text: a release is inventoried, checked, correlated with advisories, and investigated in product context. Provenance: original diagram informed by NTIA (2021) and CISA (2025).*

## Applications and worked example

Imagine a team releases a GitHub-hosted command-line tool as version 2.4. A build-stage SBOM lists the executable, its direct library A, and A's transitive library B, each with a version and relationship to the product. When an advisory names B, the team can locate affected release artifacts and investigate whether its copy of B contains the vulnerable function. An SBOM match is a triage trigger; it does not by itself establish exploitability or impact. This scenario is illustrative and names no actual vulnerability.

For a practical check, compare the SBOM with the dependency lockfile and a scan of the final packaged artifact. Differences deserve review because the lockfile describes resolution intent while the delivered binary or image may contain additional or fewer components. Record the SBOM generator, version, generation point, and artifact digest so another maintainer can reproduce the association. Those are recommended workflow checks, not tests performed for this article (CISA, 2025).

## Failure modes, tradeoffs, and open questions

Nested packages, vendored code, statically linked libraries, generated assets, and optional dependencies can hide from a single discovery method. Names may differ across package ecosystems and vulnerability databases. An old SBOM becomes stale if the product is rebuilt without a corresponding update. Digital signatures can help establish who issued a document and whether it changed, but they do not prove its entries are complete (CISA, 2025).

An SBOM also may reveal supplier or product details that require a distribution policy. Teams should decide who receives it, how corrections are issued, and how to handle a component that cannot be identified confidently. An explicit unknown is more useful than a guessed version that creates false certainty.

## Operational verification

An SBOM review should start with a named release artifact and its digest. Check that the SBOM identifies that artifact, its version, the creator of the document, and the relationships needed to interpret each component. Validate the chosen interchange format with a conforming parser, then compare a sample of entries with package manifests, lockfiles, build outputs, and the shipped image or binary. Investigate discrepancies rather than automatically treating one source as authoritative: a build may exclude an optional dependency, while packaging may introduce a component absent from the source manifest. Repeat the exercise after a dependency update to confirm that the SBOM changes with the release. This is a proposed verification method, not an executed test. The result should report coverage and unresolved identities, since a format-valid file with missing components can still mislead vulnerability triage.

## Related articles

- [Git](../tools/git.md)
- [Defensive operations](../security/defensive-operations.md)
- [Topic index](../reference/topic-index.md)

## References

Cybersecurity and Infrastructure Security Agency. (2025). *Minimum elements for a software bill of materials (SBOM).* https://www.cisa.gov/sites/default/files/2025-08/2025_CISA_SBOM_Minimum_Elements.pdf

National Telecommunications and Information Administration. (2021). *The minimum elements for a software bill of materials (SBOM).* https://www.ntia.gov/sites/default/files/publications/sbom_minimum_elements_report_0.pdf

## Editorial and verification record

The NTIA and CISA primary documents were checked on 2026-11-29. The release scenario and diagram are original illustrations. No SBOM generator was executed; the proposed cross-check remains untested here. Markdown structure and internal links were checked automatically, and independent review is pending.
