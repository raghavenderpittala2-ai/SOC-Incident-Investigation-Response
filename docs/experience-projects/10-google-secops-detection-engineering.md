# Project 10 — Google SecOps UDM and YARA-L Detection Engineering

**Experience area demonstrated:** Google SecOps, Unified Data Model (UDM), search-based investigation, YARA-L detection concepts, rule tuning, and MITRE ATT&CK mapping.

> The examples below are learning material. Validate syntax and field availability against the Google SecOps tenant and YARA-L version before deployment.

## Objective
Demonstrate how a SOC analyst converts an investigation hypothesis into a repeatable detection use case.

## Use case: repeated authentication failures followed by success
1. Define the hypothesis: multiple failed authentication attempts from the same source against an account, followed by a successful login.
2. Identify required UDM fields for timestamp, principal user, source IP, event outcome, and target resource.
3. Check data coverage and parser normalisation before writing a rule.
4. Build a time-bounded correlation using a threshold and a subsequent success.
5. Map the behaviour to MITRE ATT&CK T1110 and T1078 where the evidence supports those techniques.
6. Test against known benign activity, password mistakes, service accounts, NAT, and synthetic attack events.
7. Review alert volume, precision, missed cases, and analyst feedback.
8. Tune thresholds and exceptions with documented ownership and expiry.
9. Monitor rule health and data-source changes.

## Detection engineering lifecycle
**Hypothesis → Telemetry validation → UDM field mapping → Rule development → Test → Tune → Deploy → Monitor → Review**

## Tuning considerations
- Confirm event outcome semantics and parser mappings.
- Avoid broad allowlists that hide activity from shared or privileged accounts.
- Use context such as MFA, device trust, source reputation, and asset criticality.
- Measure false positives and investigate potential false negatives using controlled test cases.

## Interview explanation
“When developing a Google SecOps use case, I start with an attack hypothesis and validate whether the required telemetry is mapped correctly to UDM. I then create the correlation logic, test it against benign and malicious scenarios, and tune the threshold using alert quality and analyst feedback. I also map the detection to MITRE ATT&CK and monitor the rule after deployment.”
