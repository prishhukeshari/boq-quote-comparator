def compute_rank_gap(l1_rate: float, l2_rate: float) -> dict:
    l1 = float(l1_rate)
    l2 = float(l2_rate)
    gap = round(l2 - l1, 3)
    pct = round((gap / l1) * 100.0, 2) if l1 > 0 else 0.0
    return {"gap_abs": gap, "gap_pct": pct}
