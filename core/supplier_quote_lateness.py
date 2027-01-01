def flag_late_submissions(submitted_days: int, deadline_days: int = 14) -> dict:
    sub = int(submitted_days)
    dl = int(deadline_days)
    return {"submitted_days": sub, "deadline_days": dl, "is_late": sub > dl, "days_late": max(0, sub - dl)}
