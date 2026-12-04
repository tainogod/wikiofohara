# Cryptographic Key Rotation Changes Writers Without Losing Protected Data

*Plan key transitions around cryptoperiods, old ciphertext, dependent readers, and compromise response rather than assuming a new version completes the job.*

**By Wiki of Ohara Editorial · Published 2026-11-29T05:36:16-08:00**

![New cryptographic operations switch to a replacement key while old data still depends on a retired version](../media/diagrams/key-rotation-feature.svg)

*Figure 1. Writers and readers can have different key-version needs during rotation. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial synthesis of NIST SP 800-57 Part 1 Rev. 5 and AWS KMS rotation guidance, checked 2026-12-03; no key system was tested.*

Cryptographic key rotation replaces the key material used for new protection while managing material already protected by an older key. It may be scheduled because a key is nearing the end of its authorized use period, or accelerated after suspected compromise. Rotation covers only part of the key lifecycle: generation, distribution, storage, activation, recovery, revocation, archival, and destruction also matter (Barker, 2020). The precise transition depends on whether the key encrypts data, signs messages, or performs another function.

A service cannot simply delete an old encryption key when it begins using a new one. Existing ciphertext may still need the old material for decryption, and backup copies may survive longer than the live data. A signing system has a different dependency: historic signatures may need old public verification keys even after the private signing key stops being used. The plan must therefore distinguish new use from continued reading or verification.

This article explains cryptoperiods, versioned transitions, a fictional data-export example, provider-specific behavior, and the checks that establish a safe change. The K7 and K8 identifiers below are illustrative. No key, KMS service, encrypted object, signature, or backup was created or tested for this revision. Independent cryptography and operations review remains pending.

## Define the Key and Its Cryptoperiod

NIST defines a cryptoperiod as the period during which a key is authorized for use, with originator and recipient usage periods where relevant (Barker, 2020). An originator may stop encrypting with a key while recipients still need to decrypt earlier data. The same distinction applies to signing and verification roles. The appropriate period depends on the key's purpose, protection strength, use volume, data lifetime, and consequences of exposure; no single rotation interval fits every key.

Inventory the key's identity and purpose before rotating it. Record the algorithm, key store, owners, consumers, protected objects, retention requirements, backup copies, and any external parties that verify or decrypt with it. A certificate replacement may or may not replace the underlying private key. Updating a friendly alias can point new operations at a different KMS key, but the underlying old material and ciphertext dependencies still need explicit treatment (Amazon Web Services, n.d.-b).

Set an objective for the transition. Routine rotation may limit future use of old material, while a compromise response may demand rapid cessation, access revocation, exposure assessment, and re-encryption. A new key cannot reverse disclosure that already occurred. Label those outcomes separately so a rotation completion record is not misread as evidence that confidentiality was preserved.

## Stage a Versioned Transition

Generate a replacement key with an approved implementation and distinct identifier. Give writers the ability to use it for new operations, and make the change observable in metadata or logs without exposing the secret. Keep authorized readers able to decrypt retained data under old versions for the defined transition period. NIST's key management guidance treats key availability and continued recipient use as lifecycle decisions, not incidental cleanup (Barker, 2020).

For a self-managed encryption system, record the key version with each ciphertext so decryption can select the correct material. Test that new objects use the new version and that old objects remain readable. Migrate old ciphertext if the objective requires retiring its key, then validate the migrated objects and backup restores. Removing the old key before those checks can make legitimate data permanently unavailable.

Cloud services may implement versioning differently. AWS KMS automatic or on-demand rotation changes key material behind the same logical KMS key and selects the original material when decrypting existing ciphertext (Amazon Web Services, n.d.-a). Manual rotation instead creates a new KMS key and changes the application reference or alias; the old KMS key must remain available for data it encrypted (Amazon Web Services, n.d.-b). A runbook must name the actual product behavior rather than assuming every provider exposes identical versions.

![Timeline showing new writes on K8 while old K7 ciphertext remains readable until migration and retention checks finish](../media/diagrams/key-rotation-transition.svg)

*Figure 2. Old decryption use can outlast old encryption use. Credit: Wiki of Ohara Editorial, original diagram. Provenance: original versioned-transition example informed by NIST usage-period concepts, checked 2026-12-03; K7 and K8 are fictional.*

## Trace a Data Export Example

Imagine a service encrypting customer exports under version K7. It generates K8 in a protected key store, starts using K8 for new exports, and records the version alongside every object. Readers retain permission to use K7 for older exports while a controlled migration job rewrites retained data. The scenario assumes application-managed version metadata and is not a description of AWS KMS automatic rotation.

Before retiring K7, the team enumerates live objects, archived copies, offline backups, downstream consumers, and restoration paths. It decrypts and re-encrypts an approved sample, validates contents and metadata, and then verifies the full migration with suitable inventory controls. A backup that cannot be restored without K7 is still a dependency even if the primary object store has no K7 ciphertext. Key-use logs may reveal a monthly batch job that a one-day test would miss.

If K7 is suspected compromised, the priority changes. Stop new writes with K7, limit access to its material, investigate who could use it, and assess which ciphertext was exposed. Re-encrypting retained data may reduce future exposure, but any data copied before the response may remain compromised. The incident record should state what was confirmed, what was inferred, and what remains unknown; a successful K8 cutover is only one response milestone.

## Handle Failure Modes and Provider Limits

Turning writers to K8 before readers can find it can interrupt service. Turning off K7 before migration or backup validation can destroy access to data. Keeping K7 indefinitely preserves a larger attack surface, even if no new data is encrypted under it. A rollback that merely restores the old configuration can also fail when new K8 objects already exist; test both directions of compatibility.

AWS KMS illustrates why a rotation label needs context. For supported keys, the logical key identifier remains the same and earlier material remains available for decrypt operations; rotation by itself does not re-encrypt existing ciphertext (Amazon Web Services, n.d.-a). For manually rotated keys, applications must use the new identifier or alias target for new writes while old keys remain enabled for old ciphertext (Amazon Web Services, n.d.-b). Imported material and unsupported key types have additional constraints that require the current provider documentation.

A rotation schedule should account for actual cryptoperiod and data life, not only a calendar reminder. More frequent transitions can increase outages or untracked old-key retention if inventory and testing are weak. A compromised key calls for incident handling rather than waiting for the next routine date. Do not use a successful configuration update as proof that old permissions, keys, or copies have been removed.

![Decision chart separating routine rotation, retained-ciphertext migration, and suspected-compromise response](../media/diagrams/key-rotation-decision.svg)

*Figure 3. Retirement and compromise response follow different evidence paths. Credit: Wiki of Ohara Editorial, original diagram. Provenance: editorial decision summary based on NIST key-lifecycle guidance and AWS KMS documentation, checked 2026-12-03; no risk score is implied.*

## Verify Access, Retirement, and Recovery

Test objects created before, during, and after the writer switch. Confirm each has the expected key identity and can be read by an authorized consumer. For signing systems, verify historic signatures after the old private key stops signing. Check that logs identify key usage without recording secret material, and compare actual consumers with the inventory. These are proposed tests; none were run for this article.

When migration is complete, test restore from an approved backup and confirm whether the old key is still needed. Only then remove ordinary decrypt access, revoke where appropriate, archive under policy, or destroy material according to its lifecycle requirements. For cloud-managed material, use the provider's supported retirement controls and understand whether old material is retained internally. Record why any old version must remain accessible beyond its planned period.

This revision checked NIST SP 800-57 Part 1 Revision 5 and AWS KMS rotation and manual-rotation documentation. The article's internal links, JSON metadata, structure, and SVG files were checked locally. It did not perform cryptographic operations, KMS calls, or recovery tests. An independent review should assess the provider-specific claims and the illustrated transition before this page is labeled technically reviewed.

## What's Next?

Build a key inventory with the use period, owners, writers, readers, protected data, and recovery copies for each important key. Choose a replacement method that matches the cryptographic role and provider. Rehearse the writer cutover and old-data read path in an isolated environment using test data.

Then define the evidence required to retire the old material: migration coverage, successful restores, observed consumer usage, and an approved destruction or archival decision. If compromise is suspected, open an incident assessment in parallel. Rotation can reduce future exposure, but the evidence must separately answer whether any prior data was already at risk.

## Related Articles

- [Encryption at rest](encryption-at-rest.md)
- [Public key infrastructure](public-key-infrastructure.md)
- [Secrets management](secrets-management.md)

## Sources and References

Amazon Web Services. (n.d.-a). *Rotate AWS KMS keys*. AWS Key Management Service. Retrieved December 3, 2026, from https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html

Amazon Web Services. (n.d.-b). *Rotate keys manually*. AWS Key Management Service. Retrieved December 3, 2026, from https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys-manually.html

Barker, E. (2020). *Recommendation for key management: Part 1—General* (NIST SP 800-57 Pt. 1 Rev. 5). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-57pt1r5

## About the Author

Wiki of Ohara Editorial prepared this article. No individual author, credential, or independent technical reviewer is attributed to this revision.
