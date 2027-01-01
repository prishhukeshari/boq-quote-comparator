import pandas as pd

def count_missing_descriptions(boq_df: pd.DataFrame) -> int:
    if boq_df is None or boq_df.empty or "description" not in boq_df.columns:
        return 0
    s = boq_df["description"].fillna("").astype(str).str.strip()
    return int((s == "").sum())
