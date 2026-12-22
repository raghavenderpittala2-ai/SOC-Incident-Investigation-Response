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


## Additional experience-based portfolio case studies

These are anonymised, synthetic demonstrations of SOC work areas represented in my professional skill set. They are not copies of employer/customer incidents or proprietary playbooks.

| Project | Skills demonstrated | Documentation |
|---|---|---|
| Phishing Email Investigation | Proofpoint-style triage, SPF/DKIM/DMARC alignment, URL and attachment analysis, mail campaign scoping | [Open case study](docs/experience-projects/01-phishing-email-investigation.md) |
| EDR Malware Investigation | Trend Vision One / EDR workflow, process-tree analysis, IOC enrichment, endpoint response | [Open case study](docs/experience-projects/02-edr-malware-investigation.md) |
| Vulnerability Management | Qualys / Rapid7 workflow, CVSS, EPSS, KEV, remediation verification | [Open case study](docs/experience-projects/03-vulnerability-management.md) |
| AWS VPC Flow Logs Investigation | Cloud network telemetry, CloudTrail and GuardDuty correlation, outbound traffic triage | [Open case study](docs/experience-projects/04-aws-vpc-flow-log-investigation.md) |
| PAM Privileged Access Investigation | Delinea-style PAM monitoring, session review, access approval and audit evidence | [Open case study](docs/experience-projects/05-pam-privileged-access-investigation.md) |
| Windows Threat Hunting | Event-log tampering, Windows event correlation, MITRE ATT&CK T1070.001 | [Open case study](docs/experience-projects/06-threat-hunting-windows-activity.md) |

Each case study includes a scenario, investigation workflow, evidence checklist or decision points, and an interview explanation. They are portfolio demonstrations and should not be described as independently deployed production projects.


| Suspicious RDP Investigation | Windows logons, RDP, MFA/VPN correlation, lateral movement | [Open case study](docs/experience-projects/07-suspicious-rdp-investigation.md) |
| Email Bombing Investigation | Proofpoint-style email triage, campaign analysis, mailbox and identity review | [Open case study](docs/experience-projects/08-proofpoint-email-bomb-investigation.md) |
| EDR Response Automation | Trend Vision One-style enrichment, artefact collection, sandbox and approval gates | [Open case study](docs/experience-projects/09-trend-vision-one-response-automation.md) |
| Google SecOps Detection Engineering | UDM, YARA-L concepts, correlation, MITRE mapping and tuning | [Open case study](docs/experience-projects/10-google-secops-detection-engineering.md) |
| DNS Sinkhole and IOC Response | DNS investigation, threat intelligence, IOC validation and scoping | [Open case study](docs/experience-projects/11-dns-sinkhole-and-ioc-response.md) |
| SIEM Detection Tuning | False-positive analysis, rule testing, precision/recall and change control | [Open case study](docs/experience-projects/12-detection-tuning-and-alert-quality.md) |


## More SOC experience case studies

| Project | Skills demonstrated | Documentation |
|---|---|---|
| Suspicious RDP Investigation | Windows logons, RDP, MFA/VPN correlation, lateral movement | [Open case study](docs/experience-projects/07-suspicious-rdp-investigation.md) |
| Email Bombing Investigation | Email gateway triage, campaign analysis, mailbox and identity review | [Open case study](docs/experience-projects/08-proofpoint-email-bomb-investigation.md) |
| EDR Response Automation | Endpoint enrichment, artefact collection, sandbox and approval gates | [Open case study](docs/experience-projects/09-trend-vision-one-response-automation.md) |
| Google SecOps Detection Engineering | UDM, YARA-L concepts, correlation, MITRE mapping and tuning | [Open case study](docs/experience-projects/10-google-secops-detection-engineering.md) |
| DNS Sinkhole and IOC Response | DNS investigation, threat intelligence, IOC validation and scoping | [Open case study](docs/experience-projects/11-dns-sinkhole-and-ioc-response.md) |
| SIEM Detection Tuning | False-positive analysis, rule testing, precision/recall and change control | [Open case study](docs/experience-projects/12-detection-tuning-and-alert-quality.md) |


## Complete Cybersecurity Engineer topic coverage

See the [Cybersecurity Engineer Role-Based Topic Map](docs/security-engineer-topic-map.md) for a structured guide covering SOC operations, SIEM, EDR/XDR, email security, threat intelligence, threat hunting, DFIR, vulnerability management, application security, IAM/PAM, network security, AWS cloud security, SOAR, DLP, GRC, Zero Trust and DevSecOps.

### Additional case studies
| Project | Main topics | Documentation |
|---|---|---|
| IAM Access Review | Identity lifecycle, MFA, least privilege and privileged access | [Open case study](docs/experience-projects/13-iam-access-review-investigation.md) |
| Network Firewall and IDS/IPS | Firewall, proxy, network telemetry and segmentation | [Open case study](docs/experience-projects/14-network-firewall-ids-investigation.md) |
| DLP and Data Exfiltration | Data classification, endpoint, email and cloud transfer | [Open case study](docs/experience-projects/15-dlp-data-exfiltration-investigation.md) |
| DevSecOps and Application Security | SAST, DAST, SCA, secrets and CI/CD | [Open case study](docs/experience-projects/16-devsecops-application-security.md) |
| Zero Trust Architecture | Identity, device trust, least privilege and segmentation | [Open case study](docs/experience-projects/17-zero-trust-security-architecture.md) |
| Incident Reporting and RCA | Timeline, evidence, root cause and corrective actions | [Open case study](docs/experience-projects/18-security-incident-reporting-and-rca.md) |
