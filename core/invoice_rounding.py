from decimal import Decimal, ROUND_HALF_UP

CURRENCY_DECIMALS = {"KWD": "0.001", "OMR": "0.001", "BHD": "0.001", "USD": "0.01", "SAR": "0.01", "AED": "0.01"}

def round_currency_amount(amount: float, currency: str = "KWD") -> float:
    quantum = Decimal(CURRENCY_DECIMALS.get(str(currency or "KWD").upper(), "0.01"))
    val = Decimal(str(amount or 0)).quantize(quantum, rounding=ROUND_HALF_UP)
    return float(val)
