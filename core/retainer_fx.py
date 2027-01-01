from core.currency_fx import convert_currency

def convert_retainer_quote(amount_usd: float, target_currency: str = "KWD") -> dict:
    converted = convert_currency(amount_usd, "USD", target_currency)
    return {"amount_usd": round(float(amount_usd), 2), "currency": str(target_currency).upper(), "converted_amount": round(float(converted), 3)}
