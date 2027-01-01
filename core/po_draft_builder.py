def build_po_summary(tender_id: str, supplier: str, currency: str, line_items: list[dict]) -> dict:
    total = sum(float(x.get("qty", 0)) * float(x.get("rate", 0)) for x in line_items)
    return {
        "po_ref": f"PO-{tender_id}",
        "tender_id": tender_id,
        "supplier": supplier,
        "currency": currency,
        "line_count": len(line_items),
        "total_amount": round(total, 3),
        "status": "DRAFT_FOR_APPROVAL",
    }
