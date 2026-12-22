# Detection Logic and Tuning

## Brute force followed by successful authentication
- Group authentication events by user and source IP.
- Count failed logons in a rolling 30-minute window.
- Alert when at least five failures are followed by a success within the correlation period.
- MITRE ATT&CK: T1110 (Brute Force), T1078 (Valid Accounts).
- Tune for NAT, shared service accounts, VPN gateways, and identity-provider behaviour.

## Suspicious PowerShell
- Review encoded commands, download functions, web requests, and hidden-window indicators.
- MITRE ATT&CK: T1059.001 (PowerShell).
- Validate parent process, signer, script-block logs, network activity, and software deployment context.
- Do not treat a single keyword as proof of compromise.

## Large outbound transfer
- Demonstration threshold: 50 MB to a public destination.
- MITRE ATT&CK: T1041 (Exfiltration Over C2 Channel).
- Validate destination, data classification, approved business process, proxy and firewall records.
- A volume threshold alone is not proof of data exfiltration.

## General tuning
Track true positives, false positives, false negatives where measurable, precision, recall, alert volume, and analyst handling time. Maintain version history and test changes against representative benign and malicious samples.
