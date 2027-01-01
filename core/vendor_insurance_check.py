def check_insurance_coverage(policy_limit: float, required_limit: float, active: bool = True) -> dict:
    pol = float(policy_limit)
    req = float(required_limit)
    return {"active": bool(active), "sufficient": bool(active) and pol >= req, "shortfall": round(max(0.0, req - pol), 2)}
