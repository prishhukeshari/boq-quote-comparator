def normalize_currency_code(code: str, default: str = "KWD") -> str:
    cleaned = str(code or "").strip().upper()
    return cleaned if len(cleaned) == 3 and cleaned.isalpha() else default
