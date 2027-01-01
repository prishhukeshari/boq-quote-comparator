def is_within_budget_cap(bid_total: float, budget_cap: float, tolerance_pct: float = 5.0) -> bool:
    cap = float(budget_cap) * (1.0 + float(tolerance_pct) / 100.0)
    return float(bid_total) <= cap
