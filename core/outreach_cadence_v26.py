def build_cadence_schedule(total_leads: int, daily_cap: int = 7) -> dict:
    leads = max(0, int(total_leads))
    cap = max(1, int(daily_cap))
    days = (leads + cap - 1) // cap if leads > 0 else 0
    return {"total_leads": leads, "daily_cap": cap, "estimated_days": days}
