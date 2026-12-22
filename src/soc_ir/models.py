from dataclasses import dataclass, asdict
from typing import Any

@dataclass
class Event:
    timestamp: str
    event_type: str
    host: str = ""
    user: str = ""
    src_ip: str = ""
    dst_ip: str = ""
    process: str = ""
    command_line: str = ""
    action: str = ""
    bytes_out: int = 0
    details: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

@dataclass
class Alert:
    alert_id: str
    title: str
    severity: str
    confidence: str
    mitre: list[str]
    summary: str
    evidence: list[dict[str, Any]]
    recommended_actions: list[str]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
