# Project 04 — AWS VPC Flow Logs and Cloud Network Investigation

**Experience area demonstrated:** AWS VPC Flow Logs, cloud network monitoring, SIEM correlation, suspicious traffic analysis, and incident triage.

> This case study uses synthetic examples. It does not access an AWS account.

## Scenario
A cloud monitoring alert identifies an unusual outbound connection from a workload subnet. The analyst must determine whether it is expected application traffic, misconfiguration, or possible command-and-control/data transfer.

## Investigation workflow
1. Identify the source ENI, private IP, destination IP, port, protocol, action, byte count, and time range.
2. Map the ENI and IP to the EC2 instance, workload, account, VPC, subnet, and owner.
3. Check whether the flow was accepted or rejected and compare with approved network paths.
4. Correlate VPC Flow Logs with CloudTrail, GuardDuty, DNS, proxy, EDR, and application logs.
5. Review destination reputation and whether the destination/port is expected for the workload.
6. Compare outbound volume and connection frequency with the workload baseline.
7. Check for related IAM changes, instance role activity, new access keys, or unusual API calls.
8. Scope other workloads with the same destination or behaviour.
9. Recommend network containment or credential response only after validating evidence and following the cloud incident process.

## Key questions
- Is the destination expected and business-approved?
- Is the traffic volume unusual for this workload?
- Was the connection accepted?
- Did the instance or role show suspicious activity in CloudTrail?
- Is there endpoint or DNS evidence supporting compromise?
- Are other resources communicating with the same destination?

## Interview explanation
“For AWS network alerts, I start with VPC Flow Logs to identify the source, destination, port, protocol, action, and bytes transferred. I map the IP or ENI to the cloud asset and correlate the activity with CloudTrail, GuardDuty, DNS, and endpoint telemetry. I establish whether the connection is expected, scope related resources, and recommend response actions based on the combined evidence.”
