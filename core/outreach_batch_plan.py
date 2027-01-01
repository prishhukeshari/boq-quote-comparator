def plan_batches(total_leads: int, daily_cap: int = 7, active_days: int = 5) -> dict:
    n = max(0, int(total_leads))
    cap = max(1, int(daily_cap))
    days = max(1, int(active_days))
    weekly = cap * days
    weeks_needed = (n + weekly - 1) // weekly if n else 0
    return {"total_leads": n, "daily_cap": cap, "weekly_capacity": weekly, "weeks_needed": weeks_needed}
