def classify_reply_intent(text: str) -> str:
    low = str(text or "").lower()
    if any(k in low for k in ("price", "quote", "demo", "call", "meeting", "boq")):
        return "HOT_LEAD"
    if any(k in low for k in ("later", "exam", "next month", "q2")):
        return "NURTURE"
    if any(k in low for k in ("unsubscribe", "not interested", "remove")):
        return "OPT_OUT"
    return "NEUTRAL"
