def check_mobilization_ready(advance_paid: bool, site_access: bool, drawings_approved: bool) -> dict:
    missing = []
    if not advance_paid: missing.append("ADVANCE_PAYMENT")
    if not site_access: missing.append("SITE_ACCESS")
    if not drawings_approved: missing.append("APPROVED_DRAWINGS")
    return {"ready": len(missing) == 0, "missing": missing}
