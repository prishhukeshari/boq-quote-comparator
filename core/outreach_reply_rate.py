def compute_reply_rate_pct(replies: int, sent: int) -> float:
    if int(sent) <= 0:
        return 0.0
    return round((int(replies) / int(sent)) * 100.0, 2)
