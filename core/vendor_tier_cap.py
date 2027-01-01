def cap_supplier_allocation(requested_pct: float, max_pct: float = 70.0) -> float:
    return round(max(0.0, min(float(max_pct), float(requested_pct))), 2)
