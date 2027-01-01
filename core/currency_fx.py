DEFAULT_TO_USD = {"USD": 1.0, "KWD": 3.25, "BHD": 2.65, "OMR": 2.60, "SAR": 0.266, "AED": 0.272, "EUR": 1.08}

def convert_currency(amount: float, from_ccy: str, to_ccy: str, rates_to_usd: dict | None = None) -> float:
    fx = rates_to_usd or DEFAULT_TO_USD
    f_src = fx.get(str(from_ccy).upper(), 1.0)
    f_dst = fx.get(str(to_ccy).upper(), 1.0)
    return round((float(amount) * f_src) / max(f_dst, 1e-9), 4)
