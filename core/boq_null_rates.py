import pandas as pd

def count_missing_rates(quotes_df: pd.DataFrame) -> int:
    if quotes_df is None or quotes_df.empty:
        return 0
    col = "unit_rate" if "unit_rate" in quotes_df.columns else "rate"
    if col not in quotes_df.columns:
        return int(len(quotes_df))
    vals = pd.to_numeric(quotes_df[col], errors="coerce")
    return int((vals.isna() | (vals <= 0)).sum())
