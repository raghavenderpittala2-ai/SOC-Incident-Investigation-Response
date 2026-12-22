# Interview Walkthrough

## 60-second explanation
I built a SOC Incident Investigation and Response toolkit using Python, KQL, and Sigma examples. It reads synthetic security events, applies detection logic for repeated failed logons followed by a successful login, suspicious PowerShell execution, and large outbound transfers, and generates structured alerts with severity, MITRE ATT&CK references, evidence, and analyst recommendations.

## Architecture
1. CSV event source represents normalised SIEM telemetry.
2. Python models standardise events and alerts.
3. Detection functions apply use-case logic.
4. Enrichment fields include severity, confidence, ATT&CK mapping, and next steps.
5. Reporting produces JSON and Markdown outputs.
6. KQL and Sigma examples show how the logic can be adapted to SIEM platforms.

## L2/L3 investigation approach
I first validate the alert and the quality of the telemetry. Then I enrich the account, host, IP, and asset context, correlate related identity, endpoint, network, and cloud events, establish scope and timeline, assess business impact, and recommend containment through the approved response process. I document evidence, decisions, and closure rationale.

## Engineering considerations
- Thresholds are environment-specific and require tuning.
- A keyword match is a lead for investigation, not a final malicious verdict.
- Production use requires authentication, RBAC, audit trails, secure integrations, deduplication, resilient storage, and change control.
- Containment actions should be gated by approval and validated evidence.

## Likely follow-up questions
**Why use both KQL and Sigma?** KQL demonstrates platform-specific querying while Sigma provides a portable detection format that can be translated for multiple SIEM products.

**How would you reduce false positives?** Establish baselines, add context and allowlists carefully, correlate multiple signals, test against historical data, and measure precision and recall.

**How would you improve this project?** Add schema validation, unit and integration coverage, alert deduplication, configurable thresholds, enrichment connectors, case management, and approval-gated response automation.
