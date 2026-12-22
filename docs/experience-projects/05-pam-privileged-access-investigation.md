# Project 05 — PAM and Suspicious Privileged Access Investigation

**Experience area demonstrated:** Delinea PAM, privileged session monitoring, access review, identity investigation, and audit evidence.

> All users, systems, and events are fictional examples.

## Scenario
A privileged account is used outside its normal access window, or a privileged session is created without an expected change record.

## Investigation workflow
1. Validate the PAM alert, account, target system, session ID, time, and access method.
2. Confirm whether the account is human, shared, service, or emergency access.
3. Check approval, ticket/change reference, access request, and policy outcome.
4. Review session recording or command audit where authorised.
5. Correlate with identity-provider sign-ins, MFA, endpoint logs, VPN, and target-system logs.
6. Check for privilege changes, new credentials, unusual commands, and activity outside the approved scope.
7. Establish whether the access was approved, misused, or potentially compromised.
8. Escalate to the account owner and IAM/PAM team; recommend credential rotation or access revocation through the approved process if compromise is supported.
9. Preserve audit evidence and record the access-review outcome.

## Interview explanation
“When investigating privileged access, I validate the account, target system, access approval, session time, and ticket reference. I review the PAM session evidence and correlate it with identity and endpoint logs. If the activity is unauthorised, I escalate for controlled access revocation or credential rotation and preserve the audit trail.”
