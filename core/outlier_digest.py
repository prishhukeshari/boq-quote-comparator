import pandas as pd

def summarize_outliers(df: pd.DataFrame, flag_col: str = "iqr_flag") -> dict:
    if df is None or df.empty or flag_col not in df.columns:
        return {"total": 0, "high": 0, "low": 0}
    s = df[flag_col].astype(str).str.upper()
    return {"total": int(len(s)), "high": int((s == "HIGH").sum()), "low": int((s == "LOW").sum())}
