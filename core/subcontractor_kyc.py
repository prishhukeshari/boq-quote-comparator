def validate_subcontractor_doc(has_cr: bool, has_tax_cert: bool, has_insurance: bool) -> dict:
    missing = []
    if not has_cr: missing.append("CR")
    if not has_tax_cert: missing.append("TAX_CERT")
    if not has_insurance: missing.append("INSURANCE")
    return {"approved": len(missing) == 0, "missing": missing}
