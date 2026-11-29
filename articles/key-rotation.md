# Cryptographic key rotation

> **Last updated:** 2026-11-29 13:34 UTC

> **Article status:** Researched draft · **Scope:** replacing operational cryptographic keys while preserving service and data access · **Sources checked:** 2026-11-29 · **Technical review:** pending

**Cryptographic key rotation** replaces a key used for new cryptographic operations and manages the old key through a controlled transition. Its purpose may be to limit a key's use period, respond to suspected compromise, meet policy, or change algorithms. Rotation is one event in a key lifecycle that also includes generation, distribution, storage, activation, backup where appropriate, revocation, archival, and destruction (Barker, 2020).

## Background and terminology

NIST calls the interval in which a key is authorized for a particular use a **cryptoperiod**. That interval depends on the key's role and threat model; a single universal rotation frequency is not appropriate. A signing key, TLS private key, envelope-encryption key, and data-encryption key have different dependencies. Replacing a certificate while retaining its private key is not the same as generating a new key. Likewise, changing a cloud key alias without changing the underlying key material may not satisfy a rotation objective (Barker, 2020).

Key **versioning** is operationally important because old data or signatures may still require an old key. For a signing system, verification may need historic public keys after the signing private key stops being used. For encryption, old ciphertext may need the old decryption key until it is re-encrypted, expires, or is deleted. A service should identify these dependencies before retiring a key.

## Mechanism

Plan the transition by inventorying every consumer and the material the key protects. Generate a replacement using an approved implementation and secure key store, assign a distinct identifier, and distribute it to authorized writers. Then make the new key active for new encryption or signing while allowing readers or verifiers to use old key versions as needed. Observe errors, migrate or retire old material according to policy, revoke permissions, and eventually destroy the old key when nothing legitimate needs it (Barker, 2020).

```mermaid
flowchart TD
  A["Inventory consumers and ciphertext"] --> B["Generate new key version"]
  B --> C["Writers use new version"]
  C --> D["Readers accept required old versions"]
  D --> E["Migrate or expire old data"]
  E --> F["Retire and destroy old key"]
```

*Figure 1. Original phased key-rotation sequence. Alt text: writers switch to a new key version while readers retain only the old versions needed for existing data; retirement follows migration. Provenance: original diagram informed by NIST SP 800-57 Part 1 Revision 5.*

## Applications and worked example

Imagine a service encrypts customer exports with a data-encryption key identified as K7. It generates K8, makes K8 the only version used for new exports, and keeps K7 available to decrypt older exports while a migration job re-encrypts them. The service records the key version with each encrypted object. After it confirms that no retained object requires K7 and any recovery copies have been handled, it can remove K7 from ordinary use and follow the approved destruction procedure. This is an illustrative design, not a tested implementation.

A suspected K7 compromise changes the sequence: the team may need to revoke access rapidly, identify exposed ciphertext, re-encrypt data, and assess whether confidentiality is already lost. Rotation cannot undo prior disclosure. The incident record should distinguish key replacement from evidence that data remained confidential (Barker, 2020).

## Failure modes, tradeoffs, and open questions

Rotating the writer before readers know the new key can cause outages. Deleting an old key before backups or retained objects are migrated can make data permanently unreadable. Keeping old keys indefinitely weakens the intended reduction in exposure. Alias-only changes and untested recovery paths can create false confidence. A rollback plan must account for data written under the new key; simply restoring the old configuration may leave that data unreadable.

Cryptoperiod policy should consider use volume, compromise detection, data lifetime, distribution cost, and the consequences of key exposure. A policy that demands frequent replacement but lacks an inventory and tested migration process can increase operational risk without delivering the intended control (Barker, 2020).

## Operational verification

Test rotation with data created before, during, and after the switch. A pre-rotation object should remain readable while its old key is intentionally retained; a new object should record and use the replacement version. After migration, a controlled test can temporarily remove ordinary access to the old key and confirm that no retained object or backup restore still depends on it. Verify that service logs show the expected key identifiers without exposing key material. For signing systems, test verification of historic signatures after the old private key is retired. An audit should also compare the inventory of consumers against actual key-use logs, because an overlooked batch job may run only monthly. These steps are proposed checks, not tests conducted for this article. Destruction should follow documented retention and recovery requirements, and the team should record the reason for any key it must keep past the planned cryptoperiod.

## Related articles

- [Security foundations](../security/foundations.md)
- [Defensive operations](../security/defensive-operations.md)
- [Topic index](../reference/topic-index.md)

## References

Barker, E. (2020). *Recommendation for key management: Part 1—General* (NIST SP 800-57 Pt. 1 Rev. 5). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-57pt1r5

## Editorial and verification record

NIST SP 800-57 Part 1 Revision 5 was checked on 2026-11-29. The K7/K8 example and figure are original illustrations; no key-management system was tested. Markdown structure and internal links were checked automatically. Independent technical review remains pending.
