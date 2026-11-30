# Encryption at rest

> **Last updated:** 2026-11-30 08:08 UTC

> **Article status:** Researched draft · **Scope:** protecting stored data through encryption and key management · **Sources checked:** 2026-11-30 · **Technical review:** pending

**Encryption at rest** transforms stored data so that possession of the storage medium alone does not reveal plaintext without the appropriate key. It can operate at a disk, volume, file, database, object, or application layer. Its value depends on the threat model: full-disk encryption is powerful against a lost powered-off laptop, but it does not stop a logged-in adversary from reading files through the operating system. Key control, authorization, backups, and monitoring determine whether a system remains protected in its real operating state (National Institute of Standards and Technology [NIST], 2007, 2020).

## Background and terminology

Data at rest includes files, database pages, snapshots, object versions, swap, crash dumps, and backups. A system may encrypt one copy while leaving another in plaintext. “Encrypted” therefore needs a declared boundary: which stores are covered, when keys become available, who can request decryption, and which copies are excluded. Encryption in transit protects a different path. Application authorization and access controls are still necessary after storage decrypts data for normal use.

A data-encryption key performs the bulk cryptographic operation. A key-encryption key or key management service can wrap that data key so it can be stored and retrieved under policy. This envelope model separates high-volume data operations from centralized control over key access. Key rotation can mean rewrapping a data key with a new wrapping key or reencrypting every data object; those have different cost and residual-exposure implications. A key identifier in metadata does not prove the associated key remains available or uncompromised (NIST, 2020).

## Mechanism

At a storage layer, data is encrypted before it is written and decrypted on authorized reads. Full-disk encryption usually protects a device when shut down or locked before unlocking; once the volume is mounted, applications with sufficient privileges can receive plaintext. File or application-layer encryption can keep separate datasets under different keys, allowing finer access boundaries, but it also creates key distribution and search challenges. Database transparent encryption may cover data files and logs while SQL queries still return plaintext to authorized sessions. Each layer answers a different theft or misuse scenario (NIST, 2007).

Modern authenticated encryption can detect certain unauthorized modifications as well as conceal content, provided its mode and nonce rules are followed. Storage products may instead use modes designed for sectors, so operators should consult the product's cryptographic design rather than infer integrity from the word “encryption.” Encryption alone does not hide file names, sizes, access patterns, or all metadata. Nor does it assure secure deletion if keys and copies persist elsewhere. The system architecture, not a configuration flag, determines the actual protection boundary.

```mermaid
flowchart TD
  A[Application data] --> B[Encrypt with data key]
  B --> C[Encrypted storage and backups]
  D[Key service] --> E[Release wrapped or usable key under policy]
  E --> B
  E --> F[Authorized read and decrypt]
  C --> F
```

*Figure 1. Simplified data and key paths. Alt text: an application encrypts data for storage, while a separately governed key service controls access to the key needed for decryption. Provenance: original diagram based on NIST storage encryption and key management guidance; product-specific key caching is omitted.*

## Applications and worked example

Consider a hypothetical build artifact service that stores packages in an object bucket. Server-side encryption uses a customer-managed key. An upload is encrypted under a data key, and the key service controls which service identities can decrypt. This setup helps if someone obtains a raw storage copy without key access. It offers much less protection if the same identity can both list every object and request decryption of every object, or if an application account is compromised. The practical review examines bucket access, key policy, object replication, backup keys, logs, and the ability to revoke a service identity without disabling all workloads.

Suppose a backup is copied to another region. The destination may use a different key and a different administrative boundary. An operator should verify that a restore works under the destination's key policy, not merely that a backup job reports success. If the key is deleted before retention expires, the backup can become unreadable. Conversely, retaining an old key indefinitely for backup recovery extends the period in which a stolen key could help an attacker. This is a recovery and risk tradeoff that needs explicit ownership.

## Failure modes, tradeoffs, and open questions

Key loss is a form of data loss. Central key services need availability, controlled changes, auditing, and recovery procedures. A software application that logs plaintext or writes unencrypted temporary files can bypass well-configured disk encryption. Memory dumps and caches may retain secrets while the machine is running. Snapshots and exported data may leave the protected boundary if they inherit weaker policies. Test those paths before asserting complete coverage.

Shared administrative control weakens separation. If the same administrator can change storage ACLs, key policy, and audit logging without review, the encryption layer may not limit that administrator's access. Separation of duties, least privilege, and logs help detect or restrict misuse, although they add operational cost. Hardware-backed keys can reduce exposure of raw key material, but a service authorized to request decryption can still expose plaintext through its normal interface.

Performance and feature constraints also matter. Encryption can affect latency, indexing, deduplication, and search, depending on layer and product. A narrowly scoped field-encryption design may improve confidentiality while making analytics difficult. The appropriate choice depends on whether the main threat is physical loss, storage-system compromise, cross-tenant access, privileged misuse, or a stolen application credential. No one encryption setting addresses all of them.

## Operational verification

Build a data-flow inventory covering live storage, snapshots, exports, logs, temporary paths, and backups. For each store, record its encryption mode, key owner, access policy, rotation process, and restore dependencies. Inspect configuration and audit logs, test access with an unauthorized identity, and perform a controlled backup restore. A test should show that an identity without key permission cannot decrypt even if it can obtain ciphertext, while an intended recovery identity can restore service. These are proposed checks; no storage or key service was operated for this article.

## Related articles

- [Cryptographic key rotation](key-rotation.md)
- [Data classification](data-classification.md)
- [Cloud and operations](../infrastructure/cloud-and-operations.md)
- [Topic index](../reference/topic-index.md)

## References

National Institute of Standards and Technology. (2007). *Guide to storage encryption technologies for end user devices* (Special Publication 800-111). https://csrc.nist.gov/pubs/sp/800/111/final

National Institute of Standards and Technology. (2020). *Recommendation for key management: Part 1—General* (Special Publication 800-57 Part 1, Revision 5). https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final

## Editorial and verification record

NIST SP 800-111 and SP 800-57 Part 1 Revision 5 were checked on 2026-11-30. Figure 1 and both scenarios are original and illustrative. No encryption implementation or recovery test was performed. Automated repository checks cover structure and links; independent technical review is pending.
