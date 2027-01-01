import pandas as pd

def find_missing_spec_rows(boq_df: pd.DataFrame, col: str = "description", min_len: int = 8) -> pd.DataFrame:
    if boq_df is None or boq_df.empty or col not in boq_df.columns:
        return pd.DataFrame()
    s = boq_df[col].fillna("").astype(str).str.strip()
    return boq_df[s.str.len() < int(min_len)].copy().reset_index(drop=True)
