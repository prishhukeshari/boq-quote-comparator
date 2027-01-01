def validate_erp_payload(payload: dict, required_keys: tuple[str, ...] = ("VENDOR", "CURRENCY", "ITEMS")) -> dict:
    missing = [k for k in required_keys if k not in (payload or {}) or payload.get(k) in (None, "", [])]
    return {"valid": len(missing) == 0, "missing_keys": missing}
