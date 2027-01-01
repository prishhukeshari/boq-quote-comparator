def check_warranty_sla(offered_months: int, required_months: int = 24) -> dict:
    off = int(offered_months)
    req = int(required_months)
    return {"offered_months": off, "required_months": req, "compliant": off >= req, "gap_months": off - req}
