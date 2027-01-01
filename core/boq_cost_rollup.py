import pandas as pd

def rollup_by_category(boq_df: pd.DataFrame) -> pd.DataFrame:
    if boq_df is None or boq_df.empty:
        return pd.DataFrame(columns=["category", "total_cost"])
    cat_col = "category" if "category" in boq_df.columns else ("discipline" if "discipline" in boq_df.columns else None)
    qty = pd.to_numeric(boq_df.get("qty", 0), errors="coerce").fillna(0.0)
    rate = pd.to_numeric(boq_df.get("unit_rate", boq_df.get("rate", 0)), errors="coerce").fillna(0.0)
    df = boq_df.copy()
    df["_cat"] = df[cat_col].fillna("GENERAL").astype(str) if cat_col else "GENERAL"
    df["_cost"] = qty * rate
    out = df.groupby("_cat", as_index=False)["_cost"].sum().rename(columns={"_cat": "category", "_cost": "total_cost"})
    out["total_cost"] = out["total_cost"].round(3)
    return out
