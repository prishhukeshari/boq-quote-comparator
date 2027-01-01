from datetime import datetime, timezone

def evaluate_tender_deadline(deadline_iso: str, now_utc: datetime | None = None) -> dict:
    now = now_utc or datetime.now(timezone.utc)
    try:
        dt = datetime.fromisoformat(str(deadline_iso).replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
    except ValueError:
        return {"hours_remaining": None, "status": "INVALID_DATE"}
    hours = round((dt - now).total_seconds() / 3600.0, 2)
    status = "EXPIRED" if hours < 0 else ("URGENT" if hours <= 24 else "OPEN")
    return {"hours_remaining": hours, "status": status}
