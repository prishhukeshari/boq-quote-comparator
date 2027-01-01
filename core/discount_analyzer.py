import pandas as pd

def summarize_discounts(offers_df: pd.DataFrame) -> pd.DataFrame:
    if offers_df is None or offers_df.empty:
        return pd.DataFrame(columns=["supplier", "base_price", "discount_pct", "discount_value"])
    df = offers_df.copy()
    df["base_price"] = pd.to_numeric(df.get("base_price", 0), errors="coerce").fillna(0.0)
    df["discount_pct"] = pd.to_numeric(df.get("discount_pct", 0), errors="coerce").fillna(0.0).clip(0, 90)
    df["discount_value"] = (df["base_price"] * df["discount_pct"] / 100.0).round(2)
    return df[["supplier", "base_price", "discount_pct", "discount_value"]]
