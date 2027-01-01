import pandas as pd

def compute_delivery_variance(df: pd.DataFrame) -> pd.DataFrame:
    if df is None or df.empty:
        return pd.DataFrame(columns=["supplier", "promised_weeks", "actual_weeks", "variance_weeks"])
    out = df.copy()
    p = pd.to_numeric(out.get("promised_weeks", 0), errors="coerce").fillna(0.0)
    a = pd.to_numeric(out.get("actual_weeks", 0), errors="coerce").fillna(0.0)
    out["variance_weeks"] = (a - p).round(2)
    return out
