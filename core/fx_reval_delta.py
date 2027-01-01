def compute_reval_pnl(units: float, book_rate: float, spot_rate: float) -> float:
    return round(float(units) * (float(spot_rate) - float(book_rate)), 3)
