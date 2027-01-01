import pandas as pd

def to_sap_po_payload(tender_id: str, supplier: str, currency: str, items_df: pd.DataFrame) -> dict:
    lines = []
    if items_df is not None and not items_df.empty:
        for i, r in items_df.reset_index(drop=True).iterrows():
            lines.append({
                "EBELP": (i + 1) * 10,
                "TXZ01": str(r.get("description", r.get("item_id", "ITEM")))[:40],
                "MENGE": float(r.get("qty", 1) or 1),
                "MEINS": str(r.get("unit", "EA")).upper(),
                "NETPR": float(r.get("unit_rate", r.get("rate", 0)) or 0),
            })
    return {"DOC_TYPE": "NB", "REF_DOC": tender_id, "VENDOR": supplier, "CURRENCY": currency, "ITEMS": lines}
