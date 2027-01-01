def compute_bid_spread_ratio(lowest_bid: float, highest_bid: float) -> float:
    low = float(lowest_bid)
    if low <= 0:
        return 0.0
    return round((float(highest_bid) - low) / low, 4)
