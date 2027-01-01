import pandas as pd

def compute_boq_total(boq_df: pd.DataFrame) -> float:
    if boq_df is None or boq_df.empty:
        return 0.0
    qty = pd.to_numeric(boq_df.get("qty", 0), errors="coerce").fillna(0.0)
    rate = pd.to_numeric(boq_df.get("unit_rate", boq_df.get("rate", 0)), errors="coerce").fillna(0.0)
    return round(float((qty * rate).sum()), 3)
