def cap_bond_penalty(penalty_amount: float, max_cap: float) -> float:
    return round(max(0.0, min(float(penalty_amount), float(max_cap))), 3)
