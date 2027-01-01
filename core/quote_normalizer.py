import re
import pandas as pd

COLUMN_ALIASES = {
    "item_code": ["code", "sku", "boq_code", "item_no", "item_id"],
    "description": ["desc", "item_description", "item", "material", "scope"],
    "unit": ["uom", "units", "measure"],
    "qty": ["quantity", "qnty", "qty_req"],
    "unit_rate": ["rate", "price", "unit_price", "quoted_rate"],
    "supplier": ["vendor", "supplier_name", "bidder", "contractor"],
}

def _clean_col(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", str(name).strip().lower()).strip("_")

def normalize_quote_columns(df: pd.DataFrame) -> pd.DataFrame:
    if df is None or df.empty:
        return pd.DataFrame()
    cleaned = {_clean_col(c): c for c in df.columns}
    rename_map = {}
    for target, aliases in COLUMN_ALIASES.items():
        for alias in [target] + aliases:
            if alias in cleaned:
                rename_map[cleaned[alias]] = target
                break
    out = df.rename(columns=rename_map).copy()
    for col in ("qty", "unit_rate"):
        if col in out.columns:
            out[col] = pd.to_numeric(out[col], errors="coerce")
    return out
