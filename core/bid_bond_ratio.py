def compute_bond_pct(bond_amount: float, bid_amount: float) -> float:
    amt = float(bid_amount)
    if amt <= 0:
        return 0.0
    return round((float(bond_amount) / amt) * 100.0, 2)
