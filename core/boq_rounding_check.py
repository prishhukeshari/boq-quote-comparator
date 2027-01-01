import pandas as pd

def find_rounding_discrepancies(df: pd.DataFrame, tol: float = 0.02) -> pd.DataFrame:
    if df is None or df.empty:
        return pd.DataFrame()
    qty = pd.to_numeric(df.get("qty", 0), errors="coerce").fillna(0.0)
    rate = pd.to_numeric(df.get("unit_rate", df.get("rate", 0)), errors="coerce").fillna(0.0)
    total = pd.to_numeric(df.get("line_total", qty * rate), errors="coerce").fillna(0.0)
    diff = (total - (qty * rate)).abs()
    out = df[diff > float(tol)].copy()
    return out.reset_index(drop=True)
