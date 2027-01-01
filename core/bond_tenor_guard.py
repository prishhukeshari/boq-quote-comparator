def check_bond_tenor(tenor_days: int, min_days: int = 90) -> dict:
    t = int(tenor_days)
    req = int(min_days)
    return {"tenor_days": t, "min_days": req, "valid": t >= req, "shortfall_days": max(0, req - t)}
