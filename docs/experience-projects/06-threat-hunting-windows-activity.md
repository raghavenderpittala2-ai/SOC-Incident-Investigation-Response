# Project 06 — Windows Threat Hunting and Log Tampering Investigation

**Experience area demonstrated:** Windows security events, threat hunting, SIEM correlation, MITRE ATT&CK mapping, and detection-gap analysis.

> Use synthetic events in a lab. Never collect or publish internal production logs without authorisation.

## Scenario
The SOC identifies a Windows event-log clearing signal or suspicious administrative activity on a server. The analyst must determine whether it is planned maintenance or an attempt to hide activity.

## Investigation workflow
1. Validate the event source, host, account, timestamp, and event ID.
2. Review the actor's role, logon type, source host, and administrative approval.
3. Correlate process creation, PowerShell, service/task changes, authentication, and remote access telemetry.
4. Compare the activity with change records and maintenance windows.
5. Review preceding events for suspicious execution, privilege escalation, or lateral movement.
6. Check whether logging stopped, was cleared, or was merely unavailable due to collection/forwarding issues.
7. Scope the same account and behaviour across other servers.
8. Preserve available evidence and escalate suspected tampering.
9. Recommend logging recovery, access review, and detection improvements.

## Detection and ATT&CK context
- Windows Security Event ID 1102: audit log was cleared.
- MITRE ATT&CK T1070.001: Clear Windows Event Logs.
- Correlate with process execution and privileged logon events; do not treat Event ID 1102 alone as proof of malicious activity.

## Interview explanation
“If I see a Windows event-log clearing alert, I validate the event and account first. I check whether there is an approved maintenance activity, then correlate process execution, privileged logons, remote access, and other endpoint events before and after the activity. I also verify whether the log collection pipeline is healthy and scope the same behaviour across the environment.”
