def evaluate_delivery_sla(actual_weeks: float, max_weeks: float = 6.0) -> dict:
    a = float(actual_weeks)
    m = float(max_weeks)
    return {"actual_weeks": a, "max_weeks": m, "on_time": a <= m, "slip_weeks": round(max(0.0, a - m), 2)}
