def evaluate_bounce_rate(sent: int, bounced: int, max_pct: float = 5.0) -> dict:
    s = max(0, int(sent))
    b = max(0, int(bounced))
    pct = round((b / s) * 100.0, 2) if s else 0.0
    return {"sent": s, "bounced": b, "bounce_pct": pct, "pause_campaign": pct > float(max_pct)}
