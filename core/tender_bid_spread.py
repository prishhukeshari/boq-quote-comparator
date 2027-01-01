def compute_bid_spread_pct(bids: list[float]) -> float:
    vals = [float(x) for x in bids if x is not None and float(x) > 0]
    if len(vals) < 2:
        return 0.0
    low, high = min(vals), max(vals)
    return round(((high - low) / low) * 100.0, 2)
