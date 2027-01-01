def estimate_daily_cap(warmup_day: int, max_cap: int = 7) -> int:
    day = max(1, int(warmup_day))
    if day <= 3:
        return min(3, max_cap)
    if day <= 7:
        return min(5, max_cap)
    return max_cap
