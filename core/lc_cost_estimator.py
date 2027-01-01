def estimate_lc_fees(order_value: float, lc_fee_pct: float = 0.75, advising_fee: float = 150.0) -> dict:
    pct_cost = round(float(order_value) * (float(lc_fee_pct) / 100.0), 3)
    total = round(pct_cost + float(advising_fee), 3)
    return {"order_value": round(float(order_value), 3), "lc_pct_cost": pct_cost, "advising_fee": float(advising_fee), "total_lc_cost": total}
