def plan_sequence_slots(total_pending: int, daily_cap: int = 7, spacing_minutes: int = 3) -> dict:
    n = max(0, int(total_pending))
    cap = max(1, int(daily_cap))
    batch = min(n, cap)
    est_minutes = max(0, (batch - 1) * int(spacing_minutes))
    return {"batch_size": batch, "spacing_minutes": int(spacing_minutes), "est_window_minutes": est_minutes}
