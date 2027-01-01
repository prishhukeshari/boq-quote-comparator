def evaluate_warranty_months(offered_months: int, required_months: int = 12) -> dict:
    off = int(offered_months)
    req = int(required_months)
    return {"offered": off, "required": req, "compliant": off >= req, "surplus_months": off - req}
