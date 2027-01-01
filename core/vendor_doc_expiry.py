def summarize_doc_expiry(days_list: list[int], warn_days: int = 30) -> dict:
    vals = [int(d) for d in (days_list or [])]
    expired = sum(1 for d in vals if d < 0)
    expiring = sum(1 for d in vals if 0 <= d <= int(warn_days))
    return {"total": len(vals), "expired": expired, "expiring_soon": expiring}
