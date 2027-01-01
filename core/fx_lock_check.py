def check_fx_lock(locked_rate: float, spot_rate: float, buffer_pct: float = 2.0) -> dict:
    base = max(1e-9, float(locked_rate))
    diff_pct = round(((float(spot_rate) - base) / base) * 100.0, 2)
    return {"diff_pct": diff_pct, "breach": abs(diff_pct) > float(buffer_pct)}
