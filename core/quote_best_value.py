import pandas as pd

def pick_lowest_bidder(quotes_df: pd.DataFrame, item_id: str) -> str | None:
    if quotes_df is None or quotes_df.empty:
        return None
    rate_col = "unit_rate" if "unit_rate" in quotes_df.columns else "rate"
    sub = quotes_df[quotes_df["item_id"].astype(str).str.strip() == str(item_id).strip()].copy()
    if sub.empty:
        return None
    sub[rate_col] = pd.to_numeric(sub[rate_col], errors="coerce")
    sub = sub.dropna(subset=[rate_col]).sort_values(rate_col, ascending=True)
    return str(sub.iloc[0]["supplier"]) if not sub.empty else None
