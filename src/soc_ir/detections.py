from collections import defaultdict
from datetime import timedelta
from .models import Event, Alert
from .utils import parse_timestamp, is_private_or_local

def detect_auth_burst(events: list[Event], failure_threshold: int = 5, window_minutes: int = 30) -> list[Alert]:
    """Detect repeated failures followed by a success for the same user/source IP."""
    grouped: dict[tuple[str, str], list[Event]] = defaultdict(list)
    for event in events:
        if event.event_type.lower() in {"authentication", "login"}:
            grouped[(event.user.lower(), event.src_ip)].append(event)
    alerts: list[Alert] = []
    for (user, src_ip), rows in grouped.items():
        rows.sort(key=lambda e: parse_timestamp(e.timestamp))
        for success in rows:
            if success.action.lower() not in {"success", "succeeded", "logon_success"}:
                continue
            success_time = parse_timestamp(success.timestamp)
            prior = [e for e in rows if e.action.lower() in {"failure", "failed", "logon_failure"}
                     and timedelta(0) <= success_time - parse_timestamp(e.timestamp) <= timedelta(minutes=window_minutes)]
            if len(prior) >= failure_threshold:
                evidence = [e.to_dict() for e in prior[-10:]] + [success.to_dict()]
                alerts.append(Alert(
                    alert_id=f"AUTH-{len(alerts)+1:04d}",
                    title="Repeated failed logons followed by successful authentication",
                    severity="High", confidence="High", mitre=["T1110", "T1078"],
                    summary=f"User '{user}' had {len(prior)} failed authentication attempts from {src_ip} before a successful login within {window_minutes} minutes.",
                    evidence=evidence,
                    recommended_actions=[
                        "Validate the successful login with the user or service owner using an approved channel.",
                        "Review MFA result, sign-in location, device, user agent, and conditional-access outcome.",
                        "Check for activity by the account after the successful login and scope other affected accounts.",
                        "If compromise is confirmed, follow the approved account-containment and credential-reset process."
                    ]))
                break
    return alerts

def detect_suspicious_powershell(events: list[Event]) -> list[Alert]:
    indicators = ["-enc", "-encodedcommand", "downloadstring", "invoke-webrequest", " iwr ", "-windowstyle hidden", "-w hidden"]
    alerts: list[Alert] = []
    for event in events:
        if "powershell" not in (event.process + " " + event.command_line).lower():
            continue
        command = f" {event.command_line.lower()} "
        matches = [indicator.strip() for indicator in indicators if indicator in command]
        if matches:
            alerts.append(Alert(
                alert_id=f"PS-{len(alerts)+1:04d}", title="Potentially suspicious PowerShell execution",
                severity="High" if any(x in matches for x in ["encodedcommand", "downloadstring"]) else "Medium",
                confidence="Medium", mitre=["T1059.001"],
                summary=f"PowerShell on host '{event.host}' used command-line indicators: {', '.join(matches)}.",
                evidence=[event.to_dict()],
                recommended_actions=[
                    "Review the full process tree, parent process, user context, and script-block logs.",
                    "Check network connections and file writes associated with the process.",
                    "Retrieve and analyse the script safely in an isolated analysis environment.",
                    "Contain the endpoint only when evidence and the incident procedure justify it."
                ]))
    return alerts

def detect_large_outbound_transfer(events: list[Event], threshold_bytes: int = 50_000_000) -> list[Alert]:
    alerts: list[Alert] = []
    for event in events:
        if event.event_type.lower() not in {"network", "network_connection", "proxy"}:
            continue
        if event.bytes_out >= threshold_bytes and not is_private_or_local(event.dst_ip):
            alerts.append(Alert(
                alert_id=f"EGRESS-{len(alerts)+1:04d}", title="Large outbound data transfer to external IP",
                severity="High", confidence="Medium", mitre=["T1041"],
                summary=f"Host '{event.host}' sent {event.bytes_out:,} bytes to external destination {event.dst_ip}.",
                evidence=[event.to_dict()],
                recommended_actions=[
                    "Validate destination ownership, business purpose, and expected transfer volume.",
                    "Correlate proxy, DNS, firewall, endpoint, and cloud audit logs for the same host and user.",
                    "Check data classification and whether approved transfer channels were used.",
                    "Escalate to incident response and data owners if unauthorised transfer is suspected."
                ]))
    return alerts

def run_detections(events: list[Event]) -> list[Alert]:
    return detect_auth_burst(events) + detect_suspicious_powershell(events) + detect_large_outbound_transfer(events)
