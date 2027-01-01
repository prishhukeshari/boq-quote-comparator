from core.reply_classifier import classify_reply_text

def route_reply_to_stage(reply_text: str) -> str:
    tag = classify_reply_text(reply_text)
    if tag == "OPT_OUT":
        return "Suppressed"
    if tag == "HOT_LEAD":
        return "Replied_Hot"
    return "FollowUp_Queued"
