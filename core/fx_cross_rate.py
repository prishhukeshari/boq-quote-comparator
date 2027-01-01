def compute_cross_rate(amount_in_ccy: float, ccy_to_usd: float, usd_to_target: float) -> float:
    usd_val = float(amount_in_ccy) * float(ccy_to_usd)
    return round(usd_val * float(usd_to_target), 4)
