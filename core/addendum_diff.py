import pandas as pd

def diff_boq_versions(old_df: pd.DataFrame, new_df: pd.DataFrame, key_col: str = "item_code") -> pd.DataFrame:
    if old_df is None or new_df is None or old_df.empty or new_df.empty:
        return pd.DataFrame(columns=[key_col, "old_qty", "new_qty", "qty_delta"])
    m = old_df[[key_col, "qty"]].merge(new_df[[key_col, "qty"]], on=key_col, suffixes=("_old", "_new"))
    m["old_qty"] = pd.to_numeric(m["qty_old"], errors="coerce").fillna(0.0)
    m["new_qty"] = pd.to_numeric(m["qty_new"], errors="coerce").fillna(0.0)
    m["qty_delta"] = (m["new_qty"] - m["old_qty"]).round(3)
    return m[[key_col, "old_qty", "new_qty", "qty_delta"]]
