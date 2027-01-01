def check_iso_9001(certs: list[str] | set[str], required_code: str = "ISO9001") -> bool:
    norm = {str(c).replace("-", "").strip().upper() for c in (certs or ())}
    target = str(required_code).replace("-", "").strip().upper()
    return target in norm
