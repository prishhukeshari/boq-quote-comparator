import pandas as pd

def compute_outlier_share(df: pd.DataFrame, flag_col: str = "iqr_flag") -> float:
    if df is None or df.empty or flag_col not in df.columns:
        return 0.0
    s = df[flag_col].astype(str).str.upper()
    flagged = int(s.isin({"HIGH", "LOW"}).sum())
    return round((flagged / len(s)) * 100.0, 2)
