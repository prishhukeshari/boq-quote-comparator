import pandas as pd

def rate_fill_ratio(quotes_df: pd.DataFrame) -> float:
    if quotes_df is None or quotes_df.empty:
        return 0.0
    col = "unit_rate" if "unit_rate" in quotes_df.columns else "rate"
    if col not in quotes_df.columns:
        return 0.0
    vals = pd.to_numeric(quotes_df[col], errors="coerce")
    valid = int((vals.notna() & (vals > 0)).sum())
    return round((valid / len(vals)) * 100.0, 2)
