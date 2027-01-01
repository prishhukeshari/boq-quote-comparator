def build_bond_release_schedule(bond_value: float, tranches: int = 2) -> list[dict]:
    n = max(1, int(tranches))
    share = round(float(bond_value) / n, 3)
    return [{"tranche": i + 1, "amount": share} for i in range(n)]
