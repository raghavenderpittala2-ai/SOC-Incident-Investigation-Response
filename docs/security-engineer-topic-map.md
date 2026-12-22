# Cybersecurity Engineer — Role-Based Topic Map

This index organises the cybersecurity topics relevant to a SOC / Security Operations Engineer with L2/L3 responsibilities and the tools represented in this portfolio.

**Experience integrity:** Topics are grouped by relevance to the user's stated skill set. A topic appearing here is not proof of production ownership or expert-level experience. Use the case studies as learning demonstrations and describe actual work accurately in interviews.

## 1. Security Operations Centre (SOC)
- SOC operating model, L1/L2/L3 responsibilities, escalation and handover
- Alert triage, enrichment, prioritisation, investigation and closure
- Incident severity, impact, confidence, SLA and evidence handling
- Incident response lifecycle: preparation, identification, containment, eradication, recovery, lessons learnt
- Root cause analysis, incident timeline and executive reporting
- Runbooks, playbooks, shift handover and stakeholder communication

## 2. SIEM and Detection Engineering
- Google SecOps / Chronicle: UDM, search, detection concepts and YARA-L
- Securonix: analytics, entity context, use cases and tuning
- FireEye Helix, IBM QRadar and Splunk fundamentals
- Log onboarding, parsing, normalisation, field mapping and data quality
- Correlation rules, thresholds, baselines, suppression and allowlisting
- Detection lifecycle, testing, tuning, versioning and monitoring
- Metrics: true/false positives, false negatives, precision, recall, alert volume and investigation time

## 3. EDR, XDR and Endpoint Security
- Trend Vision One, FireEye HX and Microsoft Defender concepts
- Endpoint telemetry, process trees, command lines and parent-child relationships
- File hashes, signer, reputation, prevalence and quarantine status
- Persistence: registry, services, scheduled tasks and startup locations
- Ransomware, malware, fileless activity and suspicious scripts
- Endpoint isolation and remediation approval workflow
- Agent health, policy enforcement and telemetry coverage

## 4. Email and Collaboration Security
- Proofpoint TAP/TRAP investigation workflow
- Email headers: From, Reply-To, Return-Path, Received and Message-ID
- SPF, DKIM and DMARC authentication and domain alignment
- URL, attachment, hash and sandbox analysis
- Phishing, business email compromise, email bombing and malicious campaigns
- Recipient scoping, click investigation, quarantine and message removal
- Mailbox rules, forwarding, OAuth consent and suspicious sign-ins

## 5. Threat Intelligence and Hunting
- IOC lifecycle, source confidence, freshness and expiry
- IP, domain, URL, hash and certificate enrichment
- IntSights-style TIP workflows and threat-feed validation
- DNS sinkhole and indicator blocking decisions
- MITRE ATT&CK tactics, techniques and detection mapping
- Hypothesis-led threat hunting and proactive search
- Campaign correlation, behavioural patterns and hunting reports

## 6. Digital Forensics and Malware Analysis
- Evidence preservation, chain of custody and investigation notes
- Windows event, process, file and registry artefacts
- Static and dynamic malware analysis concepts
- Sandbox submission and safe handling of samples
- Persistence, execution, network behaviour and IOC extraction
- Timeline construction and forensic reporting
- Memory, disk and network forensics fundamentals

## 7. Vulnerability Management and Application Security
- Qualys VMDR and Rapid7 InsightVM workflows
- Asset discovery, scan coverage, authenticated scanning and validation
- CVE, CVSS, EPSS and CISA KEV context
- Risk-based prioritisation, remediation SLAs and exception handling
- Rescanning and remediation verification
- AppSpider and DAST concepts
- SAST, DAST, SCA, dependency risk and secrets detection
- Secure coding findings, false-positive validation and developer handover

## 8. Identity, IAM and PAM
- Identity lifecycle: joiner, mover and leaver
- Authentication, authorisation, MFA and conditional access
- Privileged access management with Delinea concepts
- Vaulting, rotation, session monitoring and just-in-time access
- Privileged account misuse and suspicious authentication
- Access reviews, least privilege and service-account governance
- Entra ID / Active Directory security event investigation

## 9. Network and Infrastructure Security
- TCP/IP, DNS, DHCP, routing, subnetting, ports and protocols
- Firewall, proxy, IDS/IPS and network access control
- Zscaler Internet Access and Private Access concepts
- Forescout NAC, device profiling and rogue-device response
- DNS security, sinkholing and network segmentation
- VPN, RDP, lateral movement and remote-access investigation
- Network traffic analysis, flow logs and egress monitoring

## 10. Cloud Security
- AWS shared responsibility and account / network architecture
- VPC, subnets, security groups, NACLs and VPC Flow Logs
- CloudTrail, GuardDuty and IAM investigation
- Access keys, roles, policies and privilege escalation signals
- Cloud workload telemetry and SIEM integration
- Data exposure, unusual egress and cloud incident response
- Cloud configuration review and logging coverage

## 11. SOAR and Security Automation
- Alert enrichment and case creation
- IOC reputation lookup and evidence collection
- Playbook branching, retries, error handling and audit logging
- Sandbox orchestration and endpoint response workflows
- Human approval gates for disruptive actions
- API authentication, secrets management and least privilege
- Python automation, JSON, CSV and REST API basics

## 12. Data Protection and Security Controls
- DLP policy concepts and data movement investigation
- Sensitive data classification and exfiltration indicators
- USB, cloud upload, email and web transfer monitoring
- Zscaler web activity and policy violation investigation
- NAC and endpoint compliance
- Security policy exceptions and compensating controls

## 13. Governance, Risk and Compliance
- NIST Cybersecurity Framework and NIST incident response concepts
- ISO/IEC 27001 information security management concepts
- Risk assessment, control evidence and audit readiness
- Security policies, standards, procedures and exceptions
- Third-party risk and vulnerability remediation governance
- Incident metrics, management reporting and continual improvement

## 14. Secure Architecture and DevSecOps
- Zero Trust principles: verify explicitly, least privilege and assume breach
- Secure network and identity architecture
- CI/CD security gates and pipeline permissions
- SAST, DAST, SCA, container and infrastructure-as-code scanning
- Secrets management and software supply-chain risk
- Vulnerability triage with development teams
- Security design review and threat modelling fundamentals

## 15. Core engineering foundations
- Windows and Linux administration and logs
- PowerShell and Python fundamentals for security operations
- SQL / KQL-style querying and data analysis
- Git, GitHub, branches, commits and pull requests
- JSON, YAML, regular expressions and APIs
- Troubleshooting, documentation and change management

## Suggested portfolio sequence
1. SOC triage and incident response
2. SIEM detection engineering and tuning
3. EDR malware and endpoint response
4. Phishing and email security
5. Threat hunting and MITRE ATT&CK
6. Vulnerability management and application security
7. IAM / PAM and privileged access
8. Network security and DNS
9. AWS cloud monitoring
10. SOAR automation
11. DLP and data protection
12. GRC, Zero Trust and DevSecOps

## How to present this in interviews
Explain what you personally investigated or operated, what tools you used, what evidence you reviewed, and what decisions you made. For topics you have only practised in this portfolio, clearly call them lab or learning projects rather than production experience.
