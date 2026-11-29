# Defensive security operations

> **Last updated:** 2026-11-29 11:08 UTC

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

## Detection and triage

Defensive operations turn telemetry into decisions. Collect events from identities, endpoints, networks, applications, and cloud control planes with synchronized time and enough context to identify the affected asset. An alert is a lead, not proof of compromise. Triage asks what happened, which account and host were involved, whether the behavior is expected, and what evidence would disprove the initial hypothesis. Keep the original event and the analyst's interpretation separate.

Detection rules need maintenance. A rule that fires on every administrator login may overwhelm responders; a rule that fires only on a known malicious hash may miss a modified tool. Test on representative benign and adversarial activity, record false positives and false negatives, and revise when infrastructure changes. Retention must balance investigative need with privacy and cost.

## Incident response and recovery

NIST SP 800-61 Rev. 3 frames incident response within wider cybersecurity risk management. Prepare roles, communications, evidence handling, and recovery procedures before an event (NIST, 2025). During a suspected credential compromise, identify the account and active sessions, preserve relevant logs, revoke or rotate credentials according to the response plan, and look for actions taken with those credentials. Avoid changing many systems at once before collecting evidence unless containment urgency justifies it. Document each action and time.

Recovery is more than restarting a service. Confirm that unauthorized access is closed, affected data is known, systems are restored from trusted state, and monitoring catches recurrence. An After Action Report should provide a timeline, impact, causal path, controls that failed, remaining uncertainty, and assigned improvements. A statement that “AI caused the breach” is too vague if the actual failure was an overprivileged tool credential or missing authorization check.

## Worked exercise

For a lost administrator credential, map every system that accepts it. Decide who can disable the account, which sessions and tokens must be revoked, which logs must be preserved, and how service accounts or automation may be affected. Run the exercise in a test environment. Record the time needed to identify the scope and restore legitimate access. If an AI assistant helps summarize logs, verify its citations against original events and keep raw evidence available to investigators.

## Evidence handling and uncertainty

An alert may combine observations from several clocks and systems. Normalize times, preserve the original event, and note any clock offset. An analyst should avoid turning a correlation into a causal claim without supporting evidence. A login followed by a data export may indicate compromise, authorized work, or an automated process; check account ownership, device, session, and change records. Record what evidence is missing and how that limits the conclusion.

Containment decisions have costs. Disabling a shared service credential may stop an attacker and also interrupt production. The response lead should know which systems depend on it and have an alternative credential or recovery plan where practical. After containment, verify that the affected path is closed. A retrospective report should distinguish initial hypothesis, confirmed finding, and later correction so readers can reconstruct the decision sequence.

## Detection engineering loop

A detection begins with a hypothesis about observable attacker behavior. Identify the data source, event fields, expected normal activity, and a test case that should trigger it. Run the rule on historical data to estimate alert volume. Review false positives with the operators who own the system, then test an authorized simulation of the behavior. After deployment, track whether alerts are investigated, dismissed, or missed. A rule that generates thousands of unreviewed alerts creates the appearance of coverage without an effective response path.

When an incident is closed, update detections and response procedures using the actual failure sequence. Preserve the original events and the analysis that led to the conclusion. This makes later reassessment possible if new evidence appears. For AI-enabled systems, include model, prompt, index, and tool versions in the incident record; otherwise an unusual output may be impossible to reproduce.

## References

National Institute of Standards and Technology. (2025). *Incident response recommendations and considerations for cybersecurity risk management: A CSF 2.0 community profile* (SP 800-61 Rev. 3). https://doi.org/10.6028/NIST.SP.800-61r3

National Institute of Standards and Technology. (2020). *Security and privacy controls for information systems and organizations* (SP 800-53 Rev. 5). https://doi.org/10.6028/NIST.SP.800-53r5

[← Index](../README.md) · [Threat modeling →](threat-modeling.md)
