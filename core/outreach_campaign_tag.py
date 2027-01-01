def build_campaign_tag(market: str = "KW", vertical: str = "BOQ", phase_max: int = 6785) -> str:
    return f"{str(market).upper()}_{str(vertical).upper()}_P{int(phase_max)}"
