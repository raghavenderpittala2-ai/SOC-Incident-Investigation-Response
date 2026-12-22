from datetime import datetime, timezone
from ipaddress import ip_address

def parse_timestamp(value: str) -> datetime:
    """Parse ISO-8601 timestamp; naive values are treated as UTC for this demo."""
    dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    return dt.replace(tzinfo=timezone.utc) if dt.tzinfo is None else dt

def is_private_or_local(ip: str) -> bool:
    if not ip:
        return True
    try:
        address = ip_address(ip)
        return address.is_private or address.is_loopback or address.is_link_local
    except ValueError:
        return False
