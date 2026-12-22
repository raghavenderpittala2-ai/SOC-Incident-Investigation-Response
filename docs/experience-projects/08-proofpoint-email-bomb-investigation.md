# Project 08 — Email Bombing and Mailbox Abuse Investigation

**Experience area demonstrated:** Proofpoint TAP/TRAP-style email security triage, message-volume analysis, phishing investigation, mailbox impact assessment, and coordinated response.

> Synthetic portfolio scenario only. No actual mailbox data or employer indicators are included.

## Scenario
A user reports receiving a sudden high volume of unwanted messages. The SOC must determine whether this is bulk spam, a targeted email-bombing attempt, or a distraction accompanying account or financial fraud.

## Investigation workflow
1. Confirm the affected mailbox, first observed time, message volume, and user impact.
2. Search the email gateway for common sender patterns, subjects, Message-IDs, URLs, attachment hashes, and sending infrastructure.
3. Group messages by sender, domain, campaign, and delivery time to identify bursts and common indicators.
4. Check for password-reset notifications, MFA prompts, payment alerts, account changes, or other high-risk messages hidden in the volume.
5. Review sign-in logs and mailbox audit activity for suspicious access, forwarding rules, inbox rules, OAuth grants, or unusual outbound messages.
6. Identify other affected recipients and determine whether the campaign is organisation-wide.
7. Apply approved gateway controls, quarantine/removal, sender/domain blocking, and mailbox protections where justified.
8. Coordinate identity response if suspicious sign-ins or account changes are found.
9. Confirm message flow has returned to normal and document scope and actions.

## Important analyst distinction
Email bombing is not automatically proof of account compromise. Treat the mail flood as a possible availability/distraction event and independently investigate account access and high-risk notifications.

## Interview explanation
“When a user reports an email flood, I analyse the message pattern in the email gateway, identify common senders and campaign indicators, and search for other affected users. In parallel, I check identity and mailbox audit logs for suspicious sign-ins, forwarding rules, or account changes. I coordinate mail cleanup and blocking through approved controls and verify whether there is any related account compromise.”
