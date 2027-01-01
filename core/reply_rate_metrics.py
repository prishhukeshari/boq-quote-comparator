def compute_reply_rate(sent: int, replies: int, hot_replies: int = 0) -> dict:
    s = max(0, int(sent))
    r = max(0, min(s, int(replies)))
    h = max(0, min(r, int(hot_replies)))
    return {
        "sent": s,
        "replies": r,
        "reply_rate_pct": round((r / s) * 100.0, 2) if s else 0.0,
        "hot_rate_pct": round((h / s) * 100.0, 2) if s else 0.0,
    }
