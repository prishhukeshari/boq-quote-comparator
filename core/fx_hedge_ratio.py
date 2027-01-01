def recommend_hedge_pct(exposure_usd: float, volatility_pct: float) -> float:
    if float(exposure_usd) <= 0:
        return 0.0
    v = float(volatility_pct)
    if v >= 5.0: return 100.0
    if v >= 2.0: return 75.0
    return 50.0
