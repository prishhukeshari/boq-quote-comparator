def calc_daily_batch(remaining_leads: int, daily_cap: int = 7, interval_min: int = 3) -> dict:
    n = min(max(0, int(remaining_leads)), max(1, int(daily_cap)))
    return {"count": n, "interval_min": int(interval_min), "duration_min": max(0, (n - 1) * int(interval_min))}
