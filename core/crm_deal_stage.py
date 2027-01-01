VALID_STAGES = ("NEW", "CONTACTED", "REPLIED", "PILOT", "WON", "LOST")

def map_deal_stage(raw_stage: str) -> str:
    s = str(raw_stage or "").strip().upper()
    return s if s in VALID_STAGES else "NEW"
