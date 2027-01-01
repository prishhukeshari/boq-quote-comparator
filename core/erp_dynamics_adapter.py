import pandas as pd

def to_dynamics_po_payload(tender_id: str, supplier: str, currency: str, items_df: pd.DataFrame) -> dict:
    lines = []
    if items_df is not None and not items_df.empty:
        for i, r in items_df.reset_index(drop=True).iterrows():
            lines.append({
                "lineObjectNumber": str(r.get("item_code", f"L{i+1}")),
                "description": str(r.get("description", r.get("item_id", "ITEM"))),
                "quantity": float(r.get("qty", 1) or 1),
                "unitCost": float(r.get("unit_rate", r.get("rate", 0)) or 0),
            })
    return {"externalDocumentNumber": tender_id, "vendorName": supplier, "currencyCode": currency, "purchaseOrderLines": lines}
