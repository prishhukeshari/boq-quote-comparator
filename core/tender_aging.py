from datetime import datetime, timezone

def compute_aging_buckets(created_iso: str, now_utc: datetime | None = None) -> dict:
    now = now_utc or datetime.now(timezone.utc)
    try:
        dt = datetime.fromisoformat(str(created_iso).replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
    except ValueError:
        return {"days": 0, "bucket": "UNKNOWN"}
    days = max(0, int((now - dt).total_seconds() // 86400))
    bucket = "0-7d" if days <= 7 else ("8-14d" if days <= 14 else ("15-30d" if days <= 30 else "30d+"))
    return {"days": days, "bucket": bucket}
