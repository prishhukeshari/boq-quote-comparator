PEG_RATES = {"KWD": 3.25, "BHD": 2.65, "OMR": 2.60, "SAR": 0.266, "AED": 0.272, "QAR": 0.274}

def check_peg_deviation(currency: str, observed_usd: float, tol_pct: float = 2.0) -> dict:
    ccy = str(currency or "").upper()
    ref = PEG_RATES.get(ccy)
    if not ref:
        return {"supported": False, "within_tol": True, "diff_pct": 0.0}
    diff = round(((float(observed_usd) - ref) / ref) * 100.0, 2)
    return {"supported": True, "ref_usd": ref, "diff_pct": diff, "within_tol": abs(diff) <= float(tol_pct)}
