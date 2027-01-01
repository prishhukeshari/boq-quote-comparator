def compute_sla_score(on_time_pct: float, defect_free_pct: float, doc_ready_pct: float) -> float:
    val = 0.45 * float(on_time_pct) + 0.35 * float(defect_free_pct) + 0.20 * float(doc_ready_pct)
    return round(max(0.0, min(100.0, val)), 2)
