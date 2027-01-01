import pandas as pd

def recommend_split_award(quotes_df: pd.DataFrame, max_suppliers: int = 2) -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame(columns=["item_id", "supplier", "unit_rate"])
    rate_col = "unit_rate" if "unit_rate" in quotes_df.columns else "rate"
    df = quotes_df.copy()
    df[rate_col] = pd.to_numeric(df[rate_col], errors="coerce").fillna(float("inf"))
    allowed = (
        df.groupby("supplier")[rate_col]
        .mean()
        .nsmallest(max(1, int(max_suppliers)))
        .index
    )
    sub = df[df["supplier"].isin(allowed)].copy()
    sub = sub.sort_values(["item_id", rate_col]).groupby("item_id", as_index=False).first()
    return sub[["item_id", "supplier", rate_col]].rename(columns={rate_col: "unit_rate"})
