def normalize_invoice_status(status: str) -> str:
    s = str(status or "").strip().upper()
    if s in {"PAID", "SETTLED", "CLEARED"}: return "PAID"
    if s in {"OVERDUE", "LATE"}: return "OVERDUE"
    if s in {"DISPUTED", "HOLD"}: return "DISPUTED"
    return "OPEN"
