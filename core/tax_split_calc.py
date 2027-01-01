def split_tax_inclusive(gross_amount: float, tax_rate_pct: float = 0.0) -> dict:
    gross = float(gross_amount)
    rate = max(0.0, float(tax_rate_pct))
    net = round(gross / (1.0 + rate / 100.0), 3) if rate > 0 else round(gross, 3)
    tax = round(gross - net, 3)
    return {"net_amount": net, "tax_amount": tax, "gross_amount": round(gross, 3)}
