def build_quote_intake_record(company: str, email: str, currency: str = "KWD", estimated_value: float = 0.0) -> dict:
    return {
        "company": str(company).strip(),
        "email": str(email).strip().lower(),
        "currency": str(currency).strip().upper(),
        "estimated_value": round(float(estimated_value), 3),
        "status": "QUOTE_REQUESTED",
    }
