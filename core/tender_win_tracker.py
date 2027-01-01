def summarize_win_ratio(awarded: int, submitted: int) -> dict:
    sub = max(0, int(submitted))
    won = max(0, min(sub, int(awarded)))
    return {"awarded": won, "submitted": sub, "win_rate_pct": round((won / sub) * 100.0, 2) if sub else 0.0}
