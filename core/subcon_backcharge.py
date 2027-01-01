def calc_backcharge_deduction(gross_invoice: float, backcharge: float) -> dict:
    gross = float(gross_invoice)
    ded = max(0.0, min(gross, float(backcharge)))
    return {"gross": round(gross, 3), "deduction": round(ded, 3), "net_payable": round(gross - ded, 3)}
