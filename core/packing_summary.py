import pandas as pd

def summarize_packing(df: pd.DataFrame) -> dict:
    if df is None or df.empty:
        return {"packages": 0, "total_weight_kg": 0.0}
    pkgs = int(pd.to_numeric(df.get("packages", 1), errors="coerce").fillna(1).sum())
    wt = float(pd.to_numeric(df.get("weight_kg", 0), errors="coerce").fillna(0).sum())
    return {"packages": pkgs, "total_weight_kg": round(wt, 2)}
