def classify_icv_tier(icv_pct: float) -> str:
    v = float(icv_pct)
    if v >= 50.0: return "ICV_LEADER"
    if v >= 35.0: return "ICV_COMPLIANT"
    return "ICV_GAP"
