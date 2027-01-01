import pandas as pd

def compute_item_spread_abs(quotes_df: pd.DataFrame) -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame(columns=["item_id", "spread_abs"])
    rate_col = "unit_rate" if "unit_rate" in quotes_df.columns else "rate"
    df = quotes_df.copy()
    df[rate_col] = pd.to_numeric(df[rate_col], errors="coerce")
    grp = df.groupby("item_id", as_index=False)[rate_col].agg(["min", "max"]).reset_index()
    grp["spread_abs"] = (grp["max"] - grp["min"]).round(3)
    return grp[["item_id", "spread_abs"]]
