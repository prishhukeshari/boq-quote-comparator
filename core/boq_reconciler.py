import pandas as pd

def reconcile_boq_totals(boq_df: pd.DataFrame, quotes_df: pd.DataFrame) -> dict:
    boq_qty = float(pd.to_numeric(boq_df.get("qty", 0), errors="coerce").fillna(0.0).sum()) if boq_df is not None and not boq_df.empty else 0.0
    if quotes_df is None or quotes_df.empty:
        return {"boq_qty": round(boq_qty, 3), "quoted_total": 0.0, "line_count": 0}
    qty = pd.to_numeric(quotes_df.get("qty", 1), errors="coerce").fillna(1.0)
    rate_col = "unit_rate" if "unit_rate" in quotes_df.columns else ("rate" if "rate" in quotes_df.columns else None)
    rate = pd.to_numeric(quotes_df[rate_col], errors="coerce").fillna(0.0) if rate_col else pd.Series(0.0, index=quotes_df.index)
    return {"boq_qty": round(boq_qty, 3), "quoted_total": round(float((qty * rate).sum()), 3), "line_count": int(len(quotes_df))}
