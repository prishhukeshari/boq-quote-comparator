def check_capacity_fit(order_value: float, max_single_po_value: float) -> dict:
    cap = max(0.0, float(max_single_po_value))
    val = float(order_value)
    fits = cap > 0 and val <= cap
    return {"fits_capacity": fits, "utilization_pct": round((val / cap) * 100.0, 2) if cap > 0 else 0.0}
