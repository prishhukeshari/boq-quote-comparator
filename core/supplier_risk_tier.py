def assign_risk_tier(credit_over_limit: bool, doc_expired: int, sla_score: float) -> str:
    if credit_over_limit or int(doc_expired) > 0 or float(sla_score) < 60.0:
        return "HIGH_RISK"
    if float(sla_score) < 80.0:
        return "MEDIUM_RISK"
    return "LOW_RISK"
