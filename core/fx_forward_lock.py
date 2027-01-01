def evaluate_forward_hedge(spot_rate: float, forward_rate: float, notional: float) -> dict:
    diff = float(forward_rate) - float(spot_rate)
    cost = round(diff * float(notional), 3)
    return {"spot": float(spot_rate), "forward": float(forward_rate), "carry_cost": cost, "favorable": diff <= 0}
