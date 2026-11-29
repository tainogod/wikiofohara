# Defensive security operations

> **Last updated:** 2026-11-29 08:23 UTC

Security operations detect, investigate, contain, and recover from suspicious activity. Good operations depend on knowing normal behavior and having a tested response process.

## Working cycle

1. **Prepare:** inventory assets, assign owners, define escalation, and preserve backups.
2. **Observe:** collect useful identity, endpoint, application, network, and cloud events.
3. **Triage:** verify the alert, affected assets, timing, and possible impact.
4. **Contain:** limit further harm while preserving evidence.
5. **Recover:** remove the cause, restore service, and watch for recurrence.
6. **Learn:** document the timeline, gaps, and corrective actions.

An alert is a lead, not proof of compromise. Preserve original records and note time zones. Prefer documented, authorized procedures over improvising changes to production systems.

**Practice:** Write a one-page response plan for a lost administrator credential: who to call, what to disable, what logs to preserve, and how to verify recovery.

[← Index](../README.md) · [Threat modeling →](threat-modeling.md)
