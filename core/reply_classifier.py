POSITIVE_TOKENS = ("interested", "call", "meeting", "pilot", "sample", "quote", "yes", "share")
NEGATIVE_TOKENS = ("unsubscribe", "not interested", "remove", "stop", "no budget")

def classify_reply_text(text: str) -> str:
    low = str(text or "").lower()
    if any(t in low for t in NEGATIVE_TOKENS):
        return "OPT_OUT"
    if any(t in low for t in POSITIVE_TOKENS):
        return "HOT_LEAD"
    return "NEUTRAL_FOLLOWUP"
