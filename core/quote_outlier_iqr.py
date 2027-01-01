import pandas as pd

def detect_iqr_outliers(quotes_df: pd.DataFrame, rate_col: str = "unit_rate") -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame()
    col = rate_col if rate_col in quotes_df.columns else "rate"
    df = quotes_df.copy()
    s = pd.to_numeric(df[col], errors="coerce")
    valid = s.dropna()
    if valid.empty:
        df["iqr_flag"] = "OK"
        return df

    q1, q3 = valid.quantile(0.25), valid.quantile(0.75)
    iqr = q3 - q1
    hi = q3 + 1.5 * iqr
    lo = max(0.0, q1 - 1.5 * iqr)
    median = float(valid.median())

    def _flag(v):
        if pd.isna(v):
            return "OK"
        val = float(v)
        if len(valid) < 4 and median > 0:
            if val > median * 2.0:
                return "HIGH"
            if val < median * 0.4:
                return "LOW"
        if val > hi:
            return "HIGH"
        if val < lo:
            return "LOW"
        return "OK"

    df["iqr_flag"] = s.apply(_flag)
    return df
