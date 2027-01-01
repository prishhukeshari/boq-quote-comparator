from datetime import datetime, timezone

def can_send_followup(last_sent_iso: str, cooldown_days: int = 4, now_utc: datetime | None = None) -> bool:
    if not last_sent_iso:
        return True
    now = now_utc or datetime.now(timezone.utc)
    try:
        dt = datetime.fromisoformat(str(last_sent_iso).replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
    except ValueError:
        return True
    return (now - dt).total_seconds() >= int(cooldown_days) * 86400
