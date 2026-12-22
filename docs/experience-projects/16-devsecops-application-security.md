# Project 16 — DevSecOps and Application Security Finding Triage

**Topics:** SAST, DAST, SCA, dependency vulnerabilities, secrets detection, CI/CD security and AppSpider-style web testing.

> Portfolio case study. No real source code or company pipeline is used.

## Scenario
A security scan in a CI/CD pipeline identifies a high-severity dependency issue and a possible exposed secret.

## Investigation and remediation workflow
1. Validate the scanner finding, affected repository, branch, commit and build.
2. Determine whether the finding is reachable and exploitable in the application context.
3. For dependency issues, check package version, vulnerable component, fixed version and exploit context.
4. For suspected secrets, revoke or rotate exposed credentials; removing the string from source history alone is insufficient.
5. For DAST findings, validate the request/response and reproduce only in an authorised test environment.
6. Assess business impact and prioritise remediation using severity, exposure and exploitability.
7. Agree on remediation with the development owner and track the issue to closure.
8. Re-run the relevant scan and verify the fix.
9. Document accepted risks with owner, expiry and compensating controls.

## Pipeline security controls
- SAST and secret scanning on code changes
- SCA and dependency review
- DAST against authorised test environments
- Protected branches and code review
- Least-privilege CI/CD tokens and secret vaulting
- Build artefact integrity and audit trails

## Interview explanation
“When a pipeline reports an application security issue, I validate the finding and understand the affected code or dependency. I assess exploitability and business exposure, work with the developer to agree on remediation, and verify the fix through a new scan. For exposed secrets, I prioritise revocation and rotation rather than only deleting the value from the code.”
