# Project 12 — SIEM Detection Tuning and Alert Quality Improvement

**Experience area demonstrated:** SIEM correlation rules, false-positive analysis, alert quality, use-case lifecycle, and SOC metrics.

> This is a portfolio methodology. No employer alert volumes or performance figures are claimed.

## Objective
Improve the quality of a noisy detection without reducing visibility of genuine attacks.

## Tuning workflow
1. Select a detection with recurring false positives and confirm its business purpose.
2. Review representative true-positive, false-positive, and edge-case events.
3. Identify common benign patterns such as approved scanners, service accounts, maintenance windows, known management hosts, or expected applications.
4. Check telemetry quality, field normalisation, time zones, duplicate events, and missing data.
5. Add context and correlation rather than relying only on a single event or keyword.
6. Create narrow, documented exceptions with an owner, reason, and review/expiry date.
7. Replay historical or synthetic test data against the revised logic.
8. Compare alert volume, precision, recall where ground truth is available, and analyst handling effort.
9. Peer review, version, deploy, and monitor the rule.
10. Revisit the rule after changes to infrastructure, applications, or attack patterns.

## Metrics
- Alert volume and trend
- True-positive and false-positive counts
- Precision = TP / (TP + FP)
- Recall = TP / (TP + FN), when missed events can be measured
- Mean time to acknowledge and investigate
- Detection coverage and telemetry health

## Interview explanation
“When tuning a SIEM rule, I first understand why the alert is noisy and review actual samples. I identify benign patterns, validate the telemetry, and improve the logic using context and correlation. I test the revised rule against known scenarios, document any exceptions, and compare alert quality before and after deployment. I avoid broad allowlisting because it can create detection gaps.”
