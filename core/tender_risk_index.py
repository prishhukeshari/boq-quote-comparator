def compute_tender_risk_score(anomalies: int, compliance_issues: int, concentration_high: bool, fx_alert: bool) -> dict:
    score = min(100, int(anomalies) * 10 + int(compliance_issues) * 18 + (25 if concentration_high else 0) + (15 if fx_alert else 0))
    level = "LOW" if score < 25 else ("MEDIUM" if score < 60 else "HIGH")
    return {"risk_score": score, "risk_level": level}
