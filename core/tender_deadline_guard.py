def is_tender_open(days_until_close: int) -> bool:
    return int(days_until_close) >= 0
