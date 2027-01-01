def score_reply_intent(text: str) -> dict:
    low = str(text or "").lower()
    if any(k in low for k in ("unsubscribe", "stop", "remove", "not interested")):
        return {"intent": "OPT_OUT", "priority": 0}
    if any(k in low for k in ("pilot", "sample", "call", "meeting", "pricing", "demo", "quote")):
        return {"intent": "HIGH_INTENT", "priority": 3}
    if any(k in low for k in ("later", "exam", "next month", "q2", "q3")):
        return {"intent": "DEFERRED", "priority": 2}
    return {"intent": "NEUTRAL", "priority": 1}
