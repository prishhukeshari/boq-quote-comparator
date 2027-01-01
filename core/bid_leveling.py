import pandas as pd

def normalize_bid_totals(quotes_df: pd.DataFrame) -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame(columns=["item_id", "supplier", "qty", "rate", "line_total"])
    df = quotes_df.copy()
    rate_col = "unit_rate" if "unit_rate" in df.columns else "rate"
    df["qty"] = pd.to_numeric(df.get("qty", 1), errors="coerce").fillna(1.0)
    df["rate"] = pd.to_numeric(df.get(rate_col, 0), errors="coerce").fillna(0.0)
    df["line_total"] = (df["qty"] * df["rate"]).round(3)
    return df[["item_id", "supplier", "qty", "rate", "line_total"]]
