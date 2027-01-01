def check_tax_clearance(valid_until_days: int, grace_days: int = 14) -> dict:
    d = int(valid_until_days)
    g = int(grace_days)
    return {"days_left": d, "compliant": d >= 0, "renew_alert": -g <= d <= g}
