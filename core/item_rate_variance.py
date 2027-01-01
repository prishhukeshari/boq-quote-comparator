import pandas as pd

def compute_item_spreads(quotes_df: pd.DataFrame) -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame(columns=["item_id", "min_rate", "max_rate", "spread_abs"])
    rate_col = "unit_rate" if "unit_rate" in quotes_df.columns else "rate"
    df = quotes_df.copy()
    df[rate_col] = pd.to_numeric(df[rate_col], errors="coerce")
    grp = df.groupby("item_id", as_index=False)[rate_col].agg(min_rate="min", max_rate="max")
    grp["spread_abs"] = (grp["max_rate"] - grp["min_rate"]).round(3)
    return grp
