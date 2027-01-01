import pandas as pd

def to_oracle_fusion_payload(tender_id: str, supplier: str, currency: str, items_df: pd.DataFrame) -> dict:
    lines = []
    if items_df is not None and not items_df.empty:
        for i, r in items_df.reset_index(drop=True).iterrows():
            lines.append({
                "LineNumber": i + 1,
                "Description": str(r.get("description", r.get("item_id", "ITEM"))),
                "Quantity": float(r.get("qty", 1) or 1),
                "UOMCode": str(r.get("unit", "EA")).upper(),
                "Price": float(r.get("unit_rate", r.get("rate", 0)) or 0),
            })
    return {"OrderNumber": f"PO-{tender_id}", "Supplier": supplier, "CurrencyCode": currency, "lines": lines}
