import pandas as pd

def flag_iqr_outliers(quotes_df: pd.DataFrame, multiplier: float = 1.5) -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame(columns=["item_id", "supplier", "iqr_outlier"])
    rate_col = "unit_rate" if "unit_rate" in quotes_df.columns else "rate"
    df = quotes_df.copy()
    vals = pd.to_numeric(df[rate_col], errors="coerce").fillna(0.0)
    q1, q3 = vals.quantile(0.25), vals.quantile(0.75)
    iqr = q3 - q1
    hi = q3 + float(multiplier) * iqr
    lo = q1 - float(multiplier) * iqr
    df["iqr_outlier"] = (vals < lo) | (vals > hi)
    return df[["item_id", "supplier", "iqr_outlier"]]
