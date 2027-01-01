def evaluate_dlp_status(months_elapsed: int, dlp_months: int = 12, open_items: int = 0) -> dict:
    rem = max(0, int(dlp_months) - int(months_elapsed))
    closed = rem == 0 and int(open_items) == 0
    return {"remaining_months": rem, "open_items": int(open_items), "closed": closed}
