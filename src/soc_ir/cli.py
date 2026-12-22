import argparse
import csv
from pathlib import Path
from .models import Event
from .detections import run_detections
from .reporting import write_reports

def load_events(path: str) -> list[Event]:
    events: list[Event] = []
    with Path(path).open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            events.append(Event(
                timestamp=row["timestamp"], event_type=row["event_type"], host=row.get("host", ""),
                user=row.get("user", ""), src_ip=row.get("src_ip", ""), dst_ip=row.get("dst_ip", ""),
                process=row.get("process", ""), command_line=row.get("command_line", ""),
                action=row.get("action", ""), bytes_out=int(row.get("bytes_out") or 0), details=row.get("details", "")
            ))
    return events

def main() -> None:
    parser = argparse.ArgumentParser(description="SOC incident detection and reporting demo")
    parser.add_argument("--input", required=True, help="Path to event CSV")
    parser.add_argument("--out", default="reports", help="Output directory")
    args = parser.parse_args()
    events = load_events(args.input)
    alerts = run_detections(events)
    json_path, md_path = write_reports(alerts, args.out)
    print(f"Loaded {len(events)} events; generated {len(alerts)} alerts.")
    print(f"JSON report: {json_path}\nMarkdown report: {md_path}")

if __name__ == "__main__":
    main()
