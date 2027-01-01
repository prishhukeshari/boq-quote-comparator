import pandas as pd

def find_duplicate_boq_items(boq_df: pd.DataFrame, key_col: str = "description") -> pd.DataFrame:
    if boq_df is None or boq_df.empty or key_col not in boq_df.columns:
        return pd.DataFrame()
    norm = boq_df[key_col].astype(str).str.strip().str.lower()
    mask = norm.duplicated(keep=False)
    return boq_df[mask].copy().reset_index(drop=True)
