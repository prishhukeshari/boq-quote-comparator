def classify_supplier_sla(delivery_weeks: float, warranty_months: float) -> str:
    d = float(delivery_weeks)
    w = float(warranty_months)
    if d <= 3 and w >= 24:
        return "PLATINUM"
    if d <= 6 and w >= 12:
        return "GOLD"
    return "STANDARD"
