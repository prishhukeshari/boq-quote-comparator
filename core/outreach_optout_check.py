def has_optout_token(body: str) -> bool:
    low = str(body or "").lower()
    return any(tok in low for tok in ("unsubscribe", "opt out", "opt-out", "stop emails"))
