def is_blacklisted_vendor(vendor_name: str, blocked: set[str] | list[str]) -> bool:
    target = str(vendor_name or "").strip().lower()
    denied = {str(v).strip().lower() for v in (blocked or ())}
    return target in denied
