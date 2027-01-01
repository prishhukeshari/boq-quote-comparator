def score_rfp_compliance(mandatory_met: int, mandatory_total: int, technical_score: float) -> dict:
    total = max(1, int(mandatory_total))
    ratio = min(1.0, max(0.0, int(mandatory_met) / total))
    passed = ratio >= 1.0 and float(technical_score) >= 70.0
    return {"compliance_ratio": round(ratio, 3), "technical_score": float(technical_score), "qualified": passed}
