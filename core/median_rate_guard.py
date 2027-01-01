import pandas as pd

def flag_median_deviations(quotes_df: pd.DataFrame, max_ratio: float = 1.35) -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame(columns=["item_id", "supplier", "ratio_to_median", "flagged"])
    rate_col = "unit_rate" if "unit_rate" in quotes_df.columns else "rate"
    df = quotes_df.copy()
    df[rate_col] = pd.to_numeric(df[rate_col], errors="coerce").fillna(0.0)
    med = df.groupby("item_id")[rate_col].transform("median").replace(0, float("nan"))
    df["ratio_to_median"] = (df[rate_col] / med).round(3).fillna(1.0)
    df["flagged"] = df["ratio_to_median"] > float(max_ratio)
    return df[["item_id", "supplier", "ratio_to_median", "flagged"]]
