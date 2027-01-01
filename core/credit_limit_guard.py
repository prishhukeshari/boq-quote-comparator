def check_supplier_credit(exposure: float, credit_limit: float) -> dict:
    exp = float(exposure)
    lim = max(0.0, float(credit_limit))
    util = round((exp / lim) * 100.0, 2) if lim > 0 else 999.0
    return {"exposure": exp, "credit_limit": lim, "utilization_pct": util, "over_limit": exp > lim}
