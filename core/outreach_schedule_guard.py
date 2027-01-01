def validate_gulf_send_plan(daily_cap: int, interval_min: int, start_hour_local: int) -> dict:
    cap_ok = 1 <= int(daily_cap) <= 15
    gap_ok = int(interval_min) >= 2
    win_ok = 8 <= int(start_hour_local) <= 16
    return {"valid": cap_ok and gap_ok and win_ok, "daily_cap": int(daily_cap), "interval_min": int(interval_min)}
