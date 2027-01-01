def filter_vendors_by_tier(vendors: list[dict], min_score: float = 75.0) -> list[str]:
    thr = float(min_score)
    return [str(v.get("name", "")).strip() for v in (vendors or []) if float(v.get("score", 0.0)) >= thr]
