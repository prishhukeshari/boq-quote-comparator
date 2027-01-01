def check_insurance_status(days_left: int, warn_days: int = 21) -> str:
    d = int(days_left)
    if d < 0:
        return "EXPIRED"
    if d <= int(warn_days):
        return "EXPIRING_SOON"
    return "ACTIVE"
