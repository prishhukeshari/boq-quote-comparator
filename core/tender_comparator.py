import pandas as pd

def build_matrix_comparison(quotes_df: pd.DataFrame) -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame()
    rate_col = "unit_rate" if "unit_rate" in quotes_df.columns else "rate"
    work = quotes_df.copy()
    work[rate_col] = pd.to_numeric(work[rate_col], errors="coerce")
    pivot = work.pivot_table(index="item_id", columns="supplier", values=rate_col, aggfunc="min")
    if pivot.empty:
        return pd.DataFrame()
    pivot["min_rate"] = pivot.min(axis=1)
    pivot["max_rate"] = pivot.max(axis=1)
    pivot["spread_pct"] = (((pivot["max_rate"] - pivot["min_rate"]) / pivot["min_rate"].replace(0, float("nan"))) * 100).round(2)
    return pivot.reset_index()
