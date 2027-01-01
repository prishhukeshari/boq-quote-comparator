import pandas as pd

def detect_boq_anomalies(quotes_df: pd.DataFrame, low_ratio: float = 0.65, high_ratio: float = 1.40) -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame(columns=["item_id", "supplier", "rate", "median_rate", "flag"])
    df = quotes_df.copy()
    rate_col = "unit_rate" if "unit_rate" in df.columns else "rate"
    df["_rate"] = pd.to_numeric(df[rate_col], errors="coerce").fillna(0.0)
    medians = df.groupby("item_id")["_rate"].transform("median").replace(0, 1e-6)
    ratios = df["_rate"] / medians
    flags = []
    for r, ratio in zip(df["_rate"], ratios):
        if r <= 0:
            flags.append("MISSING_RATE")
        elif ratio < low_ratio:
            flags.append("ABNORMALLY_LOW")
        elif ratio > high_ratio:
            flags.append("PRICE_SPIKE")
        else:
            flags.append("OK")
    df["median_rate"] = medians.round(3)
    df["anomaly_flag"] = flags
    dupes = df.duplicated(subset=["item_id", "supplier"], keep="first")
    df.loc[dupes, "anomaly_flag"] = "DUPLICATE_QUOTE"
    return df[["item_id", "supplier", "_rate", "median_rate", "anomaly_flag"]].rename(columns={"_rate": "rate"})
