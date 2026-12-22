# Project 09 — EDR Investigation and Response Automation Playbook

**Experience area demonstrated:** Trend Vision One-style endpoint workflow, alert enrichment, automated evidence collection, sandbox analysis, response orchestration, and controlled remediation.

> This is a design and documentation exercise. It does not connect to Trend Vision One or execute endpoint actions.

## Objective
Create a repeatable workflow that enriches a high-confidence endpoint alert, collects relevant artefacts, and prepares an analyst decision before any disruptive response action.

## Proposed workflow
1. Receive an EDR alert with endpoint, user, detection name, process, file hash, and timestamp.
2. Validate the alert and check endpoint health and telemetry completeness.
3. Enrich file hash, signer, prevalence, parent process, command line, and threat-intelligence context.
4. Collect approved artefacts such as process details, relevant event logs, file metadata, and network connections.
5. Submit eligible samples to an approved sandbox under the organisation's data-handling policy.
6. Correlate sandbox results with endpoint process-tree and network evidence.
7. Assign severity and confidence; create or update the incident record.
8. Present recommended containment actions for analyst approval.
9. Execute isolation or quarantine only through an authorised integration and approval path.
10. Verify endpoint status, confirm no recurrence, and record the final outcome.

## Guardrails
- Never upload confidential files or sensitive customer data to an unapproved sandbox.
- Use least-privilege service accounts and secure secret storage.
- Require human approval for disruptive actions unless a formally approved policy permits automation.
- Log every action, actor, timestamp, result, and rollback path.
- Handle API errors and partial evidence collection safely.

## Interview explanation
“I designed an endpoint response workflow where the alert is first enriched with process, hash, user, and network context. The playbook collects approved artefacts and uses sandbox results to support the investigation. Before isolation or quarantine, it checks confidence and approval requirements. After response, it validates endpoint health and records the full action history.”
