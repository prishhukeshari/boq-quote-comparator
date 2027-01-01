import pandas as pd

def top_supplier_per_item(quotes_df: pd.DataFrame) -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame(columns=["item_id", "supplier", "unit_rate"])
    col = "unit_rate" if "unit_rate" in quotes_df.columns else "rate"
    df = quotes_df.copy()
    df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.sort_values(col, ascending=True).groupby("item_id", as_index=False).first()
    return df[["item_id", "supplier", col]].rename(columns={col: "unit_rate"})
