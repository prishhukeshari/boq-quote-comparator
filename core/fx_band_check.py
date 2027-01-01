def is_within_fx_band(rate: float, lower: float, upper: float) -> bool:
    r = float(rate)
    return float(lower) <= r <= float(upper)
