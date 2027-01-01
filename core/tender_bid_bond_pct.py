def required_bond_amount(tender_value: float, bond_pct: float = 5.0) -> float:
    return round(float(tender_value) * (float(bond_pct) / 100.0), 3)
