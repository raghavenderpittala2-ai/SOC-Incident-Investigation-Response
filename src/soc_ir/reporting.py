import json
from pathlib import Path
from .models import Alert

def write_reports(alerts: list[Alert], out_dir: str) -> tuple[Path, Path]:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    json_path = out / "alerts.json"
    md_path = out / "incident_report.md"
    json_path.write_text(json.dumps([a.to_dict() for a in alerts], indent=2), encoding="utf-8")
    lines = ["# SOC Detection and Investigation Report", "", f"**Alerts generated:** {len(alerts)}", "",
             "> Generated from fabricated portfolio data. Validate all findings before taking action.", ""]
    if not alerts:
        lines.append("No alerts matched the configured demonstration rules.")
    for alert in alerts:
        lines += [f"## {alert.alert_id}: {alert.title}", "", f"- **Severity:** {alert.severity}",
                  f"- **Confidence:** {alert.confidence}", f"- **MITRE ATT&CK:** {', '.join(alert.mitre)}", "",
                  alert.summary, "", "### Evidence", ""]
        for item in alert.evidence:
            lines.append(f"- `{item.get('timestamp')}` | {item.get('event_type')} | host={item.get('host')} | user={item.get('user')} | src={item.get('src_ip')} | dst={item.get('dst_ip')} | action={item.get('action')} | {item.get('details')}")
        lines += ["", "### Recommended analyst actions", ""]
        lines += [f"{i}. {action}" for i, action in enumerate(alert.recommended_actions, 1)]
        lines.append("")
    md_path.write_text("\n".join(lines), encoding="utf-8")
    return json_path, md_path
