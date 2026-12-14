# PostgreSQL WAL Recovery Replays Database Changes to a Chosen Point

*A usable point-in-time restore needs a base backup, an unbroken WAL archive, a recovery target, and application-level validation.*

**By Wiki of Ohara Editorial · Published 2026-12-14T00:48:36-08:00**

![A base backup and archived WAL segments feed recovery until a selected point in time](../media/diagrams/postgresql-wal-recovery-feature.svg)

*Figure 1. A base backup and WAL sequence form a recoverable timeline. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Conceptual interpretation of PostgreSQL 19 documentation; no database restore was run.*

PostgreSQL uses a write-ahead log, or WAL, to record changes before the corresponding data files are fully updated. WAL supports crash recovery, and archived WAL can be combined with a physical base backup to reconstruct database state later. Point-in-time recovery (PITR) replays the sequence to a selected target, such as the time just before an erroneous change. The result depends on having every required segment and a usable backup (PostgreSQL Global Development Group, 2026a).

WAL archiving is not a substitute for a base backup, and a base backup without the necessary WAL may not start consistently. The archive also contains sensitive data and must be protected. A recovery plan needs to cover archive success, retention, timeline history, target selection, and functional checks after startup. A command that exits successfully is only part of the evidence.

This entry describes physical PITR for a PostgreSQL cluster, using PostgreSQL 19 documentation checked on December 14, 2026. Earlier supported versions can differ in syntax or behavior, so operators should use the manual for their deployed version. No PostgreSQL instance, archive, or restore was tested for this article.

## Understand the Base Backup and WAL Relationship

A base backup captures the cluster's files at a recoverable starting point. WAL records changes needed to bring those files to a consistent state and then advance them toward the chosen target. PostgreSQL's continuous-archiving documentation explains this combination and the need for the appropriate WAL files generated during and after the backup (PostgreSQL Global Development Group, 2026a).

The archive must be continuous across the interval that matters. A missing segment can stop replay before the desired point, even if snapshots before and after it exist. Monitor the archiver's actual success, storage capacity, and object integrity rather than trusting a scheduled job's start status. Protect the archive with access controls and encryption appropriate to the data it contains.

For an illustrative accounting database, a Sunday base backup and continuous archived WAL could support recovery to Monday morning before a mistaken update. That claim holds only if the backup is valid and the required WAL sequence is present. An application database may also depend on an external queue or object store whose state needs separate reconciliation.

## Configure Archiving for Recoverability

PostgreSQL 19 documentation requires a suitable wal_level, archive_mode, and an archive command or library for continuous archiving. The archive command must report success only after the file is durably archived, because PostgreSQL can then recycle local WAL. A command that returns success while dropping or overwriting a segment silently undermines recovery (PostgreSQL Global Development Group, 2026a; 2026b).

Do not treat a file copy example in documentation as a complete production design. A production archive must handle retries, duplicate names, permissions, off-host storage, integrity, and monitoring. Test how it behaves when the destination is unavailable. The archive should preserve each segment and associated timeline history for as long as the recovery policy requires.

Physical backup methods must be used for this recovery style. A logical export has different semantics and cannot simply accept WAL replay as if it were a physical base backup. Record the PostgreSQL version, backup method, start and stop information, and archive locations together. The [backup restoration testing](backup-restoration-testing.md) article describes why a backup is incomplete until restoration is demonstrated.

![A backup, ordered WAL archive, and timeline history converge at the recovery target](../media/diagrams/postgresql-wal-recovery-flow.svg)

*Figure 2. Replay depends on an unbroken physical history. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Original mechanism diagram based on PostgreSQL 19 PITR documentation; no actual WAL files are represented.*

## Restore into Isolation and Select the Target

Restore the chosen base backup into an isolated data directory and make the required WAL available through the configured restore mechanism. PostgreSQL 19 uses recovery configuration and a recovery signal file to enter archive recovery. A recovery target can be a time or another supported point; the exact target setting and inclusive behavior must be reviewed against the deployed version (PostgreSQL Global Development Group, 2026a; 2026b).

Time targets require attention to clocks and time zones. A ticket timestamp, application log, and database timestamp may represent different moments if their zones or clock synchronization differ. Select a target from corroborated evidence and record the reason. If the intended target falls after a missing WAL segment, recovery cannot be assumed to bridge the gap.

Recovery can create a new timeline, and later backups and WAL may belong to distinct histories. Preserve timeline history files and avoid mixing segments from unrelated branches of recovery. After startup, verify the recovered database's time, tables, transactions, and expected application behavior before promoting it as the replacement. The [incident evidence preservation](incident-evidence-preservation.md) page covers preserving the original failure state while recovery proceeds.

## Check Consistency and Boundaries Beyond Startup

A database accepting connections shows that PostgreSQL reached a usable state, but it does not prove the selected business transaction was retained or excluded. Query known records on both sides of the target and compare with application and audit logs. Test permissions, extensions, replication topology, scheduled jobs, and dependent services. Use a nonproduction copy for practice, not the only surviving backup.

PITR operates at the cluster's physical history, not as a selective undo of one row or one tenant. If the target precedes a bad transaction, it also omits legitimate changes after that point. Those changes need a separate reconciliation plan. Operators should explain the tradeoff to data owners before switching the recovered cluster into service.

An archive can be readable yet incomplete, and a retention policy can delete the base backup needed to use later WAL. Track backup-to-WAL dependencies explicitly. PostgreSQL documents additional dependencies for incremental backups in current versions. This entry does not assert that an incremental chain was built or checked.

![A restore test checks archive continuity, target correctness, queries, and dependent application behavior](../media/diagrams/postgresql-wal-recovery-tests.svg)

*Figure 3. Recovery acceptance extends from files to transactions. Credit: Wiki of Ohara Editorial, original diagram. Provenance: Proposed validation matrix informed by PostgreSQL documentation; no database test was run.*

## Operate and Rehearse the Recovery Path

Set a recovery point objective that matches the maximum tolerated data loss and verify that archive lag stays within it. A recovery time objective also depends on backup size, WAL volume, storage throughput, and validation work. Measure both during rehearsals rather than assuming the schedule guarantees them. The [recovery point objective](recovery-point-objective.md) article explains the loss interval in more detail.

Periodically select a backup from the same off-host location used for disaster recovery and restore it with its archived WAL into isolation. Record the selected target, actual replay endpoint, missing or corrupt files, elapsed time, and application checks. The evidence should include the PostgreSQL version and recovery configuration. A table-level smoke test should be followed by a representative transaction path.

Restrict who can read backups and archives, initiate restore, or alter the archive destination. WAL may contain data that was later deleted from the live database. Apply retention and deletion policies with that fact in mind. This researched entry has source checks, but no live recovery run or independent technical review.

## What's Next?

Inventory the current base-backup method, WAL archive, retention policy, and monitored lag for one PostgreSQL cluster. Confirm that all WAL needed for the most recent backup is present and that the archive's success signal is trustworthy. Then rehearse an isolated restore to an agreed target.

Compare the restored records with the business event that motivated the target and test dependent applications. Keep the exact version, configuration, and outcomes in the runbook. Repeat the exercise after changes to backup tooling, archive storage, or PostgreSQL version.

## Related Articles

- [Backup restoration testing](backup-restoration-testing.md)
- [Recovery point objective](recovery-point-objective.md)
- [Incident evidence preservation](incident-evidence-preservation.md)

## Sources and References

PostgreSQL Global Development Group. (2026a). *Continuous archiving and point-in-time recovery (PostgreSQL 19).* https://www.postgresql.org/docs/19/continuous-archiving.html

PostgreSQL Global Development Group. (2026b). *Write ahead log (PostgreSQL 19).* https://www.postgresql.org/docs/19/runtime-config-wal.html

## About the Author

Wiki of Ohara Editorial prepared this researched entry. No individual author or independent technical reviewer is attributed.
