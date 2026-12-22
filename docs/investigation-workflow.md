# SOC Investigation Workflow

## 1. Alert validation
- Confirm alert timestamp, source, rule version, and triggering event.
- Check required telemetry fields and identify parsing gaps.
- Determine whether the rule matched an expected administrative or business activity.

## 2. Enrichment
- Resolve user, host, source/destination IP, asset owner, and business criticality.
- Review identity risk, MFA outcome, endpoint posture, threat-intelligence context, and recent changes.
- Use approved sources and record the time range queried.

## 3. Correlation and scoping
- Search authentication, endpoint, DNS, proxy, firewall, email, and cloud logs.
- Identify related accounts, hosts, indicators, and activity before and after the alert.
- Build a timeline and distinguish confirmed evidence from assumptions.

## 4. Assessment
Classify the activity as benign, suspicious, or confirmed malicious. Record severity, confidence, impact, and rationale separately.

## 5. Response and closure
- Recommend containment through approved incident procedures.
- Coordinate with system, identity, network, and business owners.
- Validate remediation, document evidence, and capture lessons learnt.
