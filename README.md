# SOC Incident Investigation and Response Platform

An Advanced L2/L3 SOC portfolio project demonstrating security-event ingestion, detection engineering, alert enrichment, incident triage, and reporting using Python, KQL, and Sigma.

> **Portfolio lab only:** All events in this repository are synthetic. The project does not connect to production systems or perform endpoint isolation, account disablement, or other containment actions.

## Capabilities

- Parse structured security events from CSV.
- Detect brute-force activity followed by a successful login.
- Detect suspicious PowerShell execution patterns.
- Detect unusual outbound data-transfer volume.
- Enrich alerts with severity, MITRE ATT&CK references, and investigation guidance.
- Generate JSON alerts and a Markdown incident report.
- Include KQL and Sigma examples for SIEM adaptation.

## Repository layout

```text
.
├── docs/                 # Investigation process, playbooks, tuning and interview notes
├── rules/
│   ├── kql/              # Microsoft Sentinel / Defender Advanced Hunting examples
│   └── sigma/            # SIEM-agnostic detection examples
├── sample-data/          # Synthetic security events
├── src/soc_ir/           # Python detection and reporting package
├── tests/                # Unit tests
├── reports/              # Generated sample output
├── requirements.txt
└── README.md
```

## Requirements

- Python 3.10 or later
- Windows, Linux, or macOS

## Quick start

### Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
python -m soc_ir.cli --input sample-data/security_events.csv --out reports
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export PYTHONPATH=src
python -m unittest discover -s tests -v
python -m soc_ir.cli --input sample-data/security_events.csv --out reports
```

The CLI writes `alerts.json` and `incident_report.md` to the output directory.

## Detection use cases

| Use case | Detection idea | MITRE ATT&CK |
|---|---|---|
| Brute force followed by success | Multiple failed logons followed by a successful login for the same account and source IP | T1110 |
| Suspicious PowerShell | Encoded or hidden PowerShell execution indicators | T1059.001 |
| Unusual outbound transfer | High-volume outbound transfer within a defined time window | T1041 |

Thresholds are illustrative and must be tuned against the target environment, telemetry quality, and approved baselines.

## Investigation workflow

1. Validate the alert and confirm the detection logic.
2. Enrich the event with user, host, IP, asset criticality, and threat-intelligence context.
3. Correlate SIEM, EDR, identity, DNS, proxy, firewall, and cloud telemetry as applicable.
4. Establish scope, timeline, affected assets, and potential business impact.
5. Determine whether the activity is benign, suspicious, or confirmed malicious.
6. Recommend containment and recovery actions according to the organisation's incident-response process and approval model.
7. Record evidence, decisions, communication, and lessons learnt.

## Safety and data handling

- Use only synthetic or explicitly authorised data.
- Do not commit employer/customer logs, personal data, credentials, tokens, internal IP inventories, or confidential screenshots.
- Review all generated content before publishing it publicly.
- Validate and tune rules in a test environment before operational use.

## Project limitations

This is a demonstrator, not a production SIEM or SOAR platform. It uses CSV input and deterministic sample detections. Production deployment would require authenticated integrations, access controls, durable storage, audit logging, alert deduplication, monitoring, and controlled response integrations.

## Interview walkthrough

See [docs/interview-walkthrough.md](docs/interview-walkthrough.md) for a structured explanation of the design, investigation approach, limitations, and possible improvements.

## Author

**Raghavender Pittala**  
Senior SOC Analyst | Security Operations | Incident Response | Detection Engineering
