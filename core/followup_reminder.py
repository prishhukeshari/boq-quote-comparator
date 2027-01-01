def format_followup_task(company: str, email: str, stage: str, day_offset: int = 4) -> dict:
    return {
        "company": str(company).strip(),
        "email": str(email).strip().lower(),
        "stage": str(stage).strip(),
        "due_in_days": max(1, int(day_offset)),
        "action": "SEND_FOLLOWUP_1" if stage == "Sent_1" else "SEND_FOLLOWUP_2",
    }
