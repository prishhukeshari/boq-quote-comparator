import pandas as pd

def build_subcontractor_scorecard(df: pd.DataFrame) -> pd.DataFrame:
    if df is None or df.empty:
        return pd.DataFrame(columns=["supplier", "composite_score", "status"])
    out = df.copy()
    tech = pd.to_numeric(out.get("tech_score", 75), errors="coerce").fillna(75.0)
    comm = pd.to_numeric(out.get("comm_score", 75), errors="coerce").fillna(75.0)
    hse = pd.to_numeric(out.get("hse_score", 80), errors="coerce").fillna(80.0)
    out["composite_score"] = (tech * 0.4 + comm * 0.4 + hse * 0.2).round(2)
    out["status"] = out["composite_score"].apply(lambda v: "APPROVED" if v >= 75 else "CONDITIONAL")
    return out[["supplier", "composite_score", "status"]]
