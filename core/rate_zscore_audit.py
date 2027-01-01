import pandas as pd

def flag_zscore_outliers(quotes_df: pd.DataFrame, threshold: float = 1.5) -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame(columns=["item_id", "supplier", "zscore", "outlier"])
    rate_col = "unit_rate" if "unit_rate" in quotes_df.columns else "rate"
    df = quotes_df.copy()
    vals = pd.to_numeric(df[rate_col], errors="coerce").fillna(0.0)
    mean = vals.mean()
    std = vals.std(ddof=0)
    if std == 0:
        df["zscore"] = 0.0
    else:
        df["zscore"] = ((vals - mean) / std).round(3)
    df["outlier"] = df["zscore"].abs() > float(threshold)
    return df[["item_id", "supplier", "zscore", "outlier"]]
