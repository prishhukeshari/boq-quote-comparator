import pandas as pd

def diff_supplier_quotes(prev_df: pd.DataFrame, curr_df: pd.DataFrame) -> pd.DataFrame:
    if prev_df is None or curr_df is None or prev_df.empty or curr_df.empty:
        return pd.DataFrame(columns=["item_id", "supplier", "old_rate", "new_rate", "delta_pct"])
    r_prev = "unit_rate" if "unit_rate" in prev_df.columns else "rate"
    r_curr = "unit_rate" if "unit_rate" in curr_df.columns else "rate"
    m = prev_df[["item_id", "supplier", r_prev]].merge(
        curr_df[["item_id", "supplier", r_curr]], on=["item_id", "supplier"], suffixes=("_old", "_new")
    )
    old_s = pd.to_numeric(m[f"{r_prev}_old"], errors="coerce").fillna(0.0)
    new_s = pd.to_numeric(m[f"{r_curr}_new"], errors="coerce").fillna(0.0)
    m["old_rate"] = old_s; m["new_rate"] = new_s
    m["delta_pct"] = (((new_s - old_s) / old_s.replace(0, float("nan"))) * 100).round(2)
    return m[["item_id", "supplier", "old_rate", "new_rate", "delta_pct"]]
