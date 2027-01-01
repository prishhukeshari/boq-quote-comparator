def summarize_rfq_sla(total_rfqs: int, on_time: int) -> dict:
    t = max(0, int(total_rfqs))
    o = max(0, min(t, int(on_time)))
    pct = round((o / t) * 100.0, 2) if t else 100.0
    return {"total_rfqs": t, "on_time": o, "sla_pct": pct}
