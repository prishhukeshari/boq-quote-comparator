import pandas as pd

def flag_mad_outliers(quotes_df: pd.DataFrame, threshold: float = 2.5) -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame(columns=["item_id", "supplier", "mad_score", "outlier"])
    rate_col = "unit_rate" if "unit_rate" in quotes_df.columns else "rate"
    df = quotes_df.copy()
    vals = pd.to_numeric(df[rate_col], errors="coerce").fillna(0.0)
    med = vals.median()
    mad = (vals - med).abs().median()
    if mad == 0:
        df["mad_score"] = 0.0
    else:
        df["mad_score"] = ((vals - med).abs() / mad).round(3)
    df["outlier"] = df["mad_score"] > float(threshold)
    return df[["item_id", "supplier", "mad_score", "outlier"]]
