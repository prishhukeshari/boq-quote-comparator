def compute_spread_bps(bid_rate: float, ask_rate: float) -> float:
    return round((float(ask_rate) - float(bid_rate)) * 10000.0, 2)
