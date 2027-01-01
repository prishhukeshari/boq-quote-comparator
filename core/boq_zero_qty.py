import pandas as pd

def count_zero_qty_items(boq_df: pd.DataFrame) -> int:
    if boq_df is None or boq_df.empty or "qty" not in boq_df.columns:
        return 0
    qty = pd.to_numeric(boq_df["qty"], errors="coerce").fillna(0.0)
    return int((qty <= 0.0).sum())
