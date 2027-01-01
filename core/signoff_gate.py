def check_approval_matrix(amount_usd: float, has_qs_signoff: bool, has_finance_signoff: bool, has_director_signoff: bool) -> dict:
    amt = float(amount_usd)
    required = ["QS"]
    if amt >= 50000: required.append("FINANCE")
    if amt >= 250000: required.append("DIRECTOR")
    missing = []
    if "QS" in required and not has_qs_signoff: missing.append("QS")
    if "FINANCE" in required and not has_finance_signoff: missing.append("FINANCE")
    if "DIRECTOR" in required and not has_director_signoff: missing.append("DIRECTOR")
    return {"required": required, "missing": missing, "approved": len(missing) == 0}
