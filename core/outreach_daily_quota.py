def remaining_quota(sent_today: int, daily_cap: int = 7) -> int:
    return max(0, int(daily_cap) - int(sent_today))
