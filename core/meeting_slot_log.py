def format_meeting_confirmation(company: str, slot_iso: str, tz: str = "Asia/Kuwait", sender: str = "Priyansh") -> dict:
    return {
        "company": str(company).strip(),
        "slot_iso": str(slot_iso).strip(),
        "timezone": str(tz).strip(),
        "sender": sender,
        "status": "CONFIRMED",
    }
