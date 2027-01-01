def assign_followup_priority(estimated_value: float, high_threshold: float = 25000.0) -> str:
    return "HIGH" if float(estimated_value) >= float(high_threshold) else "NORMAL"
