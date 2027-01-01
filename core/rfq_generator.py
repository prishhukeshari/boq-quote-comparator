def build_clarification_rfq(supplier: str, tender_id: str, flagged_items: list[dict], sender_name: str = "Priyansh") -> str:
    lines = [f"- {it.get('item_id', 'ITEM')}: {it.get('flag', 'REVIEW')} (quoted {it.get('rate', 'N/A')})"] if flagged_items else []
    bullets = "\n".join(
        f"- {it.get('item_id', 'ITEM')}: {it.get('flag', 'REVIEW')} (quoted {it.get('rate', 'N/A')})"
        for it in flagged_items
    ) or "- Confirm unit rate breakdown, freight, validity, and spec compliance."
    return (
        f"Subject: Clarification & Commercial Review ? {tender_id} ({supplier})\n\n"
        f"Hi {supplier} Bid Desk,\n\n"
        f"During our technical and commercial evaluation for {tender_id}, please clarify:\n"
        f"{bullets}\n\n"
        f"Kindly confirm revised unit pricing, payment terms, and delivery lead time.\n\n"
        f"Best regards,\n{sender_name}"
    )
