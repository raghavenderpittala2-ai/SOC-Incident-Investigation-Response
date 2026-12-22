# Project 14 — Firewall, Proxy and IDS/IPS Alert Investigation

**Topics:** Network security monitoring, TCP/IP, DNS, ports, firewall, proxy, IDS/IPS, network segmentation.

> Synthetic portfolio scenario. Addresses and events are illustrative only.

## Scenario
An IDS/IPS alert reports repeated outbound connections from a workstation to an unusual destination.

## Investigation
1. Validate source/destination IP, port, protocol, action, signature, timestamp and sensor.
2. Determine whether the traffic was allowed, blocked or reset.
3. Identify the endpoint, user, process and asset criticality.
4. Correlate firewall, proxy, DNS, EDR and authentication telemetry.
5. Check destination reputation, domain resolution and connection frequency.
6. Review whether the signature is current and whether the traffic matches an approved application.
7. Search for the same destination and behaviour across other assets.
8. Recommend blocking or segmentation changes only after validation and approval.
9. Confirm the control action and monitor for recurrence.

## Interview explanation
“I validate the network alert and check whether the connection was allowed or blocked. Then I map the source to an endpoint and user, correlate DNS, proxy and EDR logs, and assess whether the traffic is expected. I scope other systems and coordinate a block or containment action if the evidence supports it.”
