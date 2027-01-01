def compute_lot_shares(total_qty: float, lots: int = 2) -> list[float]:
    n = max(1, int(lots))
    base = round(float(total_qty) / n, 3)
    return [base for _ in range(n)]
