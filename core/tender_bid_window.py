def validate_bid_window(days_open: int, min_days: int = 7) -> bool:
    return int(days_open) >= int(min_days)
