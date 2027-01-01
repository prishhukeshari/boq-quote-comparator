def validate_send_interval(interval_seconds: int, min_seconds: int = 120, max_daily: int = 7) -> dict:
    sec = int(interval_seconds)
    return {"interval_ok": sec >= int(min_seconds), "daily_cap_ok": 1 <= int(max_daily) <= 25}
