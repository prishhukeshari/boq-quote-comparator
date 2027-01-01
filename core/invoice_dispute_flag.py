def flag_invoice_dispute(has_mismatch: bool, has_missing_po: bool, is_duplicate: bool) -> dict:
    reasons = []
    if has_mismatch: reasons.append("RATE_MISMATCH")
    if has_missing_po: reasons.append("MISSING_PO")
    if is_duplicate: reasons.append("DUPLICATE_INV")
    return {"hold_payment": len(reasons) > 0, "reasons": reasons}
