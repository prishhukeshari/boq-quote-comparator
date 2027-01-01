import pandas as pd

def validate_boq_weights(boq_df: pd.DataFrame, max_single_share_pct: float = 60.0) -> dict:
    if boq_df is None or boq_df.empty:
        return {"max_share_pct": 0.0, "skewed": False}
    qty = pd.to_numeric(boq_df.get("qty", 0), errors="coerce").fillna(0.0)
    rate_col = "unit_rate" if "unit_rate" in boq_df.columns else ("rate" if "rate" in boq_df.columns else None)
    rate = pd.to_numeric(boq_df[rate_col], errors="coerce").fillna(1.0) if rate_col else pd.Series(1.0, index=boq_df.index)
    vals = qty * rate
    total = float(vals.sum())
    if total <= 0:
        return {"max_share_pct": 0.0, "skewed": False}
    share = round(float(vals.max()) / total * 100.0, 2)
    return {"max_share_pct": share, "skewed": share > float(max_single_share_pct)}
