def detect_fx_drift(old_rate: float, new_rate: float, warn_pct: float = 3.0) -> dict:
    base = float(old_rate)
    if base <= 0:
        return {"drift_pct": 0.0, "alert": False}
    pct = round(((float(new_rate) - base) / base) * 100.0, 2)
    return {"drift_pct": pct, "alert": abs(pct) >= float(warn_pct)}
