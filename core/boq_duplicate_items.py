import pandas as pd

def find_duplicate_boq_codes(boq_df: pd.DataFrame, col: str = "item_code") -> list[str]:
    if boq_df is None or boq_df.empty or col not in boq_df.columns:
        return []
    s = boq_df[col].astype(str).str.strip()
    dups = s[s.duplicated(keep=False) & (s != "")]
    return sorted(dups.unique().tolist())
