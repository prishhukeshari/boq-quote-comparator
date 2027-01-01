def requires_rebid(scope_delta_pct: float, threshold_pct: float = 25.0) -> bool:
    return abs(float(scope_delta_pct)) >= float(threshold_pct)
