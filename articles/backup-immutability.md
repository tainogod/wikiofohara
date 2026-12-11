# Immutable Backups Protect Recovery Copies Only Within Their Defined Boundaries

*Retention locks can resist deletion and overwrites, but recovery still depends on clean data, working keys, separate authority, and tested restoration.*

**By Wiki of Ohara Editorial · Published 2026-12-11T12:13:10-08:00**

![Production data flows into versioned backup copies protected by a retention policy](../media/diagrams/backup-immutability-feature.svg)

*Figure 1. A retention policy protects stored backup versions during a defined interval. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Conceptual design informed by AWS Object Lock and Azure immutable blob documentation; no backup platform was deployed.*

An immutable backup is a recovery copy whose protected version cannot be changed or deleted during an enforced retention interval. The term describes a storage property, not a guarantee that the copy contains clean data or can be restored. Providers implement write-once, read-many controls through version-level or container-level retention and legal holds (Amazon Web Services [AWS], n.d.-a; Microsoft, n.d.).

The distinction matters during ransomware response. An attacker with access to ordinary backup software may delete recovery points or allow encrypted production data to replace useful copies. A correctly configured immutable version can remain available after those actions, but backup credentials, encryption keys, catalog data, and restore procedures can still fail. The joint #StopRansomware guide recommends offline backups and regular availability and integrity testing for critical data (Cybersecurity and Infrastructure Security Agency et al., 2023).

This article focuses on retention enforcement, authority boundaries, recoverability, validation, and limits. It compares documented S3 Object Lock and Azure Blob immutability behavior without assuming the services are identical. Sources were checked on December 11, 2026; the examples are design illustrations, and no cloud account or backup system was tested for this entry.

## Define What Is Immutable and For How Long

Write-once protection applies to a specified object, version, container, or policy scope. S3 Object Lock requires versioning and stores retention information with each protected object version. New versions and delete markers can still be created; the protected version remains under its own retention policy (AWS, n.d.-a). A restore process must therefore identify the correct version rather than assume the latest visible key is the safe copy.

A time-based retention policy sets a date or interval during which deletion and overwriting are restricted. A legal hold is different: it continues until an authorized party removes it, without a fixed expiry. AWS permits legal holds on individual object versions, independent of retention periods (AWS, n.d.-a). Azure supports time-based retention and legal holds with scope rules that vary between container-level and version-level protection (Microsoft, n.d.).

Choose retention from recovery needs and legal obligations, not from a round number alone. The interval must cover the time it may take to detect corruption or compromise, plus the time required to investigate and restore. Excessively short retention can let clean copies expire before the incident is noticed; excessive retention can increase cost and keep sensitive data longer than policy permits. Document who owns that tradeoff and when it is reviewed.

## Distinguish Governance Overrides From Stronger Locks

AWS Object Lock offers governance and compliance modes. Governance mode protects against most deletion and alteration but can be bypassed by a principal with the specific bypass permission and an explicit bypass request. Compliance mode prevents deletion of a protected version during its retention period even by the account root user (AWS, n.d.-a; AWS, n.d.-b). Those are provider-specific statements, not a general property of every product labeled immutable.

Azure's immutable blob storage uses time-based policies and legal holds. An unlocked time-based policy can be shortened or removed; a locked policy cannot be shortened or deleted under the documented rules (Microsoft, n.d.). A team must therefore check both the existence and the state of the policy. A screenshot showing an “immutability” option is weaker evidence than an inspected retention setting on a real backup version.

Separate the administrator who operates production from the principal who can alter retention policy, delete keys, or change backup destination settings. The exact separation depends on the platform, but the goal is to keep one compromised identity from controlling both data and its recovery copies. Protect the policy path, backup agent, management account, and audit logs. A strong storage lock cannot compensate for an attacker who prevents future backups from being written.

![Governance and compliance retention differ in override authority while both protect a stored version](../media/diagrams/backup-immutability-boundary.svg)

*Figure 2. Retention strength depends on who can change policy and what version is protected. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Comparison based on AWS and Azure provider documentation; platform terms are not interchangeable.*

## Preserve a Recoverable Copy, Not Merely a Locked File

A backup may faithfully preserve malware, encrypted files, or damaged database state if capture occurs after compromise. Retention gives a team time to choose an earlier version, but only if it knows when corruption began and has enough restore points. Keep a catalog that maps backup identifiers to source system, capture time, policy, key, and integrity evidence. Protect that catalog or retain a way to reconstruct it from the storage service.

Encryption keys are a separate recovery dependency. AWS explicitly notes that Object Lock does not protect against loss or deletion of encryption keys (AWS, n.d.-b). A locked ciphertext object may become useless if its key cannot be recovered or the required decrypt permission is unavailable in the recovery environment. Test key availability under the same access and incident assumptions used for the backup itself.

Restoration must include the data, configuration, software, and credentials needed to return a service to operation. NIST SP 800-34 Rev. 1 calls for backup testing to verify media reliability and information integrity and for sample restoration as part of contingency testing (Swanson et al., 2010). An object listing or successful checksum proves less than a working application restored to a clean environment. Record the last tested recovery point and the actual time needed to reach an acceptable state.

## Test Deletion Resistance and Recovery Paths

A useful validation plan includes both denied destructive actions and a successful restore. With a controlled nonproduction object, confirm the version's retention mode and retain-until date, then attempt an authorized delete operation that policy should reject. Also inspect how a simple delete marker affects the current view so operators know how to locate the protected version. AWS documents that a permanent delete of a protected version is denied, while a simple delete can create a marker (AWS, n.d.-a).

Next, revoke or disable the production identity and restore from a separate recovery identity. Verify that the correct object version, encryption key, catalog entry, and application dependencies remain available. Test a sample that predates a simulated corruption event, not only the newest snapshot. Measure whether the result meets the organization's recovery point and recovery time objectives rather than calling a download a completed restore.

These are proposed tests, not results from this article. A live test requires a disposable environment and careful scope because retention settings can be difficult or impossible to reverse. Record exact provider configuration, object version IDs, policy state, attempted actions, responses, restore steps, and observed outcome. Independent technical review should examine whether the test represents the organization's actual threat and recovery model.

![A validation grid tracks retention evidence, delete denial, key access, and restored service](../media/diagrams/backup-immutability-tests.svg)

*Figure 3. A backup is ready only when the protected version can support a verified restoration. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Original proposed test sequence informed by CISA and NIST recovery guidance; no test was run.*

## Account for Operational and Security Limits

Immutability does not prevent reading by an authorized or compromised principal. It does not stop exfiltration from production before backup, nor does it guarantee that all required systems were captured. A provider outage, missing key, expired retention interval, or broken dependency can still block recovery. Layered recovery plans may include offline copies, separate accounts, regional copies, and documented manual procedures according to the organization's risk.

Retention also creates obligations. Sensitive data may persist despite a request to delete it, and storage cost can grow as versions accumulate. Legal holds can outlast their original purpose if ownership and removal procedures are unclear. Coordinate security, privacy, records, and operations decisions before locking a policy, and record exceptions with a responsible owner and review date.

For a fictional small business, a nightly database backup could be copied into versioned storage with a thirty-day retention interval and a separate recovery account. That design might preserve an earlier clean version after a compromised production administrator deletes the latest visible copy. It would still fail if the database dump was never checked, the encryption key was lost, or nobody had tested the restore. The example is illustrative; no thirty-day interval is recommended for every environment.

## What's Next?

Inventory the systems that must be restored and map each one to a protected backup version, retention policy, encryption key, and recovery owner. Inspect the effective lock state in the storage service and identify who can change it. Then run a controlled restore that demonstrates the chosen version can produce a usable service.

Keep the evidence with the recovery plan and repeat the test after changes to credentials, keys, backup software, or retention policy. This entry is a researched draft with independent review pending. Its claims describe checked provider and government documentation, not a validation of any particular deployment.

## Related Articles

- [Backup restoration testing](backup-restoration-testing.md)
- [Recovery point objective](recovery-point-objective.md)
- [Encryption at rest](encryption-at-rest.md)

## Sources and References

Amazon Web Services. (n.d.-a). *Locking objects with Object Lock*. Amazon S3 User Guide. https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html

Amazon Web Services. (n.d.-b). *Object Lock considerations*. Amazon S3 User Guide. https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock-managing.html

Cybersecurity and Infrastructure Security Agency, Multi-State Information Sharing and Analysis Center, National Security Agency, & Federal Bureau of Investigation. (2023). *#StopRansomware guide*. https://www.cisa.gov/sites/default/files/2025-03/StopRansomware-Guide%20508.pdf

Microsoft. (n.d.). *Immutable storage for blob data overview*. Microsoft Learn. https://learn.microsoft.com/en-us/azure/storage/blobs/immutable-storage-overview

Swanson, M., Bowen, P., Phillips, A. W., Gallup, D., & Lynes, D. (2010). *Contingency planning guide for federal information systems* (NIST Special Publication 800-34 Rev. 1). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.800-34r1

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
