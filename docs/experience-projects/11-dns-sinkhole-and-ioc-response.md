# Project 11 — DNS Sinkhole and IOC Investigation

**Experience area demonstrated:** Threat intelligence, DNS monitoring, IOC validation, endpoint correlation, network security controls, and incident scoping.

> Synthetic scenario only. Do not use fabricated indicators as real blocklist entries.

## Scenario
A DNS monitoring alert indicates that an internal endpoint queried a domain associated with suspicious activity. The analyst must determine whether this is a true threat, an outdated indicator, or a benign/incorrect match.

## Investigation workflow
1. Validate the DNS event, timestamp, client IP, queried domain, resolver, and response.
2. Check the IOC source, confidence, age, context, and expiry.
3. Correlate the query with endpoint process telemetry, browser activity, proxy logs, and network connections.
4. Identify the user and asset owner and assess asset criticality.
5. Search DNS and proxy telemetry for other clients querying the same domain.
6. Review whether the domain is linked to malware, phishing, command-and-control, or a shared hosting service.
7. Determine whether the query resulted in a connection and whether any payload or follow-on activity occurred.
8. Recommend DNS sinkholing or blocking only after validation and approval.
9. Monitor for repeat queries and investigate affected endpoints.

## Important considerations
- A DNS query alone does not prove compromise.
- Shared hosting and rapidly changing infrastructure can cause false positives.
- Record the source and expiry of each IOC and periodically review block decisions.
- Preserve the original query and response evidence for investigation.

## Interview explanation
“When a DNS sinkhole or IOC alert is raised, I validate the indicator source and correlate the DNS query with endpoint and proxy activity. I identify the process and user behind the query, search for other affected systems, and confirm whether a connection or malicious execution followed. I recommend blocking or sinkholing only after validating the IOC and its business impact.”
