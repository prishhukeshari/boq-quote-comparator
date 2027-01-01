import pandas as pd

def compute_rate_drift(prev_df: pd.DataFrame, curr_df: pd.DataFrame) -> pd.DataFrame:
    if prev_df is None or curr_df is None or prev_df.empty or curr_df.empty:
        return pd.DataFrame(columns=["item_code", "prev_rate", "curr_rate", "drift_pct"])
    m = prev_df[["item_code", "unit_rate"]].merge(curr_df[["item_code", "unit_rate"]], on="item_code", suffixes=("_prev", "_curr"))
    p = pd.to_numeric(m["unit_rate_prev"], errors="coerce").fillna(0.0)
    c = pd.to_numeric(m["unit_rate_curr"], errors="coerce").fillna(0.0)
    m["prev_rate"] = p
    m["curr_rate"] = c
    m["drift_pct"] = (((c - p) / p.replace(0, float("nan"))) * 100).round(2)
    return m[["item_code", "prev_rate", "curr_rate", "drift_pct"]]
