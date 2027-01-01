def evaluate_fx_collar(rate: float, floor_rate: float, cap_rate: float) -> dict:
    r = float(rate)
    fl = float(floor_rate)
    cp = float(cap_rate)
    return {"rate": r, "within_collar": fl <= r <= cp, "clamped": round(max(fl, min(cp, r)), 5)}
