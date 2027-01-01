import pandas as pd

def compute_budget_variance(df: pd.DataFrame, budget_col: str = "budget", actual_col: str = "quoted") -> pd.DataFrame:
    if df is None or df.empty:
        return pd.DataFrame(columns=["item_id", "budget", "quoted", "variance", "variance_pct", "status"])
    out = df.copy()
    b = pd.to_numeric(out.get(budget_col, 0), errors="coerce").fillna(0.0)
    a = pd.to_numeric(out.get(actual_col, 0), errors="coerce").fillna(0.0)
    out["variance"] = (a - b).round(3)
    out["variance_pct"] = (((a - b) / b.replace(0, float("nan"))) * 100).round(2)
    out["status"] = out["variance"].apply(lambda v: "OVER_BUDGET" if v > 0 else ("UNDER_BUDGET" if v < 0 else "ON_BUDGET"))
    return out
