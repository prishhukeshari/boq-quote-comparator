def tag_volatility(daily_change_pct: float) -> str:
    v = abs(float(daily_change_pct))
    if v >= 3.0: return "HIGH"
    if v >= 1.0: return "MODERATE"
    return "LOW"
