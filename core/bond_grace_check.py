def is_within_grace_period(days_past_due: int, grace_days: int = 10) -> bool:
    d = int(days_past_due)
    return 0 <= d <= int(grace_days)
