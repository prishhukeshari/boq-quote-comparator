import pandas as pd

def compute_qty_variance_pct(boq_df: pd.DataFrame) -> pd.DataFrame:
    if boq_df is None or boq_df.empty:
        return pd.DataFrame(columns=["item_code", "var_pct"])
    out = boq_df.copy()
    base = pd.to_numeric(out.get("base_qty", 0), errors="coerce").fillna(0.0)
    rev = pd.to_numeric(out.get("revised_qty", base), errors="coerce").fillna(0.0)
    out["var_pct"] = (((rev - base) / base.replace(0, float("nan"))) * 100).round(2).fillna(0.0)
    key = "item_code" if "item_code" in out.columns else out.columns[0]
    return out[[key, "var_pct"]].rename(columns={key: "item_code"})
