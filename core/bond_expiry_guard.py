def check_bond_validity(days_remaining: int, min_buffer_days: int = 30) -> dict:
    rem = int(days_remaining)
    buf = int(min_buffer_days)
    status = "EXPIRED" if rem <= 0 else ("RENEW_SOON" if rem <= buf else "VALID")
    return {"days_remaining": rem, "min_buffer_days": buf, "status": status}
