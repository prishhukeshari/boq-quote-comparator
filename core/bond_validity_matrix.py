def classify_bond_health(days_to_expiry: int, coverage_pct: float, min_coverage: float = 5.0) -> dict:
    d = int(days_to_expiry)
    cov = float(coverage_pct)
    if d < 0:
        state = "EXPIRED"
    elif cov < float(min_coverage):
        state = "UNDER_COVERED"
    elif d <= 21:
        state = "RENEWAL_DUE"
    else:
        state = "HEALTHY"
    return {"days_to_expiry": d, "coverage_pct": cov, "state": state}
