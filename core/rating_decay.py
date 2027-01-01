def apply_rating_decay(score: float, inactive_months: int, decay_per_month: float = 1.5) -> float:
    val = float(score) - max(0, int(inactive_months)) * float(decay_per_month)
    return round(max(0.0, min(100.0, val)), 2)
