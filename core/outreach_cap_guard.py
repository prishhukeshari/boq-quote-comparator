def enforce_daily_cap(planned_sends: int, sent_today: int, daily_cap: int = 7) -> dict:
    cap = max(0, int(daily_cap))
    done = max(0, int(sent_today))
    rem = max(0, cap - done)
    allowed = min(max(0, int(planned_sends)), rem)
    return {"allowed": allowed, "remaining_quota": rem, "cap": cap}
