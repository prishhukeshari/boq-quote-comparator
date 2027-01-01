def compute_late_fee(amount: float, overdue_days: int, monthly_rate_pct: float = 1.5) -> float:
    if int(overdue_days) <= 0:
        return 0.0
    months = int(overdue_days) / 30.0
    return round(float(amount) * (float(monthly_rate_pct) / 100.0) * months, 3)
