# Incident Response Playbook

## Purpose
Provide a repeatable analyst workflow for suspicious authentication, endpoint execution, and possible data-exfiltration alerts.

## Preparation
Confirm access to SIEM, EDR, identity, DNS, proxy, firewall, ticketing, asset inventory, and approved escalation contacts.

## Identification
1. Validate the detection and source telemetry.
2. Record alert ID, UTC timestamp, affected user/host, source and destination indicators.
3. Determine whether the event is isolated or part of a wider pattern.

## Analysis
1. Review relevant logs and build a timeline.
2. Inspect process tree, command line, parent process, network connections, and file activity where relevant.
3. Check authentication context, MFA, device, location, and conditional-access results.
4. Search for related indicators across the environment.
5. Assess business impact and confidence.

## Containment
Recommend actions based on evidence and the organisation's approval process. Examples include isolating an endpoint, revoking sessions, resetting credentials, or blocking a malicious indicator. This demonstration does not execute these actions.

## Eradication and recovery
Coordinate removal of persistence, patching, credential remediation, restoration, and monitoring. Verify that the original activity does not recur.

## Closure
Document root cause, scope, impact, evidence, timeline, containment, recovery validation, detection gaps, and preventive recommendations.

## Communications
Use the approved severity matrix and escalation path. Do not include secrets or unnecessary personal data in tickets or reports.
