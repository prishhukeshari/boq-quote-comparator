import pandas as pd

def count_boq_sections(boq_df: pd.DataFrame, col: str = "section") -> int:
    if boq_df is None or boq_df.empty or col not in boq_df.columns:
        return 0
    s = boq_df[col].fillna("").astype(str).str.strip()
    return int(s[s != ""].nunique())
