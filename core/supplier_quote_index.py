import pandas as pd

def build_supplier_competitiveness(quotes_df: pd.DataFrame) -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame(columns=["supplier", "quotes_count", "avg_rate", "win_rate_pct"])
    rate_col = "unit_rate" if "unit_rate" in quotes_df.columns else "rate"
    df = quotes_df.copy()
    df[rate_col] = pd.to_numeric(df[rate_col], errors="coerce")
    min_map = df.groupby("item_id")[rate_col].transform("min")
    df["_is_l1"] = (df[rate_col] == min_map).astype(float)
    grp = df.groupby("supplier", as_index=False).agg(
        quotes_count=(rate_col, "count"),
        avg_rate=(rate_col, "mean"),
        win_rate_pct=("_is_l1", lambda x: round(float(x.mean()) * 100.0, 2)),
    )
    grp["avg_rate"] = grp["avg_rate"].round(3)
    return grp.sort_values(["win_rate_pct", "avg_rate"], ascending=[False, True]).reset_index(drop=True)
