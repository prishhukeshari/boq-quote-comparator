def check_fx_age(minutes_old: float, max_minutes: float = 60.0) -> bool:
    return float(minutes_old) <= float(max_minutes)
