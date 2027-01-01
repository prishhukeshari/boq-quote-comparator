def estimate_swap_points(spot: float, forward: float, units: float = 1.0) -> dict:
    pts = round(float(forward) - float(spot), 5)
    return {"swap_points": pts, "total_adjustment": round(pts * float(units), 3)}
