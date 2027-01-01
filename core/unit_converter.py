UNIT_FACTORS = {
    ("M", "CM"): 100.0,
    ("CM", "M"): 0.01,
    ("TON", "KG"): 1000.0,
    ("KG", "TON"): 0.001,
    ("KM", "M"): 1000.0,
    ("M", "KM"): 0.001,
}

def convert_qty(qty: float, from_unit: str, to_unit: str) -> float:
    u1 = str(from_unit or "").strip().upper()
    u2 = str(to_unit or "").strip().upper()
    if u1 == u2:
        return round(float(qty), 4)
    factor = UNIT_FACTORS.get((u1, u2))
    if factor is None:
        raise ValueError(f"Unsupported unit conversion: {u1} -> {u2}")
    return round(float(qty) * factor, 4)
