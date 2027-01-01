def has_required_esg_certs(certs: list[str] | set[str], required: tuple[str, ...] = ("ISO14001", "ISO45001")) -> dict:
    have = {str(c).strip().upper() for c in (certs or ())}
    need = [str(r).strip().upper() for r in required]
    missing = [r for r in need if r not in have]
    return {"compliant": len(missing) == 0, "missing": missing}
