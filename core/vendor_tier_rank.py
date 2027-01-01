def rank_vendor_tier(score: float) -> str:
    s = float(score)
    if s >= 90: return "TIER_1"
    if s >= 75: return "TIER_2"
    return "TIER_3"
