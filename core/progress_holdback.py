def compute_holdback(gross_claim: float, retention_pct: float = 10.0) -> dict:
    gross = float(gross_claim)
    hold = round(gross * (float(retention_pct) / 100.0), 3)
    return {"gross": gross, "holdback": hold, "net_payable": round(gross - hold, 3)}
