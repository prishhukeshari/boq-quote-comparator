def detect_fx_slippage(quoted_rate: float, execution_rate: float, max_slip_pct: float = 1.5) -> dict:
    q = float(quoted_rate)
    e = float(execution_rate)
    slip_pct = round(((e - q) / q) * 100.0, 3) if q > 0 else 0.0
    return {"slip_pct": slip_pct, "alert": abs(slip_pct) > float(max_slip_pct)}
