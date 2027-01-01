def calculate_bond_amount(contract_value: float, bond_pct: float = 10.0) -> float:
    return round(float(contract_value) * (float(bond_pct) / 100.0), 3)
