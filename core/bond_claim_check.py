def evaluate_bond_claim(claimed_amount: float, bond_limit: float, overdue_days: int) -> dict:
    amt = float(claimed_amount)
    lim = max(0.0, float(bond_limit))
    days = int(overdue_days)
    eligible = days > 0 and amt <= lim
    return {"claimed": amt, "limit": lim, "overdue_days": days, "eligible": eligible}
