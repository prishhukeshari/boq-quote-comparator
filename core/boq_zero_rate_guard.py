import pandas as pd

def find_zero_or_negative_rates(quotes_df: pd.DataFrame, rate_col: str = "unit_rate") -> pd.DataFrame:
    if quotes_df is None or quotes_df.empty:
        return pd.DataFrame()
    col = rate_col if rate_col in quotes_df.columns else "rate"
    vals = pd.to_numeric(quotes_df[col], errors="coerce").fillna(0.0)
    return quotes_df[vals <= 0.0].copy().reset_index(drop=True)
