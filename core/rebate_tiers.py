def calculate_volume_rebate(spend: float, tiers: list[tuple[float, float]] | None = None) -> dict:
    amt = float(spend)
    rules = tiers or [(100000.0, 5.0), (50000.0, 3.0), (20000.0, 1.5)]
    rate = 0.0
    for threshold, pct in sorted(rules, key=lambda x: x[0], reverse=True):
        if amt >= float(threshold):
            rate = float(pct)
            break
    return {"spend": amt, "rebate_pct": rate, "rebate_amount": round(amt * rate / 100.0, 3)}
