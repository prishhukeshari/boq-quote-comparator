def calculate_ld_penalty(contract_value: float, delay_weeks: int, weekly_pct: float = 0.5, cap_pct: float = 10.0) -> dict:
    pct = min(float(cap_pct), max(0.0, int(delay_weeks)) * float(weekly_pct))
    amount = round(float(contract_value) * (pct / 100.0), 3)
    return {"applied_pct": round(pct, 2), "penalty_amount": amount}
