def is_claim_window_open(days_after_expiry: int, max_claim_days: int = 14) -> bool:
    return 0 <= int(days_after_expiry) <= int(max_claim_days)
