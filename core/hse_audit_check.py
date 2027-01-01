def evaluate_hse_readiness(ltifr: float, has_method_statement: bool, ppe_verified: bool, max_ltifr: float = 0.5) -> dict:
    reasons = []
    if float(ltifr) > float(max_ltifr): reasons.append("LTIFR_EXCEEDED")
    if not has_method_statement: reasons.append("MISSING_MS")
    if not ppe_verified: reasons.append("PPE_UNVERIFIED")
    return {"passed": len(reasons) == 0, "reasons": reasons}
