def evaluate_supplier_capacity(committed_value: float, max_annual_capacity: float, buffer_pct: float = 15.0) -> dict:
    cap = max(0.0, float(max_annual_capacity))
    com = float(committed_value)
    usable = cap * (1.0 - float(buffer_pct) / 100.0)
    return {"committed": com, "usable_capacity": round(usable, 2), "overloaded": com > usable}
