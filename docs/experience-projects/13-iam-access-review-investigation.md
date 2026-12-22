# Project 13 — IAM Access Review and Suspicious Account Activity

**Topics:** Active Directory / identity logs, MFA, least privilege, access reviews, account lifecycle, service accounts.

> Synthetic case study. No real identity data is used.

## Scenario
An access review identifies a dormant account with unexpected group membership and recent sign-in activity.

## Investigation
1. Validate account owner, account type, status, last logon and business justification.
2. Review group membership changes and privileged role assignments.
3. Correlate sign-in logs, MFA outcomes, source device, VPN and endpoint events.
4. Check joiner/mover/leaver records and approved access requests.
5. Determine whether access is required, excessive, stale or potentially compromised.
6. Coordinate removal or restriction with the identity owner using approved change controls.
7. Verify the change and document the reviewer, evidence, decision and expiry.

## Key controls
- Least privilege and role-based access
- MFA and conditional access
- Periodic access certification
- Separate human, service and emergency accounts
- Owner and expiry for exceptions

## Interview explanation
“For an access review, I validate the account owner and business need, check current group and privileged access, and correlate unusual sign-ins or changes. I work with the application or identity owner to confirm whether access is still required. Any removal is approved and tracked, and I verify that the access change is completed.”
