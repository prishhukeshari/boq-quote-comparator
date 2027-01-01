import pandas as pd

def count_duplicate_lines(boq_df: pd.DataFrame, col: str = "item_code") -> int:
    if boq_df is None or boq_df.empty or col not in boq_df.columns:
        return 0
    s = boq_df[col].astype(str).str.strip()
    return int(s[s != ""].duplicated().sum())
