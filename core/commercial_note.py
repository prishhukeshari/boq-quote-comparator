def build_negotiation_note(supplier: str, gap_pct: float, target_discount_pct: float = 5.0) -> str:
    return (
        f"{supplier}: currently {round(float(gap_pct), 2)}% vs benchmark. "
        f"Request {round(float(target_discount_pct), 1)}% volume rebate or extended 60-day payment terms."
    )
