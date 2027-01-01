def gulf_open_hour(country: str = "KW") -> int:
    code = str(country or "KW").strip().upper()
    mapping = {"KW": 9, "OM": 9, "BH": 9, "SA": 9, "AE": 9, "QA": 9}
    return mapping.get(code, 9)
