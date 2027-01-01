def is_quote_valid(age_days: int, validity_days: int = 30) -> dict:
    age = int(age_days)
    val = int(validity_days)
    return {"age_days": age, "validity_days": val, "expired": age > val}
