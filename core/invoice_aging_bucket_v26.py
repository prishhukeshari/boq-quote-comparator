def classify_aging_days(days_overdue: int) -> str:
    d = int(days_overdue)
    if d <= 0: return "CURRENT"
    if d <= 30: return "1_30_DAYS"
    if d <= 60: return "31_60_DAYS"
    if d <= 90: return "61_90_DAYS"
    return "90_PLUS_DAYS"
