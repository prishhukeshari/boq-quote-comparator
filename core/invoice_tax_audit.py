def verify_invoice_tax(net_amount: float, tax_amount: float, expected_rate_pct: float = 0.0, tol: float = 0.05) -> dict:
    net = float(net_amount)
    expected_tax = net * (float(expected_rate_pct) / 100.0)
    delta = round(float(tax_amount) - expected_tax, 3)
    return {"expected_tax": round(expected_tax, 3), "delta": delta, "valid": abs(delta) <= float(tol)}
