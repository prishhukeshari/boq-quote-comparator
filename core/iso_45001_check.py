def check_iso_45001(certs: list[str] | set[str]) -> bool:
    norm = {str(c).replace("-", "").strip().upper() for c in (certs or ())}
    return "ISO45001" in norm
