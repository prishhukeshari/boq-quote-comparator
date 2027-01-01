def evaluate_kpi_alerts(coverage_pct: float, outlier_pct: float, bounce_pct: float) -> list[str]:
    alerts = []
    if float(coverage_pct) < 85.0: alerts.append("LOW_BOQ_COVERAGE")
    if float(outlier_pct) > 15.0: alerts.append("HIGH_RATE_OUTLIERS")
    if float(bounce_pct) > 5.0: alerts.append("HIGH_BOUNCE_RATE")
    return alerts
