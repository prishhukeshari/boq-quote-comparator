def count_blocked_suppliers(suppliers: list[str], blocked: set[str] | list[str]) -> int:
    denied = {str(x).strip().lower() for x in (blocked or ())}
    return sum(1 for s in (suppliers or []) if str(s).strip().lower() in denied)
