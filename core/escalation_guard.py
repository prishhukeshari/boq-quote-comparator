import pandas as pd

def flag_price_escalation(df: pd.DataFrame, threshold_pct: float = 15.0) -> pd.DataFrame:
    if df is None or df.empty or "delta_pct" not in df.columns:
        return pd.DataFrame(columns=["supplier", "delta_pct", "escalated"])
    out = df.copy()
    out["delta_pct"] = pd.to_numeric(out["delta_pct"], errors="coerce").fillna(0.0)
    out["escalated"] = out["delta_pct"] > float(threshold_pct)
    return out
