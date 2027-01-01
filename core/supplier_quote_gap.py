def compute_l1_l2_gap_pct(l1_total: float, l2_total: float) -> float:
    base = float(l1_total)
    if base <= 0:
        return 0.0
    return round(((float(l2_total) - base) / base) * 100.0, 2)
