# Project 15 — DLP Alert and Suspected Data Exfiltration Investigation

**Topics:** Data Loss Prevention, data classification, proxy, email, cloud upload, USB and egress monitoring.

> Synthetic scenario only. Do not include real sensitive data in the portfolio.

## Scenario
A DLP alert indicates that a user attempted to transfer a sensitive document to an external destination.

## Investigation
1. Validate policy, severity, user, device, destination, channel and timestamp.
2. Identify the data classification and exact policy condition without copying sensitive content into the case.
3. Determine whether the action was blocked, allowed, overridden or partially completed.
4. Correlate endpoint, browser, proxy, email, cloud audit and removable-media telemetry.
5. Validate business purpose with the data owner and check approved transfer methods.
6. Scope other transfers by the same user, device, destination and file fingerprint where available.
7. Escalate confirmed unauthorised transfer to incident response, privacy and data owners.
8. Recommend approved containment and access changes; preserve audit evidence.
9. Verify remediation and document impact.

## Interview explanation
“When I investigate a DLP alert, I first understand what policy triggered and what type of data was involved. I check whether the transfer was blocked or completed and correlate endpoint, proxy, email and cloud logs. I validate the business purpose with the data owner, scope related activity and escalate confirmed unauthorised transfers through the incident process.”
