def rank_tender_priority(value_usd: float, days_left: int) -> str:
    val = float(value_usd)
    days = int(days_left)
    if days <= 5 and val >= 100000:
        return "P0_CRITICAL"
    if val >= 250000 or days <= 10:
        return "P1_HIGH"
    return "P2_NORMAL"
