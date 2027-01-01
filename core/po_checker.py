def validate_po_terms(amount: float, currency: str, payment_days: int, min_days: int = 30) -> dict:
    issues = []
    if float(amount) <= 0: issues.append("INVALID_AMOUNT")
    if not str(currency or "").strip(): issues.append("MISSING_CURRENCY")
    if int(payment_days) < int(min_days): issues.append("SHORT_PAYMENT_TERMS")
    return {"ok": len(issues) == 0, "issues": issues}
