SUPPORTED_GCC_CCY = {"KWD", "OMR", "BHD", "SAR", "AED", "QAR", "USD", "EUR", "GBP"}

def is_supported_currency(code: str) -> bool:
    return str(code or "").strip().upper() in SUPPORTED_GCC_CCY
