def evaluate_variation_order(base_contract: float, vo_amount: float, max_pct: float = 20.0) -> dict:
    base = max(1.0, float(base_contract))
    vo = float(vo_amount)
    pct = round((vo / base) * 100.0, 2)
    return {"vo_pct": pct, "within_cap": pct <= float(max_pct)}
