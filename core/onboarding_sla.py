def check_onboarding_sla(days_elapsed: int, target_days: int = 5) -> dict:
    d = int(days_elapsed)
    t = max(1, int(target_days))
    return {"days_elapsed": d, "target_days": t, "on_track": d <= t, "breach_days": max(0, d - t)}
