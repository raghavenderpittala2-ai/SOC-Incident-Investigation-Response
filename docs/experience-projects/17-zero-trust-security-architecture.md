# Project 17 — Zero Trust Access and Security Architecture Review

**Topics:** Zero Trust, identity-first security, device trust, conditional access, segmentation and least privilege.

> Conceptual architecture case study, not a claim of production architecture deployment.

## Objective
Review access to a sensitive internal application and identify improvements using Zero Trust principles.

## Review workflow
1. Identify users, devices, application, data sensitivity and access paths.
2. Validate strong identity, MFA and conditional access requirements.
3. Assess device posture, endpoint protection, patch status and compliance.
4. Check least-privilege access, privileged elevation and session controls.
5. Review network segmentation and whether access is limited to the required application.
6. Confirm logging of authentication, device, policy and application activity.
7. Identify gaps and propose staged remediation with owners and measurable acceptance criteria.
8. Test access from compliant and non-compliant devices in a lab or approved pilot.
9. Review logs and tune policy to reduce unintended business disruption.

## Design principles
- Verify explicitly using identity, device and context signals.
- Apply least privilege and time-bound privileged access.
- Assume breach and limit lateral movement.
- Continuously monitor and re-evaluate access.
- Log policy decisions for investigation and audit.

## Interview explanation
“In a Zero Trust review, I look at identity, device health, application sensitivity and access context rather than trusting a user only because they are on the internal network. I assess MFA, conditional access, least privilege, segmentation and monitoring, then recommend staged changes and validate them in an approved pilot.”
