import pandas as pd

def detect_iqr_outliers(quotes_df: pd.DataFrame, rate_col: str = "unit_rate") -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame()
    col = rate_col if rate_col in quotes_df.columns else "rate"
    df = quotes_df.copy()
    s = pd.to_numeric(df[col], errors="coerce")
    q1, q3 = s.quantile(0.25), s.quantile(0.75)
    iqr = q3 - q1
    hi = q3 + 1.5 * iqr
    lo = max(0.0, q1 - 1.5 * iqr)
    df["iqr_flag"] = s.apply(lambda v: "HIGH" if pd.notna(v) and v > hi else ("LOW" if pd.notna(v) and v < lo else "OK"))
    return df
