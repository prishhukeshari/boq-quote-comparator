def has_jsrs_active(certs: list[str] | set[str], required: str = "JSRS") -> bool:
    norm = {str(c).strip().upper() for c in (certs or ())}
    return str(required).strip().upper() in norm
