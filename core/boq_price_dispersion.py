import pandas as pd

def compute_cv_by_item(quotes_df: pd.DataFrame) -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame(columns=["item_id", "cv_pct"])
    rate_col = "unit_rate" if "unit_rate" in quotes_df.columns else "rate"
    df = quotes_df.copy()
    df[rate_col] = pd.to_numeric(df[rate_col], errors="coerce")
    grp = df.groupby("item_id", as_index=False)[rate_col].agg(["mean", "std"]).reset_index()
    grp["cv_pct"] = ((grp["std"].fillna(0.0) / grp["mean"].replace(0, float("nan"))) * 100).round(2).fillna(0.0)
    return grp[["item_id", "cv_pct"]]
