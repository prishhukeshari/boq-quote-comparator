def compute_forward_rate(spot: float, points_bps: float) -> float:
    return round(float(spot) + (float(points_bps) / 10000.0), 5)
