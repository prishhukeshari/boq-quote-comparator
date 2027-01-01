def compute_escalation_factor(base_index: float, current_index: float, weight: float = 0.7) -> float:
    base = float(base_index)
    if base <= 0:
        return 1.0
    ratio = float(current_index) / base
    return round(1.0 + float(weight) * (ratio - 1.0), 4)
