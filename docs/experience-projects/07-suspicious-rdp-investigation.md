# Project 07 — Suspicious RDP Authentication and Lateral Movement Investigation

**Experience area demonstrated:** Windows authentication logs, RDP investigation, SIEM correlation, endpoint telemetry, lateral-movement scoping, and incident response.

> Synthetic portfolio scenario only. All hosts, users, and addresses are fictional.

## Scenario
An alert identifies unusual Remote Desktop Protocol (RDP) authentication activity against a server. The SOC must determine whether it is an approved administrator session, a misconfiguration, or possible account compromise.

## Investigation workflow
1. Validate the alert time, target host, account, source IP, logon result, and logon type.
2. Review Windows Security events such as 4624 and 4625; inspect logon type 10 for RemoteInteractive sessions where applicable.
3. Correlate account lockouts, MFA/identity-provider results, VPN access, source endpoint posture, and geolocation context.
4. Review the target host's process, service, scheduled-task, and privileged activity after the login.
5. Check whether the account accessed other hosts and identify possible lateral movement.
6. Validate the activity against change tickets, administrator schedules, jump-host policy, and approved source networks.
7. Scope the same source IP, account, and authentication pattern across the environment.
8. If compromise is supported, escalate for approved session revocation, credential reset, host isolation, or network restriction.
9. Document evidence, timeline, impact, and recovery validation.

## Useful Windows event context
- 4624: successful logon.
- 4625: failed logon.
- 4778 / 4779: session reconnect / disconnect where available.
- 4672: special privileges assigned to a new logon.

Event IDs must be interpreted with surrounding context and the environment's audit configuration.

## Interview explanation
“When I investigate suspicious RDP activity, I validate the source, target, account, and logon type. I correlate successful and failed logons with VPN, MFA, endpoint, and privileged activity. I then check whether the account accessed other systems and whether the session matches an approved change. If compromise is confirmed, I coordinate containment through the authorised incident-response process.”
