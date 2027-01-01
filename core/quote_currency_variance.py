import pandas as pd

def compute_currency_impact(df: pd.DataFrame, base_col: str = "base_price", fx_col: str = "fx_rate") -> pd.DataFrame:
    if df is None or df.empty:
        return pd.DataFrame(columns=["supplier", "base_price", "fx_rate", "converted"])
    out = df.copy()
    b = pd.to_numeric(out.get(base_col, 0), errors="coerce").fillna(0.0)
    fx = pd.to_numeric(out.get(fx_col, 1), errors="coerce").fillna(1.0)
    out["converted"] = (b * fx).round(3)
    return out
