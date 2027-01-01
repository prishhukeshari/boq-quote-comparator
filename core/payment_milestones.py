def build_milestone_split(advance_pct: float = 20.0, delivery_pct: float = 60.0, retention_pct: float = 20.0) -> dict:
    total = round(float(advance_pct) + float(delivery_pct) + float(retention_pct), 2)
    return {"advance_pct": advance_pct, "delivery_pct": delivery_pct, "retention_pct": retention_pct, "balanced": total == 100.0}
