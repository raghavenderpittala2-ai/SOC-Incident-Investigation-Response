# Project 01 — Phishing Email Investigation and Response

**Experience area demonstrated:** Proofpoint TAP/TRAP, email-header analysis, URL and attachment investigation, IOC handling, user impact assessment, and incident response.

> This is a portfolio case study based on common SOC work patterns. All domains, addresses, indicators, and events are synthetic. It is not an actual employer incident.

## Scenario
A user reports an unexpected email that claims to be an invoice notification. The message contains a link and an attachment. The SOC must determine whether it is malicious, identify recipients, and recommend remediation.

## Investigation workflow
1. Preserve the original message and full headers in an approved evidence location.
2. Review visible From, Reply-To, Return-Path, sending IP, Message-ID, and Received chain.
3. Validate SPF, DKIM, and DMARC authentication **and alignment**. A passing SPF result alone does not establish DMARC success.
4. Inspect URLs and attachment metadata using approved, isolated analysis services. Do not open suspicious files on a normal workstation.
5. Search the mail gateway for the same sender, subject, URL, attachment hash, and campaign indicators.
6. Identify users who received, opened, clicked, or submitted credentials.
7. If confirmed malicious, request message quarantine/removal and indicator blocking through the approved email-security process.
8. If credentials were submitted, coordinate identity response, session revocation, and credential reset.
9. Record scope, evidence, user impact, actions, and closure rationale.

## Example header assessment
- Visible From: `billing@example-corp.test`
- Return-Path: `bounce@mailer-sim.test`
- SPF: pass for `mailer-sim.test`
- DKIM: pass for `mailer-sim.test`
- DMARC: fail for visible From domain

**Assessment:** SPF passed for the envelope sender, but the authenticated domain does not align with the visible From domain. Verify DKIM alignment too. If neither SPF nor DKIM aligns, DMARC fails.

## Evidence to capture
- Message headers and gateway trace ID
- Sender and recipient scope
- URL and attachment hashes
- Authentication results and alignment
- Click and endpoint telemetry
- Containment and recovery confirmation

## Interview explanation
“I investigate phishing alerts by validating the message headers, checking SPF, DKIM and DMARC results with alignment, and analysing URLs and attachments safely. I then search the email gateway for other recipients and correlate click activity with endpoint and identity logs. If the message is confirmed malicious, I coordinate removal, block relevant indicators through the approved process, and check whether any user credentials or endpoints were affected.”
