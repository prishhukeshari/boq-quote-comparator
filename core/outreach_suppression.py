def is_suppressed_lead(email: str, suppressed_set: set[str] | list[str]) -> bool:
    norm = str(email or "").strip().lower()
    blocked = {str(x).strip().lower() for x in (suppressed_set or ())}
    return norm in blocked
