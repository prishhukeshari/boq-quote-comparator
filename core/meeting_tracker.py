def build_meeting_slot(company: str, contact_email: str, timezone_label: str = "Asia/Kuwait", sender: str = "Priyansh") -> dict:
    return {
        "company": str(company).strip(),
        "email": str(contact_email).strip().lower(),
        "timezone": timezone_label,
        "organizer": sender,
        "status": "PROPOSED",
    }
