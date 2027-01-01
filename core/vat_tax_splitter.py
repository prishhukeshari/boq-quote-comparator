def split_vat(amount: float, vat_pct: float = 5.0, tax_inclusive: bool = False) -> dict:
    amt = float(amount)
    rate = float(vat_pct) / 100.0
    if tax_inclusive:
        net = amt / (1.0 + rate)
        vat = amt - net
        gross = amt
    else:
        net = amt
        vat = amt * rate
        gross = amt + vat
    return {"net": round(net, 3), "vat": round(vat, 3), "gross": round(gross, 3), "vat_pct": float(vat_pct)}
