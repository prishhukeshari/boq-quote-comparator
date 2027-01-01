def score_local_content(icv_pct: float, target_pct: float = 35.0) -> dict:
    val = float(icv_pct)
    tgt = float(target_pct)
    return {"icv_pct": val, "target_pct": tgt, "meets_target": val >= tgt, "gap_pct": round(val - tgt, 2)}
