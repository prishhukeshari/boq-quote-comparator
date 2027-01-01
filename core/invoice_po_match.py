def check_po_balance(po_total: float, invoiced_to_date: float, new_invoice: float) -> dict:
    rem = round(float(po_total) - (float(invoiced_to_date) + float(new_invoice)), 3)
    return {"remaining_po": rem, "exceeded": rem < 0.0}
